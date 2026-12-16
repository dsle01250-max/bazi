#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A28 anonymous circular-partition compatibility sweep.

Standard-library only. Exhaustive for the declared finite grammar:
all relative boundary-coincidence offsets and one representative in each
open offset interval, under both orientations, for the listed equal-width
circular partitions. It is not a historical-source audit or a proof that
two traditions use the same partition.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import lcm
import argparse
import csv
import json
from pathlib import Path

PARTITION_SIZES = (12, 24, 27, 28, 30, 36, 60)


def qindex(x, n, offset=Fraction(0), orientation=1):
    y = (orientation * (x - offset)) % 1
    z = y * n
    return z.numerator // z.denominator


def overlap_profile(n, m, delta, orientation=1):
    """Exact bipartite overlap graph for two equal-width circular partitions."""
    boundaries_a = {Fraction(k, n) for k in range(n)}
    boundaries_b = {
        (delta + orientation * Fraction(k, m)) % 1 for k in range(m)
    }
    bounds = sorted(boundaries_a | boundaries_b | {Fraction(0), Fraction(1)})
    weights = defaultdict(Fraction)

    for left, right in zip(bounds[:-1], bounds[1:]):
        if right <= left:
            continue
        midpoint = (left + right) / 2
        i = qindex(midpoint, n)
        j = qindex(midpoint, m, delta, orientation)
        weights[(i, j)] += right - left

    adj_a = {i: set() for i in range(n)}
    adj_b = {j: set() for j in range(m)}
    for i, j in weights:
        adj_a[i].add(j)
        adj_b[j].add(i)

    graph = {("A", i): [("B", j) for j in adj_a[i]] for i in range(n)}
    graph.update({("B", j): [("A", i) for i in adj_b[j]] for j in range(m)})
    seen, components = set(), []
    for node in graph:
        if node in seen:
            continue
        stack, component = [node], []
        seen.add(node)
        while stack:
            current = stack.pop()
            component.append(current)
            for nxt in graph[current]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        components.append(component)

    degree_a = Counter(len(adj_a[i]) for i in range(n))
    degree_b = Counter(len(adj_b[j]) for j in range(m))
    component_sizes = Counter(len(component) for component in components)
    signature = (
        len(weights),
        len(components),
        tuple(sorted(degree_a.items())),
        tuple(sorted(degree_b.items())),
        tuple(sorted(component_sizes.items())),
    )
    weight_histogram = Counter(weights.values())
    return signature, weight_histogram


def signature_summary(signature):
    return {
        "common_refinement_cells": signature[0],
        "connected_components": signature[1],
        "degree_A_histogram": {str(k): v for k, v in signature[2]},
        "degree_B_histogram": {str(k): v for k, v in signature[3]},
        "component_size_histogram": {str(k): v for k, v in signature[4]},
    }


def sweep_pair(n, m):
    """Sweep all coincidence offsets and generic interval representatives."""
    L = lcm(n, m)
    signatures = Counter()
    aligned_signature = None
    generic_signature = None

    for orientation in (1, -1):
        for q in range(2 * L):
            delta = Fraction(q, 2 * L)
            signature, _ = overlap_profile(n, m, delta, orientation)
            signatures[signature] += 1
            if q % 2 == 0 and aligned_signature is None:
                aligned_signature = signature
            if q % 2 == 1 and generic_signature is None:
                generic_signature = signature

    if len(signatures) != 2:
        raise AssertionError(
            f"expected aligned and generic incidence classes for {n},{m}; "
            f"got {len(signatures)}"
        )
    return {
        "N": n,
        "M": m,
        "LCM": L,
        "configurations": 4 * L,
        "aligned_configurations": 2 * L,
        "generic_configurations": 2 * L,
        "unique_incidence_signatures": len(signatures),
        "aligned": signature_summary(aligned_signature),
        "generic": signature_summary(generic_signature),
    }


def phase_sum_difference_audit(n):
    """Enumerate (moon,sun)->(difference,sum) on Z_n x Z_n."""
    outputs = Counter()
    kernel = []
    for moon in range(n):
        for sun in range(n):
            out = ((moon - sun) % n, (moon + sun) % n)
            outputs[out] += 1
            if out == (0, 0):
                kernel.append((moon, sun))
    return {
        "grid_modulus": n,
        "domain_size": n * n,
        "image_size": len(outputs),
        "kernel": kernel,
        "fiber_histogram": {
            str(k): v for k, v in sorted(Counter(outputs.values()).items())
        },
        "matrix": [[1, -1], [1, 1]],
        "determinant": 2,
        "continuous_torus_degree": 2,
    }


def origin_shift_audit(n):
    """Check common-origin invariance of difference and doubled shift of sum."""
    checks = 0
    for offset in range(n):
        for moon in range(n):
            for sun in range(n):
                delta0 = (moon - sun) % n
                delta1 = ((moon - offset) - (sun - offset)) % n
                sum0 = (moon + sun) % n
                sum1 = ((moon - offset) + (sun - offset)) % n
                assert delta0 == delta1
                assert sum1 == (sum0 - 2 * offset) % n
                checks += 1
    return {
        "grid_modulus": n,
        "checks": checks,
        "difference_invariant": True,
        "sum_shift": "-2*offset mod n",
    }


def electional_partition_examples():
    jie, _ = overlap_profile(12, 12, Fraction(315, 360), 1)
    terms, _ = overlap_profile(12, 24, Fraction(315, 360), 1)
    return {
        "tropical_12_sector_vs_12_jie": signature_summary(jie),
        "tropical_12_sector_vs_24_solar_terms": signature_summary(terms),
    }


def build_metrics():
    pair_results = [
        sweep_pair(n, m) for n, m in combinations(PARTITION_SIZES, 2)
    ]
    total_configurations = sum(row["configurations"] for row in pair_results)
    phase = phase_sum_difference_audit(360)
    if phase["domain_size"] != 129600 or phase["image_size"] != 64800:
        raise AssertionError("unexpected difference/sum image size")
    if phase["kernel"] != [(0, 0), (180, 180)]:
        raise AssertionError("unexpected difference/sum kernel")

    origin = origin_shift_audit(12)
    examples = electional_partition_examples()
    karana_to_tithi = [i // 2 for i in range(60)]
    karana_fibers = Counter(karana_to_tithi)
    assert len(karana_fibers) == 30 and set(karana_fibers.values()) == {2}

    return {
        "node": "XVAL-011-A28",
        "method": "MFP-v2.1",
        "status": "EXHAUSTIVE_WITHIN_DECLARED_FINITE_OFFSET_ORIENTATION_GRAMMAR",
        "partition_sizes": list(PARTITION_SIZES),
        "pair_count": len(pair_results),
        "relative_offset_orientation_configurations": total_configurations,
        "orientation_set": [1, -1],
        "offset_grid": (
            "q/(2*lcm(N,M)); even q enumerates all boundary-coincidence "
            "offsets; odd q gives one representative in every open interval "
            "between them"
        ),
        "pair_results": pair_results,
        "phase_sum_difference_map": phase,
        "common_origin_shift_audit": origin,
        "electional_partition_examples": examples,
        "tithi_karana_refinement": {
            "fine_states": 60,
            "coarse_states": 30,
            "mapping": "tithi_index=floor(karana_index/2)",
            "fiber_histogram": {"2": 30},
            "group_homomorphism": False,
            "relation": (
                "same-origin interval-partition refinement; not a "
                "cyclic-group homomorphism"
            ),
        },
        "equal_sector_widths_degrees": {
            str(n): str(Fraction(360, n)) for n in PARTITION_SIZES
        },
        "limitations": [
            "Uniform 28-sector results are abstract baselines only; Arabic manazil and Chinese xiu require source-defined star boundaries and coordinate frames.",
            "Incidence signatures are not a proof of graph isomorphism between historical systems.",
            "No historical source rules were semantically validated in this node.",
            "No real-time ephemeris or source-specific electional algorithm was executed here.",
            "Continuous overlap weights are not fully enumerated; the sweep is exhaustive for combinatorial boundary-topology regimes and orientation in the declared grammar.",
        ],
    }


def build_partition_csv(metrics):
    rows = []
    for pair in metrics["pair_results"]:
        for phase_name in ("aligned", "generic"):
            summary = pair[phase_name]
            rows.append({
                "N": pair["N"],
                "M": pair["M"],
                "LCM": pair["LCM"],
                "phase_class": phase_name.upper(),
                "orientation_configs": 2 * pair["LCM"],
                "common_refinement_cells": summary["common_refinement_cells"],
                "connected_components": summary["connected_components"],
                "degree_A_histogram": json.dumps(summary["degree_A_histogram"], sort_keys=True),
                "degree_B_histogram": json.dumps(summary["degree_B_histogram"], sort_keys=True),
                "component_size_histogram": json.dumps(summary["component_size_histogram"], sort_keys=True),
            })
    from io import StringIO
    buf = StringIO()
    fields = list(rows[0])
    writer = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def self_test():
    metrics = build_metrics()
    assert metrics["pair_count"] == 21
    assert metrics["relative_offset_orientation_configurations"] == 17016
    p27_28 = next(p for p in metrics["pair_results"] if (p["N"], p["M"]) == (27, 28))
    assert p27_28["aligned"]["common_refinement_cells"] == 54
    assert p27_28["generic"]["common_refinement_cells"] == 55
    p30_60 = next(p for p in metrics["pair_results"] if (p["N"], p["M"]) == (30, 60))
    assert p30_60["aligned"]["connected_components"] == 30
    assert p30_60["aligned"]["degree_A_histogram"] == {"2": 30}
    jie = metrics["electional_partition_examples"]["tropical_12_sector_vs_12_jie"]
    assert jie["common_refinement_cells"] == 24 and jie["connected_components"] == 1
    assert jie["degree_A_histogram"] == {"2": 12} and jie["degree_B_histogram"] == {"2": 12}
    terms = metrics["electional_partition_examples"]["tropical_12_sector_vs_24_solar_terms"]
    assert terms["common_refinement_cells"] == 24 and terms["connected_components"] == 12
    assert terms["degree_A_histogram"] == {"2": 12} and terms["degree_B_histogram"] == {"1": 24}
    return {
        "status": "PASS",
        "pair_count": metrics["pair_count"],
        "relative_offset_orientation_configurations": metrics["relative_offset_orientation_configurations"],
        "phase_map_domain": metrics["phase_sum_difference_map"]["domain_size"],
        "phase_map_image": metrics["phase_sum_difference_map"]["image_size"],
        "phase_map_kernel_size": len(metrics["phase_sum_difference_map"]["kernel"]),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default=None)
    args = parser.parse_args()
    metrics = build_metrics()
    metrics["self_test"] = self_test()
    if args.out_dir:
        out_dir = Path(args.out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "xval011_a28_metrics.json").write_text(
            json.dumps(metrics, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        (out_dir / "xval011_a28_partition_sweep.csv").write_text(
            build_partition_csv(metrics), encoding="utf-8"
        )
    print(json.dumps(metrics, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
