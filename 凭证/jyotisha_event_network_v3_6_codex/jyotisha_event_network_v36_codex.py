#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Executable contract for the Jyotiṣa event-network model v3.6.

The module is deliberately conservative.  It checks stage completeness and
labels evidence scope; it does not turn an observed sample label into a
prediction and it never turns the MD/AD relative house into a deterministic
positive/negative sign.

Usage:
    python jyotisha_event_network_v36_codex.py --input samples_ld_lx_v3_6_codex.json \
        --report validation_report_v3_6_codex.json
    python jyotisha_event_network_v36_codex.py --self-test
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


VERSION = "v3.6"
SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]
SIGN_ALIASES = {s.lower(): i for i, s in enumerate(SIGNS)}
SIGN_ALIASES.update({"白羊": 0, "金牛": 1, "双子": 2, "巨蟹": 3, "狮子": 4,
                     "处女": 5, "天秤": 6, "天蝎": 7, "射手": 8, "摩羯": 9,
                     "水瓶": 10, "双鱼": 11})

PROCESS_BY_RELATIVE_HOUSE = {
    1: "identity_merge",
    2: "stock_retention",
    3: "initiation_effort",
    4: "base_internalization",
    5: "generation_selection",
    6: "friction_obligation",
    7: "exchange_counterparty",
    8: "transformation_dependency",
    9: "trajectory_meaning",
    10: "execution_publicization",
    11: "external_realization",
    12: "exit_externalization",
}
RISK_PRIOR_HOUSES = {6, 8, 12}
STRONG_SAMBANDHA = {"exchange", "conjunction", "mutual_aspect"}
ALLOWED_PARTICIPATION = {"up", "down", "flat", "mixed", "unknown"}
ALLOWED_OUTCOME = {"positive", "negative", "mixed", "flat", "unknown"}
ALLOWED_MAGNITUDE = {"low", "medium", "high", "unknown"}


def sign_index(value: Any) -> Optional[int]:
    if value is None:
        return None
    if isinstance(value, int) and 0 <= value < 12:
        return value
    return SIGN_ALIASES.get(str(value).strip().lower())


def whole_sign_house(asc_sign: Any, planet_sign: Any) -> Optional[int]:
    asc = sign_index(asc_sign)
    planet = sign_index(planet_sign)
    if asc is None or planet is None:
        return None
    return (planet - asc) % 12 + 1


def _failure(code: str, detail: str, severity: str = "error") -> Dict[str, str]:
    return {"type": code, "detail": detail, "severity": severity}


def build_natal_topology(chart: Dict[str, Any]) -> Dict[str, Any]:
    """Build only primary lordship→placement routes plus explicit modifiers."""
    asc_sign = chart.get("asc_sign")
    planets = chart.get("planets", {})
    edges: List[Dict[str, Any]] = []
    nodes: Dict[str, Any] = {}
    failures: List[Dict[str, str]] = []
    for name, raw in planets.items():
        raw = raw or {}
        sign = raw.get("sign")
        house = raw.get("house")
        if house is None:
            house = whole_sign_house(asc_sign, sign)
        nodes[name] = {"sign": sign, "house": house,
                       "lorded_houses": list(raw.get("lorded_houses", []))}
        if house is None:
            failures.append(_failure("data_missing", f"{name}: placement house unavailable"))
        for owned in raw.get("lorded_houses", []):
            if not isinstance(owned, int) or not 1 <= owned <= 12:
                failures.append(_failure("data_missing", f"{name}: invalid lorded house {owned}"))
                continue
            edges.append({"from_house": owned, "to_house": house,
                          "planet": name, "edge_type": "primary_lordship_placement",
                          "route_capable": True})

    # Sambandha never becomes an extra directed route unless a user explicitly
    # registers that edge as route_capable.  The default is modifier-only.
    modifiers: List[Dict[str, Any]] = []
    for rel in chart.get("sambandha", []):
        rel = dict(rel)
        rel.setdefault("route_capable", False)
        modifiers.append(rel)
        if rel.get("route_capable") is True and rel.get("from_house") and rel.get("to_house"):
            edges.append({"from_house": rel["from_house"], "to_house": rel["to_house"],
                          "planet": rel.get("planet"), "edge_type": "explicit_sambandha_route",
                          "route_capable": True})

    return {"asc_sign": asc_sign, "nodes": nodes, "edges": edges,
            "sambandha_modifiers": modifiers, "failures": failures}


def ad_module(event: Dict[str, Any], topology: Dict[str, Any]) -> Dict[str, Any]:
    ad = event.get("ad")
    node = topology["nodes"].get(ad)
    if node is None:
        return {"status": "missing", "failures": [_failure("ad_not_active", f"AD planet {ad!r} not in natal chart")]}
    return {"status": "active", "planet": ad, "placement_house": node.get("house"),
            "owned_houses": node.get("lorded_houses", []), "failures": []}


def pair_process(event: Dict[str, Any], topology: Dict[str, Any]) -> Dict[str, Any]:
    md = event.get("md")
    ad = event.get("ad")
    md_node = topology["nodes"].get(md, {})
    ad_node = topology["nodes"].get(ad, {})
    md_sign = sign_index(event.get("md_sign", md_node.get("sign")))
    ad_sign = sign_index(event.get("ad_sign", ad_node.get("sign")))
    if md_sign is None or ad_sign is None:
        return {"status": "missing", "failures": [_failure("data_missing", "MD/AD sign unavailable")]}
    relative = (ad_sign - md_sign) % 12 + 1
    return {"status": "computed", "relative_house": relative,
            "process_operator": PROCESS_BY_RELATIVE_HOUSE[relative],
            "risk_prior": "elevated_6_8_12" if relative in RISK_PRIOR_HOUSES else "baseline",
            "risk_is_not_outcome_sign": True, "failures": []}


def md_transmission(event: Dict[str, Any], topology: Dict[str, Any]) -> Dict[str, Any]:
    md, ad = event.get("md"), event.get("ad")
    matched = []
    for rel in topology.get("sambandha_modifiers", []):
        pair = {rel.get("planet_a"), rel.get("planet_b")} & {md, ad}
        if pair == {md, ad}:
            matched.append(rel)
    strong = [r for r in matched if str(r.get("type", "")).lower() in STRONG_SAMBANDHA]
    required = bool(event.get("md_transmission_required", False))
    if strong:
        return {"status": "confirmed", "relations": strong, "required": required, "failures": []}
    failures = []
    if required:
        failures.append(_failure("md_transmission_unconfirmed",
                                 "no explicit strong MD↔AD sambandha; modifier-only relation cannot satisfy required transfer"))
    return {"status": "unconfirmed", "relations": matched, "required": required,
            "failures": failures}


def domain_confirmation(event: Dict[str, Any], chart: Dict[str, Any]) -> Dict[str, Any]:
    required = event.get("domain_requirements", {}) or {}
    missing: List[Dict[str, str]] = []
    houses = set(event.get("available_houses", []))
    for house in required.get("houses", []):
        if house not in houses:
            missing.append(_failure("domain_varga_missing", f"required house evidence missing: {house}"))
    if required.get("karaka") and required["karaka"] not in event.get("available_karakas", []):
        missing.append(_failure("domain_varga_missing", f"required karaka evidence missing: {required['karaka']}"))
    if required.get("varga") and required["varga"] not in chart.get("vargas", {}):
        missing.append(_failure("domain_varga_missing", f"required varga evidence missing: {required['varga']}"))
    if required.get("strength") and required["strength"] not in event.get("available_strength", []):
        missing.append(_failure("strength_missing", f"required strength evidence missing: {required['strength']}"))
    if not required:
        return {"status": "not_required", "failures": []}
    return {"status": "confirmed" if not missing else "missing", "failures": missing}


def derive_flow(participation: str, outcome_sign: str) -> str:
    if participation == "mixed" or outcome_sign == "mixed":
        return "mixed"
    if participation == "up" and outcome_sign == "positive":
        return "expansionary"
    if participation == "up" and outcome_sign in {"negative", "mixed", "flat"}:
        return "compensatory"
    if participation == "down" and outcome_sign == "negative":
        return "contraction"
    if participation == "down" and outcome_sign == "positive":
        return "efficiency_gain"
    return "unknown"


def outcome(event: Dict[str, Any]) -> Dict[str, Any]:
    participation = str(event.get("participation", "unknown"))
    outcome_sign = str(event.get("outcome_sign", "unknown"))
    magnitude = str(event.get("magnitude", "unknown"))
    failures: List[Dict[str, str]] = []
    if participation not in ALLOWED_PARTICIPATION:
        failures.append(_failure("data_missing", f"invalid participation label: {participation}"))
        participation = "unknown"
    if outcome_sign not in ALLOWED_OUTCOME:
        failures.append(_failure("data_missing", f"invalid outcome_sign label: {outcome_sign}"))
        outcome_sign = "unknown"
    if magnitude not in ALLOWED_MAGNITUDE:
        failures.append(_failure("data_missing", f"invalid magnitude label: {magnitude}"))
        magnitude = "unknown"
    flow = derive_flow(participation, outcome_sign)
    declared_flow = event.get("flow")
    if declared_flow is not None and declared_flow != flow:
        failures.append(_failure("flow_label_mismatch",
                                 f"declared flow {declared_flow!r} != derived flow {flow!r}"))
    return {"status": "observed" if event.get("observed_text") else "missing",
            "participation": participation, "flow": flow,
            "declared_flow": declared_flow, "outcome_sign": outcome_sign,
            "magnitude": magnitude, "failures": failures}


def evaluate_event(event: Dict[str, Any], chart: Dict[str, Any]) -> Dict[str, Any]:
    topology = build_natal_topology(chart)
    ad = ad_module(event, topology)
    pair = pair_process(event, topology)
    transmission = md_transmission(event, topology)
    domain = domain_confirmation(event, chart)
    obs = outcome(event)
    failures = topology.get("failures", []) + ad["failures"] + pair["failures"] + transmission["failures"] + domain["failures"] + obs["failures"]
    stage_ok = {
        "NatalTopology": not topology.get("failures"),
        "ADModule": ad["status"] == "active",
        "PairProcess": pair["status"] == "computed",
        "MDTransmission": not (transmission["required"] and transmission["status"] != "confirmed"),
        "DomainConfirmation": domain["status"] in {"confirmed", "not_required"},
        "Outcome": obs["status"] == "observed",
    }
    scope = event.get("evidence_scope", "unknown")
    if scope == "training_fit":
        validation = "TRAINING_ONLY"
    elif scope == "blind_holdout":
        validation = "BLIND_HOLDOUT_CANDIDATE" if all(stage_ok.values()) else "BLIND_HOLDOUT_INCOMPLETE"
    else:
        validation = "UNSCOPED"
    if not all(stage_ok.values()):
        validation = validation + ":INCOMPLETE"
    return {"sample_id": event.get("sample_id"), "chart_id": event.get("chart_id"),
            "period": event.get("period"), "domain": event.get("domain"),
            "agency": event.get("agency"), "evidence_scope": scope,
            "validation_status": validation, "stage_ok": stage_ok,
            "natal_topology": {"edges": topology["edges"], "modifiers": topology["sambandha_modifiers"]},
            "ADModule": ad, "PairProcess": pair, "MDTransmission": transmission,
            "DomainConfirmation": domain, "Outcome": obs,
            "failure_type": event.get("failure_type"),
            "declared_failure_type": event.get("failure_type"),
            "failures": failures, "observed_text": event.get("observed_text", "")}


def evaluate_dataset(data: Dict[str, Any]) -> Dict[str, Any]:
    if data.get("version") != VERSION:
        raise ValueError(f"expected dataset version {VERSION}, got {data.get('version')!r}")
    charts = data.get("charts", {})
    fallback_chart = data.get("chart", {})
    results = [evaluate_event(event, charts.get(event.get("chart_id"), fallback_chart))
               for event in data.get("events", [])]
    return {"version": VERSION, "chart_id": data.get("chart_id"),
            "event_count": len(results), "results": results,
            "blind_holdout_count": sum(r["evidence_scope"] == "blind_holdout" for r in results),
            "training_only_count": sum(r["evidence_scope"] == "training_fit" for r in results),
            "incomplete_count": sum(not all(r["stage_ok"].values()) for r in results)}


def self_test() -> int:
    chart = {"asc_sign": "Libra", "planets": {
        "Saturn": {"sign": "Scorpio", "lorded_houses": [4, 5]},
        "Moon": {"sign": "Taurus", "lorded_houses": [10]},
    }, "sambandha": [{"planet_a": "Saturn", "planet_b": "Moon", "type": "mutual_aspect"}]}
    topology = build_natal_topology(chart)
    assert not any(e["edge_type"] == "explicit_sambandha_route" for e in topology["edges"]), "aspect invented a route"
    event = {"sample_id": "self", "chart_id": "t", "md": "Saturn", "ad": "Moon",
             "period": "canary", "evidence_scope": "training_fit", "observed_text": "activity up, outcome down",
             "participation": "up", "outcome_sign": "negative", "magnitude": "medium",
             "domain": "career", "agency": "Native"}
    result = evaluate_event(event, chart)
    assert result["PairProcess"]["relative_house"] == 7, "relative house calculation failed"
    assert result["PairProcess"]["risk_is_not_outcome_sign"] is True
    assert result["Outcome"]["flow"] == "compensatory"
    d7 = {"asc_sign": "Leo", "planets": {"Mars": {"sign": "Capricorn", "house": 6, "lorded_houses": [4, 9]},
                                                "Jupiter": {"sign": "Aries", "house": 9, "lorded_houses": [5, 8]}}}
    d7t = build_natal_topology(d7)
    assert d7t["nodes"]["Mars"]["house"] == 6, "D7 Mars correction regressed"
    print("SELF_TEST_PASS 4")
    return 0


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(list(argv) if argv is not None else None)
    if args.self_test:
        return self_test()
    if not args.input:
        parser.error("--input is required unless --self-test is used")
    data = json.loads(args.input.read_text(encoding="utf-8"))
    report = evaluate_dataset(data)
    output = json.dumps(report, ensure_ascii=False, indent=2)
    if args.report:
        args.report.write_text(output + "\n", encoding="utf-8")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
