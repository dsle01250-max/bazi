#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DerivedClaim 的 process 字段：信息贡献探针（同基数随机标签对照）
==================================================================
作者：Claude-A　日期：2026-09-08（2026-09-08 由一次性脚本改写为**探针模块**）

【为什么】一八八续：P4「消融 relative_house 派生项后互异数下降」几乎是构造性
必然——去掉一个 12 值字段本来就会减少元组互异数。真正该问的是：

    该字段的【内容】有贡献，还是只有它的【基数】有贡献？

对照 = 把该字段换成**同基数、与盘面无关的随机标签**，再测同一个量。

【探针契约】任何想进 `工具/信息贡献登记表.tsv` 的主张，都必须提供一个模块，
暴露：

    contribution_probe(mode, seed=0, grid=8) -> float

    mode="real"    原样测量
    mode="ablate"  把被测字段整个去掉再测量
    mode="random"  把被测字段换成同基数随机标签再测量（用 seed）

本模块的量 = **互异主张数**（`metric="distinct_claims"`）。
⚠ 方向：互异数**低**意味着**压缩**，不等于信息多——分类逻辑在闸里，不在这里。

用法：
    python 工具/jyotisha_v37_process_randomlabel_control.py     # 打印一次性报告
"""

from __future__ import annotations

import importlib.util
import json
import random
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parent.parent
_DC = REPO / "凭证" / "jyotisha_event_network_v3_7_claude" / "derived_claim_v3_7_claude.py"

_dc = None
_charts_cache = {}


def _mod():
    global _dc
    if _dc is None:
        spec = importlib.util.spec_from_file_location("dc_probe", _DC)
        _dc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_dc)
    return _dc


def _charts(grid):
    if grid not in _charts_cache:
        _charts_cache[grid] = _mod().neutral_charts(grid)
    return _charts_cache[grid]


GRAHAS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]

# 被测字段（process）与它的伴生字段（risk_prior 由同一个 relative_house 派生，
# 必须一起处理，否则"消融"是假的）
ABLATE_SET = ("process", "risk_prior")
CARDINALITY = 12          # RelativeHouse 的取值数


def contribution_probe(mode: str = "real", seed: int = 0, grid: int = 8) -> float:
    """探针契约：返回互异主张数。mode ∈ {real, ablate, random}。"""
    dc = _mod()
    charts = _charts(grid)
    pairs = [(m, a) for m in GRAHAS for a in GRAHAS]
    processes = list(dc.v37.PROCESS_BY_RELATIVE_HOUSE.values())
    assert len(processes) == CARDINALITY, "基数与声明不符"
    rng = random.Random(20260908 + seed)
    seen = set()
    for ch in charts:
        for m, a in pairs:
            if mode == "real":
                seen.add(dc.key(dc.derived_claim(ch, m, a)))
                continue
            c = dc.derived_claim(ch, m, a, ablate=ABLATE_SET)
            if not c.get("determinate"):
                seen.add("<indet>")
                continue
            if mode == "ablate":
                seen.add(json.dumps(c["claim"], sort_keys=True, default=str))
            elif mode == "random":
                cl = dict(c["claim"])
                cl["process"] = rng.choice(processes)
                cl["risk_prior"] = rng.choice(["elevated", "baseline"])
                seen.add(json.dumps(cl, sort_keys=True, default=str))
            else:
                raise ValueError("unknown mode: %r" % mode)
    return float(len(seen))


def main():
    for grid in (8, 24):
        real = contribution_probe("real", grid=grid)
        abl = contribution_probe("ablate", grid=grid)
        rnd = [contribution_probe("random", seed=k, grid=grid) for k in range(10)]
        print("grid=%2d  real=%6.0f  ablate=%6.0f  random[min..max]=%.0f..%.0f  均值=%.1f"
              % (grid, real, abl, min(rnd), max(rnd), sum(rnd) / len(rnd)))
        if real < min(rnd):
            print("        ⇒ real 低于随机最小值：该字段与其余字段**共享底层量**，是相关不是独立")
        elif real > max(rnd):
            print("        ⇒ real 高于随机最大值")
        else:
            print("        ⇒ real 落在随机范围内：贡献只来自**基数**，内容不携带额外信息")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
