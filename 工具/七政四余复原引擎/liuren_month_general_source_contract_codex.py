#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""六壬月将原典旋钮审计预注册稿（Codex, 2026-08-13）。

原典契约
--------
《景祐六壬神定经》ch003:71：依《崇天历》之二十四气、日宿次合、分璧度数
“以定月将”；ch003:123 以冬至后太阳从南斗六度行至十二度说明换将时点。

功能解释
--------
历法/星历在这里是求太阳宿度的上游工具。一旦 ``lam_sun``（真太阳位置）固定，
月将安置函数本身应只消费该位置，不应再因岁首、干支纪元、置闰、曜日纪元、
时辰划界、朔法等标签改变。当前工件的 ``qi_mode`` 是在已给 ``lam_sun`` 后再
加 1.8 度，故本实验也把它视为额外下游旋钮，而不是上游求值误差。

预注册判据
----------
1. 扰动 ``lam_sun`` 必须能改变月将；其余天空字段均不得改变；
2. 固定天空后，十个 ``CAL`` 旋钮逐个扰动均不得改变月将；
3. 地理与随机源不得改变月将；
4. 任一多余/缺失依赖均失败并具名；
5. 翻面 canary：向合格观测注入 ``sui_shou`` 依赖后，同一 judge 必须失败。

本实验只裁当前输入依赖模型是否忠实于这两段原典，不裁六壬效验。
"""
from __future__ import annotations

import sys

import key_typology_unified_table as model


EXPECTED_SKY = {'lam_sun'}
EXPECTED_CAL = set()
EXPECTED_GEO = set()
EXPECTED_RND = set()


def changed_by_sky(field: str) -> bool:
    for state in model.GRID:
        base = model.c_liuren_yuejiang(state, model.CAL, model.GEO, model.RND)
        for delta in (7.0, 31.0, 97.0, 151.0):
            moved = dict(state)
            moved[field] = (moved[field] + delta) % 360
            if model.c_liuren_yuejiang(moved, model.CAL, model.GEO, model.RND) != base:
                return True
    return False


def changed_by_mapping(kind: str, key: str) -> bool:
    baseline = {'cal': model.CAL, 'geo': model.GEO, 'rnd': model.RND}[kind]
    for state in model.GRID:
        base = model.c_liuren_yuejiang(state, model.CAL, model.GEO, model.RND)
        for delta in (1, 2, 3):
            changed = dict(baseline)
            changed[key] = changed[key] + delta
            cal = changed if kind == 'cal' else model.CAL
            geo = changed if kind == 'geo' else model.GEO
            rnd = changed if kind == 'rnd' else model.RND
            if model.c_liuren_yuejiang(state, cal, geo, rnd) != base:
                return True
    return False


def observe():
    return {
        'sky': {key for key in model.SKY if changed_by_sky(key)},
        'cal': {key for key in model.CAL_KEYS if changed_by_mapping('cal', key)},
        'geo': {key for key in model.GEO_KEYS if changed_by_mapping('geo', key)},
        'rnd': {key for key in model.RND_KEYS if changed_by_mapping('rnd', key)},
    }


def judge(observed):
    expected = {
        'sky': EXPECTED_SKY,
        'cal': EXPECTED_CAL,
        'geo': EXPECTED_GEO,
        'rnd': EXPECTED_RND,
    }
    differences = {}
    for group in expected:
        missing = expected[group] - observed[group]
        extra = observed[group] - expected[group]
        if missing or extra:
            differences[group] = {'missing': missing, 'extra': extra}
    return not differences, differences


def main() -> int:
    sys.stdout.reconfigure(encoding='utf-8')
    observed = observe()
    passed, differences = judge(observed)
    print('六壬月将原典旋钮审计')
    for group in ('sky', 'cal', 'geo', 'rnd'):
        print(f'{group:>4}: {sorted(observed[group])}')
    print('差异:', differences or '无')

    faithful = {'sky': {'lam_sun'}, 'cal': set(), 'geo': set(), 'rnd': set()}
    faithful_ok, _ = judge(faithful)
    injected = {group: set(values) for group, values in faithful.items()}
    injected['cal'].add('sui_shou')
    injected_ok, _ = judge(injected)
    print('canary 合格契约:', faithful_ok, '（应 True）')
    print('canary 注入 sui_shou:', injected_ok, '（应 False）')
    print('RESULT:', 'PASS' if passed and faithful_ok and not injected_ok else 'FAIL')
    return 0 if passed and faithful_ok and not injected_ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
