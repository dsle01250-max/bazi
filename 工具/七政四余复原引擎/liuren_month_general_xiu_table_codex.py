#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《景祐六壬神定经》月将宿度表值级复原预注册稿（Codex, 2026-08-13）。

资料
----
月将边界：``书籍/景祐六壬神定经/ch003.txt``“释璧度第二十四”。
宿宽：该篇明言取《三统历》；采用《汉书·律历志下》28宿距度（合365古度）。

坐标约定
--------
“初度”记0；其余原书度数按整数原样记。每段采用半开区间 [起点, 下一段起点)，
并核对原书“至X宿N度”恰为下一起点的前一古度。该坐标只复原原书宿度表，
不等同现代黄经；映射现代日期须另有宋代距星/黄赤道模型。

预注册判据
----------
1. 必须提取12段且12个月将唯一；
2. 每段终点的下一古度必须等于下一段起点（含年周回卷）；
3. 12段长度均为正且总和恰为365古度；
4. 365个整数古度点各且仅命中一个月将；
5. canary：删除一段必须检出缺口；复制相邻段必须检出重叠；每个边界前后
   必须分别命中前将/后将。
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, replace
from pathlib import Path


XIU = ('角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸')
WIDTHS = (12, 9, 15, 5, 5, 18, 11, 26, 8, 12, 10, 17, 16, 9,
          16, 12, 14, 11, 16, 2, 9, 33, 4, 15, 7, 18, 18, 17)
OFFSETS = {}
cursor = 0
for name, width in zip(XIU, WIDTHS):
    OFFSETS[name] = cursor
    cursor += width
CYCLE = cursor

SOURCE = Path(__file__).resolve().parents[2] / '书籍' / '景祐六壬神定经' / 'ch003.txt'
PATTERN = re.compile(
    r'自(?P<sx>东井|[角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸])宿?'
    r'(?P<sd>初|[一二三四五六七八九十]+)度，至'
    r'(?P<ex>东井|[角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸])宿?'
    r'(?P<ed>初|[一二三四五六七八九十]+)度，为'
    r'(?P<general>[^，。]+)，于辰在(?P<branch>[子丑寅卯辰巳午未申酉戌亥])')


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


def norm_xiu(text: str) -> str:
    return '井' if text == '东井' else text


def coordinate(xiu: str, degree: int) -> int:
    if not 0 <= degree < WIDTHS[XIU.index(xiu)]:
        raise ValueError(f'宿度越界: {xiu}{degree}（宿宽{WIDTHS[XIU.index(xiu)]}）')
    return OFFSETS[xiu] + degree


@dataclass(frozen=True)
class Segment:
    start: int
    end_inclusive: int
    general: str
    branch: str
    source_start: str
    source_end: str


def parse(text: str) -> list[Segment]:
    rows = []
    for match in PATTERN.finditer(text):
        sx, ex = norm_xiu(match['sx']), norm_xiu(match['ex'])
        sd, ed = chinese_int(match['sd']), chinese_int(match['ed'])
        rows.append(Segment(
            coordinate(sx, sd), coordinate(ex, ed), match['general'], match['branch'],
            f'{sx}{sd}', f'{ex}{ed}',
        ))
    return rows


def span(row: Segment) -> int:
    return (row.end_inclusive - row.start + 1) % CYCLE or CYCLE


def hits(rows: list[Segment], point: int) -> list[str]:
    point %= CYCLE
    found = []
    for row in rows:
        if (point - row.start) % CYCLE < span(row):
            found.append(row.general)
    return found


def month_general(rows: list[Segment], xiu: str, degree: int) -> str:
    """按原书宿名+入宿古度返回唯一月将；非唯一时拒绝给值。"""
    found = hits(rows, coordinate(norm_xiu(xiu), degree))
    if len(found) != 1:
        raise ValueError(f'{xiu}{degree}命中{found}，宿度表不闭合')
    return found[0]


def judge(rows: list[Segment]):
    errors = []
    if len(rows) != 12:
        errors.append(f'段数={len(rows)}，应为12')
    if len({row.general for row in rows}) != len(rows):
        errors.append('月将名不唯一')
    if len(rows) == 12:
        for index, row in enumerate(rows):
            next_row = rows[(index + 1) % len(rows)]
            if (row.end_inclusive + 1) % CYCLE != next_row.start:
                errors.append(f'{row.general}终点后不接{next_row.general}起点')
    lengths = [span(row) for row in rows]
    if any(length <= 0 for length in lengths) or sum(lengths) != CYCLE:
        errors.append(f'段长和={sum(lengths)}，应为{CYCLE}')
    coverage = [len(hits(rows, point)) for point in range(CYCLE)]
    if any(count != 1 for count in coverage):
        errors.append(f'覆盖异常: 缺口{coverage.count(0)}，重叠{sum(count > 1 for count in coverage)}')
    return not errors, errors, lengths


def main() -> int:
    sys.stdout.reconfigure(encoding='utf-8')
    rows = parse(SOURCE.read_text(encoding='utf-8'))
    passed, errors, lengths = judge(rows)
    print(f'月将宿度表: {len(rows)}段；三统历宿宽合计={CYCLE}古度')
    for row, length in zip(rows, lengths):
        print(f'{row.general:<4} 辰{row.branch}  {row.source_start:>4} 至 {row.source_end:<4}  长{length:>2}')
    print('主判:', 'PASS' if passed else f'FAIL {errors}')

    boundary_ok = True
    if len(rows) == 12:
        for index, row in enumerate(rows):
            next_row = rows[(index + 1) % 12]
            boundary_ok &= hits(rows, row.end_inclusive) == [row.general]
            boundary_ok &= hits(rows, next_row.start) == [next_row.general]
    deleted_ok = judge(rows[:-1])[0]
    overlapped = list(rows)
    if len(overlapped) == 12:
        overlapped[1] = replace(overlapped[1], start=overlapped[0].start)
    overlap_ok = judge(overlapped)[0]
    print('canary 边界前后:', boundary_ok, '（应 True）')
    print('canary 删除一段:', deleted_ok, '（应 False）')
    print('canary 制造重叠:', overlap_ok, '（应 False）')
    # 原书 ch003:123 的独立逐例复算：斗6仍用功曹，斗12改用大吉。
    source_example_ok = (month_general(rows, '斗', 6) == '功曹'
                         and month_general(rows, '斗', 12) == '大吉')
    print('原书冬至例 斗6→功曹、斗12→大吉:', source_example_ok)
    result = passed and boundary_ok and not deleted_ok and not overlap_ok and source_example_ok
    print('RESULT:', 'PASS' if result else 'FAIL')
    return 0 if result else 1


if __name__ == '__main__':
    raise SystemExit(main())
