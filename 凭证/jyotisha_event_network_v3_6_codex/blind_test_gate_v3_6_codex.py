#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mechanical blind-holdout gate for the v3.6 event-network study.

The gate intentionally knows nothing about astrological meaning.  It only
checks protocol integrity: holdout IDs must be disjoint, labels must be
absent before the prediction pass, and the frozen rule version must match.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


LABEL_FIELDS = {"participation", "flow", "outcome_sign", "magnitude", "observed_text", "failure_type"}
REQUIRED_FEATURE_FIELDS = {"sample_id", "chart_id", "period", "domain", "agency", "md", "ad"}


def fail(code: str, detail: str) -> Dict[str, str]:
    return {"type": code, "detail": detail}


def check_protocol(manifest: Dict[str, Any], expected_rules_version: str = "v3.6") -> Dict[str, Any]:
    failures: List[Dict[str, str]] = []
    if manifest.get("rules_version") != expected_rules_version:
        failures.append(fail("rule_drift", f"rules_version={manifest.get('rules_version')!r}, expected {expected_rules_version!r}"))
    training_ids = set(manifest.get("training_sample_ids", []))
    holdout = manifest.get("holdout_events", [])
    holdout_ids = [event.get("sample_id") for event in holdout]
    if len(holdout_ids) != len(set(holdout_ids)):
        failures.append(fail("sample_overlap", "duplicate sample_id inside holdout"))
    overlap = training_ids & set(holdout_ids)
    if overlap:
        failures.append(fail("sample_overlap", f"training/holdout overlap: {sorted(overlap)}"))
    if not manifest.get("labels_frozen_before_prediction", False):
        failures.append(fail("holdout_leakage", "labels were not frozen before prediction"))
    if manifest.get("predictions_generated", False) and not manifest.get("labels_frozen_before_prediction", False):
        failures.append(fail("holdout_leakage", "prediction flag is set before label freeze"))
    for i, event in enumerate(holdout):
        missing = REQUIRED_FEATURE_FIELDS - set(event)
        if missing:
            failures.append(fail("data_missing", f"holdout[{i}] missing feature fields: {sorted(missing)}"))
        leaked = sorted(field for field in LABEL_FIELDS if field in event and event.get(field) not in (None, ""))
        if leaked:
            failures.append(fail("holdout_leakage", f"holdout[{i}] exposes labels: {leaked}"))
        if event.get("evidence_scope") not in (None, "blind_holdout"):
            failures.append(fail("holdout_leakage", f"holdout[{i}] evidence_scope is not blind_holdout"))
    return {"protocol": "v3.6-blind-gate-1", "status": "PASS" if not failures else "FAIL",
            "training_count": len(training_ids), "holdout_count": len(holdout), "failures": failures}


def self_test() -> int:
    base = {"rules_version": "v3.6", "training_sample_ids": ["t1"],
            "labels_frozen_before_prediction": True, "predictions_generated": False}
    good = dict(base, holdout_events=[{"sample_id": "h1", "chart_id": "lx", "period": "M/A",
                                      "domain": "career", "agency": "Native", "md": "Mercury", "ad": "Mars",
                                      "evidence_scope": "blind_holdout"}])
    assert check_protocol(good)["status"] == "PASS"
    leaked = dict(base, holdout_events=[dict(good["holdout_events"][0], outcome_sign="positive")])
    assert "holdout_leakage" in {f["type"] for f in check_protocol(leaked)["failures"]}
    overlap = dict(base, holdout_events=[dict(good["holdout_events"][0], sample_id="t1")])
    assert "sample_overlap" in {f["type"] for f in check_protocol(overlap)["failures"]}
    unfrozen = dict(base, labels_frozen_before_prediction=False,
                    holdout_events=good["holdout_events"])
    assert "holdout_leakage" in {f["type"] for f in check_protocol(unfrozen)["failures"]}
    drift = dict(good, rules_version="v3.5")
    assert "rule_drift" in {f["type"] for f in check_protocol(drift)["failures"]}
    print("BLIND_GATE_SELF_TEST_PASS 5")
    return 0


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--rules-version", default="v3.6")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(list(argv) if argv is not None else None)
    if args.self_test:
        return self_test()
    if not args.manifest:
        parser.error("--manifest is required unless --self-test is used")
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    report = check_protocol(manifest, args.rules_version)
    output = json.dumps(report, ensure_ascii=False, indent=2)
    if args.report:
        args.report.write_text(output + "\n", encoding="utf-8")
    else:
        print(output)
    return 0 if report["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
