#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A17: dual-C12 clocks, 24-phase solar quantizer and Liuren disk operator.

Pure mathematical reconstruction of the frozen P38 operators.
Historical transmission and textual genealogy are deliberately out of scope.
Standard library only.
"""
from itertools import product
from collections import Counter, defaultdict
from math import gcd
import json

N = 12
E_MAO = 3

def d_minus(r, h, e):
    return (r + e - h) % N

def d_plus(r, h, e):
    return (r + e + h) % N

def annual_anchor(m):
    if not 1 <= m <= 12:
        raise ValueError("m must be 1..12")
    return (1 - m) % N

def qi_anchor(m, q):
    if not 1 <= m <= 12 or q not in (0, 1):
        raise ValueError("invalid month/phase")
    return (1 - m - q) % N

def jie_register(k):
    return (-(k // 2)) % N

def qi_register(k):
    return (-((k + 1) // 2)) % N

def cycle_hist(p):
    unseen = set(range(len(p)))
    hist = Counter()
    while unseen:
        x = min(unseen)
        y = x
        length = 0
        while y in unseen:
            unseen.remove(y)
            length += 1
            y = p[y]
        assert y == x
        hist[length] += 1
    return dict(sorted(hist.items()))

def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))

def generated_group(generators, degree=12):
    identity = tuple(range(degree))
    group = {identity}
    stack = [identity]
    while stack:
        p = stack.pop()
        for g in generators:
            z = compose(g, p)
            if z not in group:
                group.add(z)
                stack.append(z)
    return group

def run_regression():
    checks = Counter()
    states = tuple(product(range(N), repeat=2))

    # C12 x C12 relative-phase quotient.
    fibers = defaultdict(list)
    for r, h in states:
        fibers[d_minus(r, h, E_MAO)].append((r, h))
    assert len(fibers) == 12 and {len(v) for v in fibers.values()} == {12}
    assert len({(t, t) for t in range(N)}) == 12

    for r, h, t in product(range(N), repeat=3):
        assert d_minus((r+t) % N, (h+t) % N, E_MAO) == d_minus(r, h, E_MAO)
        assert d_minus((r+t) % N, h, E_MAO) == (d_minus(r, h, E_MAO)+t) % N
        assert d_minus(r, (h+t) % N, E_MAO) == (d_minus(r, h, E_MAO)-t) % N
        checks["product_clock_translation_tests"] += 1

    for r, h, a, b in product(range(N), repeat=4):
        assert d_minus((r+a) % N, (h+b) % N, E_MAO) == (d_minus(r, h, E_MAO)+a-b) % N
        checks["independent_shift_residual_tests"] += 1

    for r0, h0 in states:
        r, h = r0, h0
        values = []
        for _ in range(12):
            values.append(d_minus(r, h, E_MAO))
            r, h = (r-1) % N, (h+1) % N
        assert (r, h) == (r0, h0)
        assert len(set(values)) == 6 and values[6:] == values[:6]
        checks["native_joint_clock_state_tests"] += 1

        r, h = r0, h0
        value = d_minus(r, h, E_MAO)
        for _ in range(12):
            r, h = (r+1) % N, (h+1) % N
            assert d_minus(r, h, E_MAO) == value
        assert (r, h) == (r0, h0)
        checks["common_mode_orbit_tests"] += 1

    # Two phase-shifted C12 quantizers on C24.
    jie = tuple(jie_register(k) for k in range(24))
    qi = tuple(qi_register(k) for k in range(24))
    assert len(set(jie)) == len(set(qi)) == 12
    assert set(Counter(jie).values()) == {2}
    assert set(Counter(qi).values()) == {2}
    assert all(qi[k] == jie[(k+1) % 24] for k in range(24))
    phase_pairs = tuple((jie[k], qi[k]) for k in range(24))
    assert len(set(phase_pairs)) == 24
    assert all(qi[k] == (jie[k] if k % 2 == 0 else (jie[k]-1) % N)
               for k in range(24))
    jie_deltas = tuple((jie[(k+1) % 24]-jie[k]) % N for k in range(24))
    qi_deltas = tuple((qi[(k+1) % 24]-qi[k]) % N for k in range(24))
    assert jie_deltas == tuple(0 if k % 2 == 0 else 11 for k in range(24))
    assert qi_deltas == tuple(11 if k % 2 == 0 else 0 for k in range(24))
    assert sum(x != 0 for x in jie_deltas) == sum(x != 0 for x in qi_deltas) == 12
    checks["solar_24_phase_states"] = 24
    checks["solar_phase_pair_injectivity_tests"] = 24
    checks["solar_boundary_transition_tests"] = 48

    # 24 solar phase bins x 12 hour labels.
    output_fibers = defaultdict(list)
    anchor_output_fibers = defaultdict(list)
    full_code = defaultdict(list)
    residuals = Counter()
    for k, h in product(range(24), range(N)):
        j, q = jie[k], qi[k]
        out = d_minus(q, h, E_MAO)
        output_fibers[out].append((k, h))
        anchor_output_fibers[(j, out)].append((k, h))
        full_code[(j, q, out)].append((k, h))
        residuals[(out-d_minus(j, h, E_MAO)) % N] += 1
        checks["solar_hour_states"] += 1
    assert len(output_fibers) == 12 and {len(v) for v in output_fibers.values()} == {24}
    assert len(anchor_output_fibers) == 144 and {len(v) for v in anchor_output_fibers.values()} == {2}
    assert len(full_code) == 288 and {len(v) for v in full_code.values()} == {1}
    assert residuals == Counter({0: 144, 11: 144})

    # Disk as translation on earth positions and reflection on hour labels.
    disk_permutations = {
        tuple(d_minus(r, h, e) for e in range(N))
        for r, h in product(range(N), repeat=2)
    }
    assert len(disk_permutations) == 12
    reflections = {tuple((c-h) % N for h in range(N)) for c in range(N)}
    assert len(reflections) == 12
    d12 = generated_group(list(reflections), N)
    assert len(d12) == 24

    reflection_signatures = {}
    for c in range(N):
        p = tuple((c-h) % N for h in range(N))
        fixed = sum(p[h] == h for h in range(N))
        hist = cycle_hist(p)
        assert compose(p, p) == tuple(range(N))
        assert fixed == (2 if c % 2 == 0 else 0)
        assert hist == ({1: 2, 2: 5} if c % 2 == 0 else {2: 6})
        reflection_signatures[str(c)] = {
            "fixed_points": fixed,
            "cycle_histogram": {str(k): v for k, v in hist.items()}
        }
        checks["reflection_state_tests"] += N

    for r, h, e in product(range(N), repeat=3):
        assert d_minus(r, h, e) == ((r+e)-h) % N
        assert d_plus(r, h, e) == d_minus(r, (-h) % N, e)
        checks["disk_formula_tests"] += 1

    translation_signatures = {}
    for delta in range(N):
        p = tuple((x+delta) % N for x in range(N))
        hist = cycle_hist(p)
        g = gcd(N, delta)
        assert hist == {N // g: g}
        translation_signatures[str(delta)] = {
            "cycle_histogram": {str(k): v for k, v in hist.items()}
        }

    # Generic residual theorem.
    residual_n = 0
    for r1, r2, h, e in product(range(N), repeat=4):
        assert (d_minus(r1, h, e)-d_minus(r2, h, e)) % N == (r1-r2) % N
        residual_n += 1
    assert residual_n == 20736

    sanming_hits = ziwei_shen_hits = ziwei_ming_hits = 0
    for m, h in product(range(1, 13), range(N)):
        a = annual_anchor(m)
        sanming_hits += ((4-m-h) % N) == d_minus(a, h, E_MAO)
        l = annual_anchor(m)
        zs = (m+1+h) % N
        zm = (m+1-h) % N
        ziwei_shen_hits += ((5-zs) % N) == d_minus(l, h, E_MAO)
        ziwei_ming_hits += ((5-zm) % N) == d_plus(l, h, E_MAO)
    assert sanming_hits == ziwei_shen_hits == ziwei_ming_hits == 144

    # Readout origin is a constant offset only.
    for e in range(N):
        for r, h in product(range(N), repeat=2):
            assert (d_minus(r, h, e)-d_minus(r, h, E_MAO)) % N == (e-E_MAO) % N
            checks["earth_readout_offset_tests"] += 1

    return {
        "node": "XVAL-011-A17",
        "status": "PASS",
        "protocol": "MFP-v1.0",
        "scope": "mathematical only; historical transmission deliberately suspended",
        "product_clock": {
            "state_space": "C12 x C12", "state_count": 144,
            "readout": "pi_e(R,H)=R+e-H mod12", "image_size": 12, "fiber_size": 12,
            "kernel": "diagonal Delta={(t,t): t in C12}", "kernel_size": 12,
            "quotient": "(C12 x C12)/Delta ~= C12",
            "independent_shift_law": "pi(R+a,H+b)-pi(R,H)=a-b",
            "common_mode": "(R,H)->(R+t,H+t) leaves readout invariant",
            "native_step": "(R,H)->(R-1,H+1) returns after 12; readout moves -2 and has period 6",
            "native_step_output_orbit": "six outputs, each visited twice per 12-state product orbit"
        },
        "solar_24_phase": {
            "formal_phase": "k=2(m-1)+q in C24; q=0 before, q=1 after the midpoint",
            "jie_anchor": "J(k)=-floor(k/2) mod12",
            "zhongqi_anchor": "Q(k)=-floor((k+1)/2) mod12",
            "relation": "Q(k)=J(k+1 mod24)",
            "jie_image": 12, "jie_fiber": 2, "qi_image": 12, "qi_fiber": 2,
            "pair_map": "(J(k),Q(k)) is injective on C24", "pair_image_size": 24,
            "jie_boundary_updates": 12, "zhongqi_boundary_updates": 12,
            "boundary_pattern": "J updates at odd k->k+1 boundaries; Q updates at even k->k+1 boundaries",
            "phase_note": "ideal equal-angle 15-degree bins only; no ephemeris timestamps implied"
        },
        "liuren_disk": {
            "operator": "D_-(R,H,e)=R+e-H mod12",
            "earth_position_action": "e -> e+(R-H), a C12 translation",
            "hour_readout_action": "H -> (R+e)-H, reflection H_C",
            "translation_permutations": 12, "hour_reflections": 12,
            "reflection_group": "D12", "reflection_group_order": 24,
            "reflection_signatures": reflection_signatures,
            "D_plus_relation": "D_+(R,H,e)=D_-(R,-H,e)",
            "translation_signatures": translation_signatures,
            "A16_match": "same H_C(x)=C-x reflection family as XVAL-011-A16"
        },
        "solar_hour_readout": {
            "state_count": 288, "operator": "B(k,H)=Q(k)+3-H mod12",
            "output_image": 12, "fiber_size": 24,
            "pair_J_output_image": 144, "pair_J_output_fiber": 2,
            "triple_J_Q_output_image": 288, "triple_J_Q_output_fiber": 1,
            "omitting_zhongqi_phase_residuals": {"0": 144, "11": 144},
            "meaning": "J and Q jointly recover the 24-bin solar phase; Mao readout then recovers H"
        },
        "P38_coordinate_checks": {
            "sanming_mao_identity": "144/144",
            "ziwei_reflected_shen": "144/144",
            "ziwei_reflected_ming": "144/144",
            "generic_anchor_residual_tests": residual_n
        },
        "negative_controls": {
            "omit_q": "144 exact; 144 differ by -1",
            "jie_vs_zhongqi": "the two quantizers differ by a phase shift of one 15-degree bin, not a constant C12 output offset",
            "replace_minus_H_with_plus_H": "input-reflection conjugate; not identical on fixed labels",
            "change_earth_readout": "adds only constant e-3; no change to dynamics",
            "historical_lineage": "NOT_TESTED_BY_DESIGN"
        },
        "checks": dict(checks),
        "caveats": [
            "C12 x C12 is a typed product of two discrete registers, not evidence that their physical rates are equal.",
            "The 24-bin model is an ideal equal-angle phase coordinate, not an ephemeris or real-date calculation.",
            "The nominal month m and half-phase q are formal coordinates; actual calendar month/term timestamps require a separate astronomical/calendar contract.",
            "The 288-state equality is not an injective readout: the Mao output alone has 24 preimages.",
            "No historical transmission, textual genealogy, or deliberate concealment was examined."
        ]
    }

if __name__ == "__main__":
    print(json.dumps(run_regression(), ensure_ascii=False, indent=2))
