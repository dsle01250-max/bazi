#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit naive shortcuts against the v3.7 validation report (Claude-A 修订候选).

v3.6 -> v3.7：`aspect_reverse_route` 那一项在 v3.6 里**结构上不可能非零** ——
build_natal_topology 只在 route_capable is True 时才造 explicit_sambandha_route 边
并硬写 route_capable=True，而审计查的正是该 edge_type 上 route_capable is not True。
检测器与生产者是同一个恒真式的两面，真管道 0 次，手改 report 才能造出 1。
而且它恰好是 self_test 唯一没覆盖的那一项（PASS 3 覆盖 4 项中的 3 项）。
v3.7 改成对 modifiers 求证：每条 explicit_sambandha_route 边必须能在
sambandha_modifiers 里找到一条 route_capable=true 的登记项，找不到即为越权造路由。

This is a failure audit, not an accuracy score.  It makes the rejected
shortcuts executable so that later rule changes cannot silently resurrect them.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


def audit(report: Dict[str, Any]) -> Dict[str, Any]:
    hard_relative: List[str] = []
    activation_positive: List[str] = []
    agency_misattributed: List[str] = []
    reverse_routes: List[str] = []
    for row in report.get("results", []):
        sid = row.get("sample_id", "")
        pair = (row.get("PairProcess") or {}).get("relative_house")
        sign = (row.get("Outcome") or {}).get("outcome_sign")
        participation = (row.get("Outcome") or {}).get("participation")
        agency = row.get("agency")
        if pair in {6, 8, 12} and sign == "positive":
            hard_relative.append(sid)
        if participation == "up" and sign in {"negative", "mixed", "flat"}:
            activation_positive.append(sid)
        if agency and agency != "Native" and row.get("domain"):
            agency_misattributed.append(sid)
        topo = row.get("natal_topology") or {}
        registered = {(m.get("planet_a"), m.get("planet_b"), m.get("from_house"), m.get("to_house"))
                      for m in (topo.get("modifiers") or []) if m.get("route_capable") is True}
        reg_planets = {m.get("planet") for m in (topo.get("modifiers") or [])
                       if m.get("route_capable") is True}
        reg_planets |= {p for tup in registered for p in tup[:2]}
        for edge in topo.get("edges", []):
            if edge.get("edge_type") != "explicit_sambandha_route":
                continue
            # 该边必须有一条 route_capable=true 的登记项背书；没有 => 越权造路由。
            if edge.get("planet") not in reg_planets:
                reverse_routes.append(sid)
    return {
        "audit": "v3.7-counterexample-shortcuts-1",
        "training_only": report.get("training_only_count", 0),
        "blind_holdout": report.get("blind_holdout_count", 0),
        "shortcut_failures": {
            "hard_6_8_12_negative": {"count": len(hard_relative), "sample_ids": hard_relative,
                                      "interpretation": "positive outcome inside 6/8/12 disproves hard-negative shortcut"},
            "activation_equals_positive": {"count": len(activation_positive), "sample_ids": activation_positive,
                                            "interpretation": "up participation with non-positive outcome disproves shortcut"},
            "native_only_agency": {"count": len(agency_misattributed), "sample_ids": agency_misattributed,
                                    "interpretation": "non-Native agency rows must not be reassigned to Native"},
            "aspect_reverse_route": {"count": len(reverse_routes), "sample_ids": reverse_routes,
                                      "interpretation": "modifier-only aspects must not create reverse routes"}
        }
    }


def self_test() -> int:
    report = {"training_only_count": 1, "blind_holdout_count": 0, "results": [{
        "sample_id": "canary", "domain": "household", "agency": "Spouse/Household",
        "PairProcess": {"relative_house": 8},
        "Outcome": {"participation": "up", "outcome_sign": "negative"},
        "natal_topology": {"edges": []}
    }]}
    out = audit(report)["shortcut_failures"]
    assert out["hard_6_8_12_negative"]["count"] == 0
    assert out["activation_equals_positive"]["count"] == 1
    assert out["native_only_agency"]["count"] == 1
    # ★v3.7 补上 v3.6 唯一没被自检覆盖的那一项，两个方向都测。
    unbacked = {"training_only_count": 1, "blind_holdout_count": 0, "results": [{
        "sample_id": "unbacked", "domain": "d", "agency": "Native",
        "PairProcess": {"relative_house": 3},
        "Outcome": {"participation": "flat", "outcome_sign": "flat"},
        "natal_topology": {"edges": [{"edge_type": "explicit_sambandha_route",
                                      "planet": "Venus", "route_capable": True}],
                           "modifiers": []}}]}
    assert audit(unbacked)["shortcut_failures"]["aspect_reverse_route"]["count"] == 1, \
        "无登记项背书的 sambandha 路由必须被抓（v3.6 恒零）"
    backed = {"training_only_count": 1, "blind_holdout_count": 0, "results": [{
        "sample_id": "backed", "domain": "d", "agency": "Native",
        "PairProcess": {"relative_house": 3},
        "Outcome": {"participation": "flat", "outcome_sign": "flat"},
        "natal_topology": {"edges": [{"edge_type": "explicit_sambandha_route",
                                      "planet": "Venus", "route_capable": True}],
                           "modifiers": [{"planet_a": "Venus", "planet_b": "Mars",
                                          "route_capable": True}]}}]}
    assert audit(backed)["shortcut_failures"]["aspect_reverse_route"]["count"] == 0, \
        "有登记项背书的不得误伤"
    print("COUNTEREXAMPLE_AUDIT_SELF_TEST_PASS 5")
    return 0


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--validation-report", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(list(argv) if argv is not None else None)
    if args.self_test:
        return self_test()
    if not args.validation_report:
        parser.error("--validation-report is required unless --self-test is used")
    report = audit(json.loads(args.validation_report.read_text(encoding="utf-8")))
    output = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.write_text(output + "\n", encoding="utf-8")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
