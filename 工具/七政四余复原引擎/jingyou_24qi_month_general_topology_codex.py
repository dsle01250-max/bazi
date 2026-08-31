#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""景祐24气节点→月将拓扑映射预注册稿（Codex, 2026-08-13）。

只使用28宿次序与同宿内度数次序，不使用任何宿宽。因此它能判断一个已知宿度节点
位于哪两个月将边界之间，但不能计算弧长、日期或节点间插值。

判据
----
1. 校勘后必须恰有24气、月将边界恰有12段；
2. 每个气点必须且仅命中一个月将区间；
3. 原书实例斗6→功曹、斗12→大吉必须成立；
4. 节点月将沿气序只能保持或前进一将，不得逆行或跨越两将以上；
5. canary：交换小寒/大寒的宿度后必须使宿序绕天超过一周；删除一个月将边界
   必须失败。首跑只检查月将序，小寒/大寒同属大吉导致canary空转；现补宿序周回判据。

结果边界：节点级拓扑复原，不是《崇天历》逐日复原。
"""
from __future__ import annotations

import sys

from jingyou_24qi_xiu_audit_codex import SOURCE, corrected, parse_points
from liuren_month_general_xiu_table_codex import XIU, parse as parse_segments


STRIDE = 100  # 仅编码次序；大于任何宿内度，不代表宿宽。
CYCLE = len(XIU) * STRIDE


def ordinal(xiu: str, degree: float) -> float:
    return XIU.index(xiu) * STRIDE + degree


def in_cyclic_interval(point: float, start: float, end: float) -> bool:
    return (point - start) % CYCLE < (end - start) % CYCLE


def assign(points, segments):
    starts = [ordinal(seg.source_start[0], float(seg.source_start[1:])) for seg in segments]
    out = []
    for point in points:
        pos = ordinal(point.xiu, point.degree + point.fraction / 100.0)
        hits = []
        for index, segment in enumerate(segments):
            if in_cyclic_interval(pos, starts[index], starts[(index + 1) % len(starts)]):
                hits.append(segment.general)
        out.append((point.term, hits))
    return out


def judge(points, segments):
    errors = []
    if len(points) != 24:
        errors.append(f'气点数={len(points)}')
    else:
        positions = [ordinal(point.xiu, point.degree + point.fraction / 100.0)
                     for point in points]
        topology_steps = [(positions[(i + 1) % 24] - positions[i]) % CYCLE for i in range(24)]
        turns = sum(topology_steps) / CYCLE
        if abs(turns - 1.0) > 1e-9:
            errors.append(f'气点宿序绕天={turns:.0f}周，应为1周')
    if len(segments) != 12:
        errors.append(f'月将边界数={len(segments)}')
    assigned = assign(points, segments) if segments else []
    if any(len(hits) != 1 for _, hits in assigned):
        errors.append('存在零命中或多命中气点')
    if len(assigned) == 24 and all(len(hits) == 1 for _, hits in assigned):
        order = [seg.general for seg in segments]
        indexes = [order.index(hits[0]) for _, hits in assigned]
        steps = [(indexes[(i + 1) % 24] - indexes[i]) % 12 for i in range(24)]
        if any(step not in (0, 1) for step in steps):
            errors.append(f'月将序跨越/逆行: {steps}')
    else:
        steps = []
    return not errors, errors, assigned, steps


def main() -> int:
    sys.stdout.reconfigure(encoding='utf-8')
    text = SOURCE.read_text(encoding='utf-8')
    points = corrected(parse_points(text))
    segments = parse_segments(text)
    passed, errors, assigned, steps = judge(points, segments)

    # 原书逐例，不经度量坐标。
    class P:
        def __init__(self, term, xiu, degree, fraction=0):
            self.term, self.xiu, self.degree, self.fraction = term, xiu, degree, fraction
    examples = assign([P('例1', '斗', 6), P('例2', '斗', 12)], segments)
    example_ok = examples == [('例1', ['功曹']), ('例2', ['大吉'])]

    swapped = list(points)
    swapped[1], swapped[2] = swapped[2], swapped[1]
    swapped_ok, _, _, _ = judge(swapped, segments)
    deleted_ok, _, _, _ = judge(points, segments[:-1])

    print('节点映射:', ' '.join(f'{term}:{hits[0] if len(hits)==1 else hits}' for term, hits in assigned))
    print('相邻月将步长:', steps)
    print('原书斗6/斗12实例:', example_ok)
    print('canary 交换小寒大寒:', swapped_ok, '（应 False）')
    print('canary 删除边界:', deleted_ok, '（应 False）')
    print('差异:', errors or '无')
    result = passed and example_ok and not swapped_ok and not deleted_ok
    print('RESULT:', 'PASS' if result else 'FAIL')
    return 0 if result else 1


if __name__ == '__main__':
    raise SystemExit(main())
