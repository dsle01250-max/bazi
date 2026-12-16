#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A29-EXT: exact lunar-state partition and election-rule mathematics.

Standard-library only. The model deliberately uses anonymous equal-width
quantizers. It does not assert that any historical mansion boundary is equal.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, log2
from pathlib import Path
import argparse, csv, json, random

GRID = 7560
GRID_UNIT_DEGREES = "1/21"
LEVELS = (2, 8, 12, 27, 28, 30, 60)

def q(x: int, bins: int, n: int = GRID) -> int:
    return (x * bins) // n

def entropy_counts(counts) -> float:
    total = sum(counts)
    return -sum((c / total) * log2(c / total) for c in counts if c)

def fraction_text(a: int, b: int) -> str:
    f = Fraction(a, b)
    return f"{f.numerator}/{f.denominator}"

def _product(values):
    out = 1
    for v in values:
        out *= v
    return out

def same_angle_joint(bins):
    counts = Counter()
    for x in range(GRID):
        counts[tuple(q(x, n) for n in bins)] += 1
    marginal = []
    for i, _ in enumerate(bins):
        c = Counter()
        for key, v in counts.items():
            c[key[i]] += v
        marginal.append(c)
    h = [entropy_counts(c.values()) for c in marginal]
    hj = entropy_counts(counts.values())
    fibers = Counter(counts.values())
    return {
        "bins": list(bins), "cartesian": _product(bins),
        "support": len(counts),
        "support_fraction": fraction_text(len(counts), _product(bins)),
        "marginal_entropy_bits": h, "joint_entropy_bits": hj,
        "total_correlation_bits": sum(h) - hj,
        "fiber_histogram": {str(k): v for k, v in sorted(fibers.items())},
        "fiber_min": min(counts.values()), "fiber_max": max(counts.values()),
        "domain_states": GRID, "residual_entropy_bits": log2(GRID) - hj,
    }

def same_angle_support_rows(name, bins):
    counts = Counter()
    for x in range(GRID):
        counts[tuple(q(x, n) for n in bins)] += 1
    rows = []
    for key, value in sorted(counts.items()):
        row = {"feature_set": name, "fiber_states": value}
        for i, label in enumerate(key):
            row[f"Q{bins[i]}_label"] = label
        rows.append(row)
    return rows

def pair_period_counts(n: int, m: int, sign: int, offset: int):
    d = gcd(n, m)
    period = GRID // d
    counts = Counter()
    for x in range(period):
        a = q(x, n)
        b = q((sign * x + offset) % GRID, m)
        counts[(a, b)] += 1
    return counts, d, period

def expand_period_pair_counts(counts, n: int, m: int, sign: int, repeat: int):
    out = Counter()
    dn, dm = n // repeat, m // repeat
    for (a, b), value in counts.items():
        for t in range(repeat):
            out[((a + t * dn) % n,
                 (b + sign * t * dm) % m)] += value
    return out

def best_affine_map(counts, source_bins: int, target_bins: int):
    best = None
    for a in range(target_bins):
        for c in range(target_bins):
            score = sum(counts.get((i, (a * i + c) % target_bins), 0)
                        for i in range(source_bins))
            candidate = (score, a, c)
            if best is None or candidate > best:
                best = candidate
    score, a, c = best
    return {
        "period_matches": score, "accuracy": score / sum(counts.values()),
        "a": a, "c": c, "candidate_maps": target_bins * target_bins,
    }

def pair_offset_sweep():
    rows, summary, total_classes = [], {}, 0
    for n, m in combinations(LEVELS, 2):
        width_gcd = gcd(GRID // n, GRID // m)
        support_hist = Counter()
        forward_best = reverse_best = 0.0
        for sign in (1, -1):
            for r in range(width_gcd):
                counts, repeat, period = pair_period_counts(n, m, sign, r)
                full_support = len(counts) * repeat
                full_fibers = Counter(v * repeat for v in counts.values())
                full_counts = expand_period_pair_counts(counts, n, m, sign, repeat)
                fwd = best_affine_map(full_counts, n, m)
                reverse_counts = Counter({(b, a): v for (a, b), v in full_counts.items()})
                rev = best_affine_map(reverse_counts, m, n)
                forward_best = max(forward_best, fwd["accuracy"])
                reverse_best = max(reverse_best, rev["accuracy"])
                support_hist[full_support] += 1
                rows.append({
                    "source_bins": n, "target_bins": m, "orientation": sign,
                    "offset_class": r, "offset_classes_for_pair": width_gcd,
                    "period_states": period, "repeat_factor": repeat,
                    "joint_support": full_support, "cartesian": n * m,
                    "support_fraction": fraction_text(full_support, n * m),
                    "fiber_min": min(full_fibers), "fiber_max": max(full_fibers),
                    "fiber_histogram": json.dumps(
                        {str(k): v for k, v in sorted(full_fibers.items())},
                        separators=(",", ":")),
                    "best_forward_accuracy": fwd["accuracy"],
                    "best_forward_a": fwd["a"], "best_forward_c": fwd["c"],
                    "best_reverse_accuracy": rev["accuracy"],
                    "best_reverse_a": rev["a"], "best_reverse_c": rev["c"],
                })
        total_classes += 2 * width_gcd
        summary[f"Q{n}_Q{m}"] = {
            "relative_origin_classes_per_orientation": width_gcd,
            "orientations": [1, -1], "total_classes": 2 * width_gcd,
            "joint_support_histogram": {str(k): v for k, v in sorted(support_hist.items())},
            "minimum_support": min(support_hist), "maximum_support": max(support_hist),
            "cartesian": n * m,
            "best_affine_label_accuracy_forward": forward_best,
            "best_affine_label_accuracy_reverse": reverse_best,
            "affine_maps_per_class_forward": m * m,
            "affine_maps_per_class_reverse": n * n,
        }
    return rows, summary, total_classes

def cyclic_affine_homomorphisms(n: int, m: int):
    coeffs = [a for a in range(m) if (n * a) % m == 0]
    image_hist, nonconstant = Counter(), 0
    for a in coeffs:
        image_size = len({(a * x) % m for x in range(n)})
        image_hist[image_size] += m
        if image_size > 1:
            nonconstant += m
    return {
        "domain": f"Z{n}", "codomain": f"Z{m}",
        "valid_linear_coefficients": coeffs,
        "all_affine_homomorphisms": len(coeffs) * m,
        "nonconstant_affine_homomorphisms": nonconstant,
        "image_size_histogram": {str(k): v for k, v in sorted(image_hist.items())},
    }

def interval_intersection(a0, a1, b0, b1):
    return max(0, min(a1, b1) - max(a0, b0))

def cyclic_interval_intersection(start, length, seg_start, seg_end):
    end = start + length
    if end <= GRID:
        return interval_intersection(start, end, seg_start, seg_end)
    return (interval_intersection(start, GRID, seg_start, seg_end)
            + interval_intersection(0, end - GRID, seg_start, seg_end))

def exact_mdu_joint(nm: int, nd: int, nu: int):
    """Exact full Z_GRID^2 counts for M=m, D=m-s, U=m+s.

    For fixed m, U = 2m-D (mod GRID). Every quantizer-cell pair is counted
    by exact integer interval intersections; no floating-point sampling.
    """
    wm, wd, wu = GRID // nm, GRID // nd, GRID // nu
    counts = [0] * (nm * nd * nu)
    for m in range(GRID):
        im, twice_m = m // wm, 2 * m
        for j in range(nd):
            d0, d1 = j * wd, (j + 1) * wd
            for k in range(nu):
                u0, u1 = k * wu, (k + 1) * wu
                start = (twice_m - u1 + 1) % GRID
                c = cyclic_interval_intersection(start, wu, d0, d1)
                if c:
                    counts[(im * nd + j) * nu + k] += c
    return counts

def _marginal_counts(counts, dims, keep):
    out = Counter()
    for flat, value in enumerate(counts):
        if not value:
            continue
        idx, rem = [], flat
        for size in reversed(dims):
            idx.append(rem % size)
            rem //= size
        idx = tuple(reversed(idx))
        out[tuple(idx[i] for i in keep)] += value
    return out

def mutual_information(pair_counts):
    left, right = Counter(), Counter()
    total = sum(pair_counts.values())
    for (a, b), v in pair_counts.items():
        left[a] += v
        right[b] += v
    return sum((v / total) * log2((v * total) / (left[a] * right[b]))
               for (a, b), v in pair_counts.items())

def mdu_metrics(counts, dims):
    marginals = [_marginal_counts(counts, dims, (i,)) for i in range(3)]
    h, hj = [entropy_counts(c.values()) for c in marginals], entropy_counts(counts)
    pairs = {
        "M_D": mutual_information(_marginal_counts(counts, dims, (0, 1))),
        "M_U": mutual_information(_marginal_counts(counts, dims, (0, 2))),
        "D_U": mutual_information(_marginal_counts(counts, dims, (1, 2))),
    }
    support = sum(1 for v in counts if v)
    return {
        "bins_M_D_U": list(dims), "cartesian": _product(dims),
        "support": support, "support_fraction": fraction_text(support, _product(dims)),
        "domain_states": GRID * GRID, "sum_of_fibers": sum(counts),
        "marginal_entropy_bits": h, "joint_entropy_bits": hj,
        "total_correlation_bits": sum(h) - hj,
        "pairwise_mutual_information_bits": pairs,
        "fiber_min": min(v for v in counts if v), "fiber_max": max(counts),
    }

def mdu_support_rows(name, dims, counts):
    rows, nu, nd = [], dims[2], dims[1]
    for flat, value in enumerate(counts):
        if value:
            k, j, i = flat % nu, (flat // nu) % nd, flat // (nu * nd)
            rows.append({"feature_set": name, "M_bin": i, "D_bin": j,
                         "U_bin": k, "fiber_states": value})
    return rows

def random_label_permutation_control():
    base = Counter()
    for x in range(GRID):
        base[(q(x, 27), q(x, 28))] += 1
    rng, scores = random.Random(20261216), []
    for _ in range(64):
        perm = list(range(28))
        rng.shuffle(perm)
        relabeled = Counter({(a, perm[b]): v for (a, b), v in base.items()})
        scores.append(best_affine_map(relabeled, 27, 28)["accuracy"])
    return {
        "seed": 20261216, "permutations": len(scores),
        "mean_best_affine_accuracy": sum(scores) / len(scores),
        "max_best_affine_accuracy": max(scores),
        "min_best_affine_accuracy": min(scores),
        "control_scope": "64 deterministic random label permutations; sampled, not exhaustive",
    }

def build_metrics():
    same = {
        "M_Q12_Q27_Q28": same_angle_joint((12, 27, 28)),
        "D_Q2_Q8_Q30_Q60": same_angle_joint((2, 8, 30, 60)),
        "D_Q2_Q30_Q60": same_angle_joint((2, 30, 60)),
        "D_Q30_Q60": same_angle_joint((30, 60)),
        "M_Q27_Q28": same_angle_joint((27, 28)),
    }
    same_support_rows = []
    for name, bins in (
        ("M_Q12_Q27_Q28", (12, 27, 28)),
        ("D_Q2_Q8_Q30_Q60", (2, 8, 30, 60)),
        ("D_Q2_Q30_Q60", (2, 30, 60)),
        ("D_Q30_Q60", (30, 60)),
        ("M_Q27_Q28", (27, 28)),
    ):
        same_support_rows.extend(same_angle_support_rows(name, bins))
    offset_rows, offset_summary, offset_classes = pair_offset_sweep()
    homs = {}
    for n in LEVELS:
        for m in LEVELS:
            if n != m:
                homs[f"Z{n}_to_Z{m}"] = cyclic_affine_homomorphisms(n, m)

    triple_specs = {
        "Q12_M_Q30_D_Q27_U": (12, 30, 27),
        "Q27_M_Q30_D_Q27_U": (27, 30, 27),
        "Q28_M_Q30_D_Q27_U": (28, 30, 27),
        "Q12_M_Q60_D_Q27_U": (12, 60, 27),
        "Q28_M_Q8_D_Q27_U": (28, 8, 27),
        "Q12_M_Q2_D_Q27_U": (12, 2, 27),
        "Q27_M_Q2_D_Q27_U": (27, 2, 27),
        "Q28_M_Q2_D_Q27_U": (28, 2, 27),
        "Q12_M_Q30_D_Q28_U": (12, 30, 28),
        "INPUT_PERM_Q30_M_Q27_D_Q27_U": (30, 27, 27),
        "INPUT_PERM_Q27_M_Q27_D_Q30_U": (27, 27, 30),
    }
    triples, support_rows = {}, []
    for name, dims in triple_specs.items():
        counts = exact_mdu_joint(*dims)
        triples[name] = mdu_metrics(counts, dims)
        support_rows.extend(mdu_support_rows(name, dims, counts))

    n2 = GRID * GRID
    maps = {
        "M_D": {"matrix": [[0, 1], [-1, 1]], "determinant": 1,
                "smith_normal_form": [1, 1], "kernel": 1, "image": n2},
        "M_U": {"matrix": [[0, 1], [1, 1]], "determinant": -1,
                "smith_normal_form": [1, 1], "kernel": 1, "image": n2},
        "D_U": {"matrix": [[-1, 1], [1, 1]], "determinant": -2,
                "smith_normal_form": [1, 2], "kernel": gcd(2, GRID),
                "image": n2 // gcd(2, GRID)},
    }
    factor_checks = {
        "Karana_to_Tithi": {
            "formula": "T=floor(K/2)", "domain": "Q60(D)", "codomain": "Q30(D)",
            "surjective": True, "fiber_size": 2, "group_homomorphism": False,
            "counterexample": {"x": 59, "y": 1,
                "f((x+y) mod60)": 0, "(f(x)+f(y)) mod30": 29},
            "reverse_minimum_selector_bits": 1,
        },
        "Paksha_from_Tithi": {
            "formula": "P=floor(T/15)", "domain": "Q30(D)", "codomain": "Q2(D)",
            "surjective": True, "fiber_size": 15, "group_homomorphism": False,
            "reverse_minimum_selector_bits": "15-way residual",
        },
        "Paksha_from_Karana": {
            "formula": "P=floor(K/30)", "domain": "Q60(D)", "codomain": "Q2(D)",
            "surjective": True, "fiber_size": 30, "group_homomorphism": False,
            "reverse_minimum_selector_bits": "30-way residual",
        },
    }
    permuted = {name: triples[name] for name in (
        "Q27_M_Q30_D_Q27_U", "INPUT_PERM_Q30_M_Q27_D_Q27_U",
        "INPUT_PERM_Q27_M_Q27_D_Q30_U")}
    metrics = {
        "node": "XVAL-011-A29-EXT", "method": "MFP-v2.1",
        "status": "EXHAUSTIVE_WITHIN_DECLARED_FINITE_PARTITION_GRAMMAR",
        "grid": {"modulus": GRID, "unit_degrees": GRID_UNIT_DEGREES,
                 "states_1d": GRID, "states_2d": n2,
                 "quantizer_bins": list(LEVELS),
                 "equal_partition_warning": "Q27/Q28 are ideal equal-width prototypes only; actual Nakshatra, Manazil and Chinese Xiu boundaries remain source-defined."},
        "primitive_forms": {"M": "m", "D": "(m-s) mod GRID",
                            "U": "(m+s) mod GRID", "matrix_maps": maps},
        "anonymous_quantizers": {
            "Q2": "half-cycle / waxing-waning binary prototype on D",
            "Q8": "eight equal phase-sector prototype on D; origin is swept",
            "Q12": "twelve equal zodiac-sector prototype on M",
            "Q27": "twenty-seven equal lunar-longitude or sum sectors",
            "Q28": "twenty-eight equal mansion-sector prototype",
            "Q30": "thirty equal elongation sectors on D",
            "Q60": "sixty equal half-elongation sectors on D"},
        "same_coordinate_joint_support": same,
        "pairwise_origin_orientation_sweep": {
            "unordered_modulus_pairs": len(list(combinations(LEVELS, 2))),
            "reduced_offset_orientation_classes": offset_classes,
            "summary": offset_summary},
        "cyclic_group_affine_homomorphism_search": homs,
        "natural_factor_map_audit": factor_checks,
        "M_D_U_joint_support": triples,
        "input_variable_permutation_control": permuted,
        "random_label_permutation_control": random_label_permutation_control(),
        "negative_controls": {
            "all_21_modulus_pairs": True, "all_relative_origin_classes": True,
            "both_orientations": True, "all_affine_label_maps_per_pair_class": True,
            "all_directed_cyclic_homomorphisms": True,
            "input_variable_permutation": "three distinct assignments of (27,30,27) to M,D,U",
            "random_output_label_permutation": "64 deterministic samples",
            "real_ephemeris_control": "NOT_RUN",
            "actual_unequal_mansion_boundaries": "NOT_RUN",
            "source_rule_semantics": "OPEN"},
        "limits": [
            "No real ephemeris or historical source rules were used.",
            "No actual unequal Nakshatra, Manazil or Chinese Xiu boundary vectors were used.",
            "Q28 equal-sector results do not identify Manazil with Xiu.",
            "Q8 is an anonymous equal-octant control, not a universal phase nomenclature.",
            "This is a mathematical partition audit, not evidence of historical transmission.",
            "XVAL-015 untouched."],
    }
    return metrics, offset_rows, support_rows, same_support_rows

def assert_metrics(metrics, offset_rows, support_rows, same_support_rows):
    assert metrics["grid"]["states_1d"] == 7560
    assert metrics["grid"]["states_2d"] == 7560 * 7560
    assert metrics["primitive_forms"]["matrix_maps"]["D_U"]["kernel"] == 2
    same = metrics["same_coordinate_joint_support"]
    assert same["M_Q12_Q27_Q28"]["support"] == 60
    assert same["D_Q2_Q8_Q30_Q60"]["support"] == 64
    assert same["D_Q30_Q60"]["support"] == 60
    assert metrics["pairwise_origin_orientation_sweep"]["unordered_modulus_pairs"] == 21
    assert metrics["pairwise_origin_orientation_sweep"]["reduced_offset_orientation_classes"] == 7200
    hom = metrics["cyclic_group_affine_homomorphism_search"]
    assert hom["Z27_to_Z28"]["nonconstant_affine_homomorphisms"] == 0
    assert hom["Z28_to_Z27"]["nonconstant_affine_homomorphisms"] == 0
    tri = metrics["M_D_U_joint_support"]
    assert tri["Q27_M_Q30_D_Q27_U"]["support"] == 3078
    assert tri["Q27_M_Q30_D_Q27_U"]["support_fraction"] == "19/135"
    assert abs(tri["Q27_M_Q30_D_Q27_U"]["total_correlation_bits"] - 3.254678025059638) < 1e-10
    assert tri["Q12_M_Q30_D_Q27_U"]["support"] == 2268
    assert tri["Q28_M_Q30_D_Q27_U"]["support"] == 3204
    assert tri["Q12_M_Q60_D_Q27_U"]["support"] == 4248
    assert tri["Q28_M_Q8_D_Q27_U"]["support"] == 1408
    assert all(abs(v) < 1e-10 for v in tri["Q28_M_Q30_D_Q27_U"]["pairwise_mutual_information_bits"].values())
    assert len(offset_rows) == 7200
    assert len(support_rows) == sum(v["support"] for v in tri.values())
    assert len(same_support_rows) == sum(v["support"] for v in same.values())
    return {
        "status": "PASS", "grid_1d": 7560, "grid_2d": 7560 * 7560,
        "offset_orientation_classes": len(offset_rows),
        "mdu_feature_sets": len(tri), "mdu_joint_support_rows": len(support_rows),
        "same_coordinate_joint_support_rows": len(same_support_rows),
        "A29_NTY_reproduction": "PASS",
        "Z27_Z28_nontrivial_cyclic_homomorphism": "PROVEN_NONE",
    }

def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=None)
    args = ap.parse_args()
    metrics, offset_rows, support_rows, same_support_rows = build_metrics()
    metrics["test_result"] = assert_metrics(metrics, offset_rows, support_rows, same_support_rows)
    if args.out_dir:
        out = Path(args.out_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "xval011_a29_ext_metrics.json").write_text(
            json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        write_csv(out / "xval011_a29_ext_offset_affine_sweep.csv", offset_rows,
                  list(offset_rows[0].keys()))
        write_csv(out / "xval011_a29_ext_mdu_joint_support.csv", support_rows,
                  ["feature_set", "M_bin", "D_bin", "U_bin", "fiber_states"])
        write_csv(out / "xval011_a29_ext_same_coordinate_support.csv", same_support_rows,
                  ["feature_set", "Q12_label", "Q27_label", "Q28_label",
                   "Q2_label", "Q8_label", "Q30_label", "Q60_label", "fiber_states"])
        hom_rows = []
        for key, value in metrics["cyclic_group_affine_homomorphism_search"].items():
            hom_rows.append({
                "map": key,
                "valid_linear_coefficients": ";".join(map(str, value["valid_linear_coefficients"])),
                "all_affine_homomorphisms": value["all_affine_homomorphisms"],
                "nonconstant_affine_homomorphisms": value["nonconstant_affine_homomorphisms"],
                "image_size_histogram": json.dumps(value["image_size_histogram"], sort_keys=True),
            })
        write_csv(out / "xval011_a29_ext_cyclic_homomorphism_search.csv", hom_rows,
                  ["map", "valid_linear_coefficients", "all_affine_homomorphisms",
                   "nonconstant_affine_homomorphisms", "image_size_histogram"])
    print(json.dumps(metrics["test_result"], ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
