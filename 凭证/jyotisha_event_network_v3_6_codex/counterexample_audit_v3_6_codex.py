#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit naive shortcuts against the v3.6 validation report.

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
        for edge in (row.get("natal_topology") or {}).get("edges", []):
            if edge.get("edge_type") == "explicit_sambandha_route" and edge.get("route_capable") is not True:
                reverse_routes.append(sid)
    return {
        "audit": "v3.6-counterexample-shortcuts-1",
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
    print("COUNTEREXAMPLE_AUDIT_SELF_TEST_PASS 3")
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
