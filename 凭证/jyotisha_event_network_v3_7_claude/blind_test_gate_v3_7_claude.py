#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mechanical blind-holdout gate for the v3.7 event-network study (Claude-A 修订候选).

v3.6 -> v3.7 三处：
  1. 空 holdout 不再报 PASS。0 个样本证明不了任何事，状态改 NOT_RUN 并非零退出。
  2. 标签泄漏检查改为**递归**。v3.6 只对顶层键求交，标签藏进 event["outcome"]
     这样嵌一层就穿门（实测 status=PASS、零 failure）。
  3. 预测必须有落点。v3.6 的 predictions_generated 是个布尔旗标、无载荷，
     整个包没有任何地方可以存放预测；现在声明已生成就必须给出 predictions。

The gate intentionally knows nothing about astrological meaning.  It only
checks protocol integrity: holdout IDs must be disjoint, labels must be
absent before the prediction pass, and the frozen rule version must match.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional  # noqa: F401


LABEL_FIELDS = {"participation", "flow", "outcome_sign", "magnitude", "observed_text", "failure_type"}
REQUIRED_FEATURE_FIELDS = {"sample_id", "chart_id", "period", "domain", "agency", "md", "ad"}


def fail(code: str, detail: str) -> Dict[str, str]:
    return {"type": code, "detail": detail}


def collect_label_leaks(obj: Any, path: str = "") -> List[str]:
    """递归找结果标签。v3.6 只查顶层键，嵌一层即穿门。"""
    hits: List[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            here = "%s.%s" % (path, k) if path else str(k)
            if k in LABEL_FIELDS and v not in (None, "", [], {}):
                hits.append(here)
            hits.extend(collect_label_leaks(v, here))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            hits.extend(collect_label_leaks(v, "%s[%d]" % (path, i)))
    return hits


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
    # v3.6 这里还有一支 predictions_generated and not labels_frozen —— 被上一条无条件
    # 检查完全吸收，永远不可能新增 failure，却制造"有两道独立闸"的观感。删掉，换成
    # 真正缺的那一条：声明已生成预测，就必须给出预测本身。
    if manifest.get("predictions_generated", False):
        preds = manifest.get("predictions")
        if not preds:
            failures.append(fail("prediction_missing",
                                 "predictions_generated=true but manifest carries no 'predictions' payload"))
        elif isinstance(preds, list) and len(preds) != len(holdout):
            failures.append(fail("prediction_missing",
                                 "predictions count %d != holdout count %d" % (len(preds), len(holdout))))
    for i, event in enumerate(holdout):
        missing = REQUIRED_FEATURE_FIELDS - set(event)
        if missing:
            failures.append(fail("data_missing", f"holdout[{i}] missing feature fields: {sorted(missing)}"))
        leaked = sorted(set(collect_label_leaks(event)))
        if leaked:
            failures.append(fail("holdout_leakage", f"holdout[{i}] exposes labels: {leaked}"))
        if event.get("evidence_scope") not in (None, "blind_holdout"):
            failures.append(fail("holdout_leakage", f"holdout[{i}] evidence_scope is not blind_holdout"))
    # v3.6：holdout 为空时 failures 也为空 => 报 PASS 且退出码 0。README 散文诚实写了
    # holdout=0，机器层却给出一个读起来像"研究已通过"的绿灯。**缺件必须与不过分开报。**
    if not holdout:
        status = "NOT_RUN"
        notes = ("holdout is empty: nothing was tested. "
                 "labels_frozen_before_prediction is vacuously true over an empty set.")
    elif failures:
        status, notes = "FAIL", "protocol violations listed in failures"
    else:
        status, notes = "PASS", "protocol format checks passed (this is NOT evidence of model validity)"
    return {"protocol": "v3.7-blind-gate-1", "status": status, "notes": notes,
            "training_count": len(training_ids), "holdout_count": len(holdout), "failures": failures}


def self_test() -> int:
    base = {"rules_version": "v3.6", "training_sample_ids": ["t1"],
            "labels_frozen_before_prediction": True, "predictions_generated": False}
    good = dict(base, holdout_events=[{"sample_id": "h1", "chart_id": "lx", "period": "M/A",
                                      "domain": "career", "agency": "Native", "md": "Mercury", "ad": "Mars",
                                      "evidence_scope": "blind_holdout"}])
    assert check_protocol(good)["status"] == "PASS"
    # ★v3.7 新增三条：每条在 v3.6 都报 PASS。
    empty = dict(base, holdout_events=[])
    assert check_protocol(empty)["status"] == "NOT_RUN", "empty holdout must not read as PASS"
    nested = dict(base, holdout_events=[dict(good["holdout_events"][0],
                                             outcome={"outcome_sign": "positive"})])
    assert "holdout_leakage" in {f["type"] for f in check_protocol(nested)["failures"]}, "nested leak must be caught"
    noload = dict(good, predictions_generated=True)
    assert "prediction_missing" in {f["type"] for f in check_protocol(noload)["failures"]}, "prediction payload required"
    leaked = dict(base, holdout_events=[dict(good["holdout_events"][0], outcome_sign="positive")])
    assert "holdout_leakage" in {f["type"] for f in check_protocol(leaked)["failures"]}
    overlap = dict(base, holdout_events=[dict(good["holdout_events"][0], sample_id="t1")])
    assert "sample_overlap" in {f["type"] for f in check_protocol(overlap)["failures"]}
    unfrozen = dict(base, labels_frozen_before_prediction=False,
                    holdout_events=good["holdout_events"])
    assert "holdout_leakage" in {f["type"] for f in check_protocol(unfrozen)["failures"]}
    drift = dict(good, rules_version="v3.5")
    assert "rule_drift" in {f["type"] for f in check_protocol(drift)["failures"]}
    print("BLIND_GATE_SELF_TEST_PASS 8")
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
    # PASS=0 / FAIL=2 / NOT_RUN=3。绿灯只发给真的跑过的。
    return {"PASS": 0, "FAIL": 2}.get(report["status"], 3)


if __name__ == "__main__":
    raise SystemExit(main())
