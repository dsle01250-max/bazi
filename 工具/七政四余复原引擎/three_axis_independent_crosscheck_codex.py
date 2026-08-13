#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""三分类独立交叉核对预注册稿（Codex, 2026-08-13）。

目标
----
检验动态扰动所得的系统键型，是否与一份不调用 ``band``、``role`` 或
``keytype`` 的冻结规则输入契约一致。该实验只能验证分类实现的一致性，不能
证明三个概念历史同源，也不能证明跨文明传播。

独立臂
------
``OBSERVED`` 在运行结果前冻结。标签来自各术在本项目规则模型中直接要求的
输入类别：T=真天位置/时角，C=历法计数或人为箱界，G=地点，R=随机源。
系统级 ``anchor`` 与 ``calendar_role`` 也在表中直接冻结，不由键型函数生成。

动态臂
------
导入 ``key_typology_unified_table``，逐分量运行其扰动扫描并合并 K1-K5。

判据（运行前冻结）
------------------
1. 11 个系统必须全部具名且集合闭合；
2. 动态键型必须与冻结的 ``expected_keys`` 逐系统完全一致；
3. 用预先冻结的预测映射从动态键型预测 anchor/role，并与独立标签比较；
4. 三项准确率都必须为 11/11；任一不等即失败并列出反例；
5. 翻面 canary：篡改一个标签后，同一 judge 必须失败。

限制
----
独立臂仍基于仓库内的规则模型，不是独立史料编码。全中只可报“跨表示实现一致”，
不可报“三切面同源”“历史传播成立”或“A级经验发现”。
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, replace

import key_typology_unified_table as dyn


@dataclass(frozen=True)
class Observation:
    expected_keys: frozenset[str]
    anchor: str
    calendar_role: str
    contract: str


# 独立冻结标签：不调用 dyn.band/dyn.role（两函数本来也只在 dyn.main 内局部存在）。
OBSERVED = {
    '李虚中三柱': Observation(frozenset({'K2', 'K3'}), '半锚', '两者皆吃', '节气月箱+干支年日'),
    '子平四柱': Observation(frozenset({'K2', 'K3'}), '半锚', '两者皆吃', '节气月/时辰箱+干支年日'),
    '紫微斗数': Observation(frozenset({'K2', 'K3'}), '半锚', '两者皆吃', '朔望月日/时辰箱+五行局'),
    '六壬': Observation(frozenset({'K1', 'K2', 'K3'}), '真位锚定', '两者皆吃', '真太阳月将+时辰箱+日干支'),
    '奇门(时家)': Observation(frozenset({'K2', 'K3'}), '半锚', '两者皆吃', '节气/时辰箱+局数'),
    '七政四余': Observation(frozenset({'K1', 'K5'}), '真位锚定', '历法仅换算', '七政交点真位+地理命宫'),
    'Jyotiṣa本命': Observation(frozenset({'K1', 'K5'}), '真位锚定', '历法仅换算', '七政/月宿真位+地理上升'),
    '宿曜(择日)': Observation(frozenset({'K1', 'K3'}), '真位锚定', '两者皆吃', '月宿真位+七曜日计数'),
    '禽星28宿值日': Observation(frozenset({'K3'}), '纯计数', '历法为输入', '值宿日序计数'),
    '九宫行年': Observation(frozenset({'K3'}), '纯计数', '历法为输入', '干支年序计数'),
    '六爻(掷钱)': Observation(frozenset({'K4'}), '随机虚点', '不涉历法', '随机源'),
}


# 预测规则在结果前冻结。与 OBSERVED 分开，是为了让标签可被翻面并产生反例。
PREDICT = {
    frozenset({'K2', 'K3'}): ('半锚', '两者皆吃'),
    frozenset({'K1', 'K2', 'K3'}): ('真位锚定', '两者皆吃'),
    frozenset({'K1', 'K5'}): ('真位锚定', '历法仅换算'),
    frozenset({'K1', 'K3'}): ('真位锚定', '两者皆吃'),
    frozenset({'K3'}): ('纯计数', '历法为输入'),
    frozenset({'K4'}): ('随机虚点', '不涉历法'),
}


def dynamic_keys() -> dict[str, frozenset[str]]:
    out = {}
    for system, components in dyn.SYSTEMS.items():
        keys = set()
        for _, fn in components:
            component_keys, _, _ = dyn.keytype(fn)
            keys.update(component_keys)
        out[system] = frozenset(keys)
    return out


def judge(observed: dict[str, Observation], measured: dict[str, frozenset[str]]):
    names_ok = set(observed) == set(measured) == set(dyn.SYSTEMS)
    rows = []
    for name in sorted(set(observed) | set(measured)):
        obs = observed.get(name)
        keys = measured.get(name)
        if obs is None or keys is None:
            rows.append((name, False, False, False, '缺系统'))
            continue
        predicted = PREDICT.get(keys, ('未定义', '未定义'))
        rows.append((
            name,
            keys == obs.expected_keys,
            predicted[0] == obs.anchor,
            predicted[1] == obs.calendar_role,
            obs.contract,
        ))
    passed = names_ok and all(all(row[1:4]) for row in rows)
    return passed, names_ok, rows


def main() -> int:
    sys.stdout.reconfigure(encoding='utf-8')
    measured = dynamic_keys()
    passed, names_ok, rows = judge(OBSERVED, measured)
    print('三分类独立交叉核对（动态扰动 vs 冻结规则输入契约）')
    print('系统集合闭合:', names_ok)
    print(f"{'系统':<16} {'键型':<10} {'键':<4} {'锚':<4} {'历':<4} 输入契约")
    for name, key_ok, anchor_ok, role_ok, contract in rows:
        keys = '+'.join(sorted(measured.get(name, frozenset()))) or '—'
        print(f'{name:<16} {keys:<10} {str(key_ok):<4} {str(anchor_ok):<4} {str(role_ok):<4} {contract}')

    # 翻面样本必须走同一个 judge，证明仪器能拒绝错误标签。
    flipped = dict(OBSERVED)
    flipped['子平四柱'] = replace(flipped['子平四柱'], anchor='真位锚定')
    canary_passed, _, _ = judge(flipped, measured)
    print('翻面 canary（篡改子平锚定标签）:', canary_passed, '（应 False）')
    print('RESULT:', 'PASS' if passed and not canary_passed else 'FAIL')
    return 0 if passed and not canary_passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
