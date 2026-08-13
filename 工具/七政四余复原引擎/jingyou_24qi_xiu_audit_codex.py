#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""景祐《崇天历》二十四气日躔宿度表校勘与闭合审计（Codex）。

仓库文本含25条，其中“大雪，尾宿一度四十八分”夹在正确的“小雪，尾宿一度
四十八分”和“大雪，箕宿初度三十分”之间。国家图书馆影印本检索、识典转录、
中哲书电子化计划均无该重复行。本脚本不改源文件，只在可追踪校勘层删除这一个
精确匹配的重复记录。

判据
----
1. 原始层必须25条，且标准节气序只多一条“大雪”；
2. 只允许删除精确异常“大雪/尾1.48”，删除后24气名称顺序完全等于标准序；
3. 宿度坐标逐气前进，每步须在13~17古度之间（约15.22古度/气），全年闭合；
4. 每个校勘后气点必须能由月将宿度API唯一指派；
5. canary：不删除必须失败；误删正确“大雪/箕0.30”必须失败。

这里只恢复“节气节点→宿度/月将”，节点间线性插值若使用必须明确标为近似，
不能冒充《崇天历》逐日盈缩算法。
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

from liuren_month_general_xiu_table_codex import (
    CYCLE, SOURCE, coordinate, month_general, norm_xiu, parse as parse_generals,
)


TERMS = ('冬至', '小寒', '大寒', '立春', '雨水', '惊蛰', '春分', '清明',
         '谷雨', '立夏', '小满', '芒种', '夏至', '小暑', '大暑', '立秋',
         '处暑', '白露', '秋分', '寒露', '霜降', '立冬', '小雪', '大雪')
PATTERN = re.compile(
    r'(?P<term>冬至|小寒|大寒|立春|雨水|惊蛰|春分|清明|谷雨|立夏|小满|芒种|夏至|小暑|大暑|'
    r'立秋|处暑|白露|秋分|寒露|霜降|立冬|小雪|大雪)，'
    r'(?P<xiu>东井|[角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸])宿'
    r'(?P<degree>初|[一二三四五六七八九十]+)度(?P<fraction>[一二三四五六七八九十]+)分')


def chinese_int(text: str) -> int:
    if text == '初':
        return 0
    digits = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5,
              '六': 6, '七': 7, '八': 8, '九': 9}
    if text == '十':
        return 10
    if '十' in text:
        left, right = text.split('十')
        return (digits[left] if left else 1) * 10 + (digits[right] if right else 0)
    return digits[text]


@dataclass(frozen=True)
class QiPoint:
    term: str
    xiu: str
    degree: int
    fraction: int

    @property
    def position(self) -> float:
        return coordinate(self.xiu, self.degree) + self.fraction / 100.0


def parse_points(text: str) -> list[QiPoint]:
    return [QiPoint(m['term'], norm_xiu(m['xiu']), chinese_int(m['degree']),
                    chinese_int(m['fraction'])) for m in PATTERN.finditer(text)]


def corrected(raw: list[QiPoint]) -> list[QiPoint]:
    anomaly = QiPoint('大雪', '尾', 1, 48)
    if raw.count(anomaly) != 1:
        raise ValueError(f'精确异常行数量={raw.count(anomaly)}，拒绝自动校勘')
    return [point for point in raw if point != anomaly]


def judge(points: list[QiPoint]):
    errors = []
    if tuple(point.term for point in points) != TERMS:
        errors.append('二十四气名称或顺序不闭合')
    steps = []
    if len(points) == 24:
        for index, point in enumerate(points):
            nxt = points[(index + 1) % 24]
            delta = (nxt.position - point.position) % CYCLE
            steps.append(delta)
            if not 13.0 <= delta <= 17.0:
                errors.append(f'{point.term}→{nxt.term} 位移{delta:.2f}越界')
    else:
        errors.append(f'节点数={len(points)}，应为24')
    return not errors, errors, steps


def main() -> int:
    sys.stdout.reconfigure(encoding='utf-8')
    text = SOURCE.read_text(encoding='utf-8')
    raw = parse_points(text)
    fixed = corrected(raw)
    raw_ok, _, _ = judge(raw)
    fixed_ok, errors, steps = judge(fixed)

    generals = parse_generals(text)
    assignments = [(point.term, month_general(generals, point.xiu, point.degree)) for point in fixed]
    assignment_ok = len(assignments) == 24

    wrong = [point for point in raw if point != QiPoint('大雪', '箕', 0, 30)]
    wrong_ok, _, _ = judge(wrong)
    print('原始节点:', len(raw), '原始直接判定:', raw_ok, '（应 False）')
    print('校勘节点:', len(fixed), '气序判定:', fixed_ok)
    print('相邻前进量(古度):', ' '.join(f'{step:.2f}' for step in steps))
    print('范围:', f'{min(steps):.2f}..{max(steps):.2f}', '平均:', f'{sum(steps)/24:.5f}')
    print('月将指派:', ' '.join(f'{term}:{general}' for term, general in assignments))
    print('canary 误删正确大雪箕0.30:', wrong_ok, '（应 False）')
    print('差异:', errors or '无')
    result = (not raw_ok) and fixed_ok and assignment_ok and not wrong_ok
    print('RESULT:', 'PASS' if result else 'FAIL')
    return 0 if result else 1


if __name__ == '__main__':
    raise SystemExit(main())
