#!/usr/bin/env python3
"""XVAL-011-A13: term-blind four-pillar operator and information-structure audit."""
from itertools import product
from collections import defaultdict, Counter
import json

BRANCHES = ("子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥")
# NaYin code order: water=1, fire=2, wood=3, metal=4, earth=5.
NAYIN_PAIR_CODES = (
    4, 2, 3, 5, 4, 2, 1, 5, 4, 3,
    1, 5, 2, 3, 1, 4, 2, 3, 5, 4,
    2, 1, 5, 4, 3, 1, 5, 2, 3, 1,
)

def nayin_by_cycle_index(t):
    return NAYIN_PAIR_CODES[(t % 60) // 2]

def five_tiger_rat(anchor_stem, branch):
    return (2 * anchor_stem + branch) % 10

def mingong_coords(month_ordinal, hour_branch, year_branch):
    M, H, Y = month_ordinal, hour_branch, year_branch
    G = (M + H + 2) % 12
    S = (M + H + 1) % 12
    A = (M + 1 - H) % 12
    J = (Y - M + 1 + H) % 12
    return G, S, A, J

def run_regression():
    pillar_index = {(t % 10, t % 12): t for t in range(60)}
    assert len(pillar_index) == 60
    nayin_by_pillar = {pair: nayin_by_cycle_index(t) for pair, t in pillar_index.items()}

    decode_branch_nayin = {}
    branch_fiber_tests = 0
    for branch in range(12):
        codes = set()
        for stem in range(10):
            if stem % 2 != branch % 2:
                continue
            code = nayin_by_pillar[(stem, branch)]
            codes.add(code)
            decode_branch_nayin[(branch, code)] = stem
            branch_fiber_tests += 1
        assert codes == {1, 2, 3, 4, 5}
    assert len(decode_branch_nayin) == 60

    branch_permutations = {}
    non_affine_branch_classes = 0
    branch_pair_period_tests = 0
    for branch_class in range(6):
        perm = {}
        for stem in range(10):
            if stem % 2 == branch_class % 2:
                perm[stem % 5] = nayin_by_pillar[(stem, branch_class)] - 1
        assert set(perm) == set(range(5))
        assert set(perm.values()) == set(range(5))
        branch_permutations[str(branch_class)] = [perm[i] + 1 for i in range(5)]
        affine_matches = [
            (alpha, beta)
            for alpha in range(1, 5)
            for beta in range(5)
            if all((alpha * r + beta) % 5 == perm[r] for r in range(5))
        ]
        if not affine_matches:
            non_affine_branch_classes += 1
        assert not affine_matches
        for stem in range(10):
            if stem % 2 == branch_class % 2:
                assert nayin_by_pillar[(stem, branch_class)] == nayin_by_pillar[(stem, branch_class + 6)]
                branch_pair_period_tests += 1
    assert non_affine_branch_classes == 6

    five_tiger_tests = five_rat_tests = 0
    for anchor_stem, branch in product(range(10), range(12)):
        result = five_tiger_rat(anchor_stem, branch)
        assert result % 2 == branch % 2
        assert five_tiger_rat((anchor_stem + 5) % 10, branch) == result
        five_tiger_tests += 1
        five_rat_tests += 1

    year_to_month_tests = month_to_year_inverse_tests = 0
    day_to_hour_tests = hour_to_day_inverse_tests = 0
    for year_cycle in range(60):
        year_stem, year_branch = year_cycle % 10, year_cycle % 12
        for month_branch in range(12):
            month_stem = five_tiger_rat(year_stem, month_branch)
            month_nayin = nayin_by_pillar[(month_stem, month_branch)]
            assert decode_branch_nayin[(month_branch, month_nayin)] == month_stem
            recovered = [
                a for a in range(10)
                if a % 2 == year_branch % 2 and five_tiger_rat(a, month_branch) == month_stem
            ]
            assert recovered == [year_stem]
            year_to_month_tests += 1
            month_to_year_inverse_tests += 1

    for day_cycle in range(60):
        day_stem, day_branch = day_cycle % 10, day_cycle % 12
        for hour_branch in range(12):
            hour_stem = five_tiger_rat(day_stem, hour_branch)
            hour_nayin = nayin_by_pillar[(hour_stem, hour_branch)]
            assert decode_branch_nayin[(hour_branch, hour_nayin)] == hour_stem
            recovered = [
                a for a in range(10)
                if a % 2 == day_branch % 2 and five_tiger_rat(a, hour_branch) == hour_stem
            ]
            assert recovered == [day_stem]
            day_to_hour_tests += 1
            hour_to_day_inverse_tests += 1

    full_state_count = 0
    candidate_decode_tests = Counter()
    candidate_nayin_by_year_branch = {
        key: {y: set() for y in range(12)} for key in ("N_Y", "N_M", "N_D", "N_H")
    }
    for year_cycle, month_branch, day_cycle, hour_branch in product(
        range(60), range(12), range(60), range(12)
    ):
        year_stem, year_branch = year_cycle % 10, year_cycle % 12
        day_stem, day_branch = day_cycle % 10, day_cycle % 12
        month_stem = five_tiger_rat(year_stem, month_branch)
        hour_stem = five_tiger_rat(day_stem, hour_branch)
        month_cycle = pillar_index[(month_stem, month_branch)]
        hour_cycle = pillar_index[(hour_stem, hour_branch)]
        candidates = {
            "N_Y": (year_branch, nayin_by_cycle_index(year_cycle), year_stem),
            "N_M": (month_branch, nayin_by_cycle_index(month_cycle), month_stem),
            "N_D": (day_branch, nayin_by_cycle_index(day_cycle), day_stem),
            "N_H": (hour_branch, nayin_by_cycle_index(hour_cycle), hour_stem),
        }
        for key, (branch, code, expected_stem) in candidates.items():
            assert decode_branch_nayin[(branch, code)] == expected_stem
            candidate_decode_tests[key] += 1
            candidate_nayin_by_year_branch[key][year_branch].add(code)
        full_state_count += 1
    assert full_state_count == 518400
    assert all(
        candidate_nayin_by_year_branch[key][y] == {1, 2, 3, 4, 5}
        for key in candidate_nayin_by_year_branch for y in range(12)
    )
    assert all(candidate_decode_tests[k] == 518400 for k in candidate_decode_tests)

    coordinate_image = defaultdict(list)
    coordinate_identity_tests = 0
    for M, H, Y in product(range(1, 13), range(12), range(12)):
        G, S, A, J = mingong_coords(M, H, Y)
        assert G == (S + 1) % 12
        assert (G + A - 3) % 12 == (2 * M) % 12
        assert (G - A - 1) % 12 == (2 * H) % 12
        assert J == (Y - A + 2) % 12
        if Y == 0:
            coordinate_image[(G, A)].append((M, H))
        coordinate_identity_tests += 1
    assert len(coordinate_image) == 72
    assert all(len(preimages) == 2 for preimages in coordinate_image.values())
    for (G, A), preimages in coordinate_image.items():
        assert G % 2 != A % 2
        m_mod6 = ((G + A - 3) % 12) // 2
        h_mod6 = ((G - A - 1) % 12) // 2
        assert all(M % 6 == m_mod6 and H % 6 == h_mod6 for M, H in preimages)
        shifted = {(((M - 1 + 6) % 12) + 1, (H + 6) % 12) for M, H in preimages}
        assert shifted == set(preimages)

    reflection_tests = 0
    reflection_two_fixed_states = reflection_zero_fixed_states = 0
    for M, H in product(range(1, 13), range(12)):
        _, S, _, _ = mingong_coords(M, H, 0)
        fixed = [x for x in range(12) if (2 * x - S) % 12 == 0]
        if S % 2 == 0:
            assert len(fixed) == 2
            reflection_two_fixed_states += 1
        else:
            assert len(fixed) == 0
            reflection_zero_fixed_states += 1
        for x in range(12):
            reflected = (S - x) % 12
            assert (S - reflected) % 12 == x
            reflection_tests += 1
    assert reflection_two_fixed_states == reflection_zero_fixed_states == 72

    base_identity_tests = polarity_conjugacy_tests = day_12_alias_tests = 0
    for year_cycle, M, D, H in product(range(60), range(1, 13), range(1, 31), range(12)):
        year_stem, Y = year_cycle % 10, year_cycle % 12
        sigma = 1 if year_stem % 2 == 0 else -1
        G, S, _, _ = mingong_coords(M, H, Y)
        B = (Y + sigma * (M - D + H)) % 12
        assert B == (Y + sigma * (S - D - 1)) % 12
        assert B == (Y + sigma * (G - D - 2)) % 12
        B_flipped = (Y - sigma * (M - D + H)) % 12
        assert B_flipped == (2 * Y - B) % 12
        base_identity_tests += 1
        polarity_conjugacy_tests += 1
        if D <= 18:
            assert (Y + sigma * (M - (D + 12) + H)) % 12 == B
            day_12_alias_tests += 1

    offsets = {
        sigma: sorted({(sigma * (N - 1)) % 6 for N in range(1, 6)})
        for sigma in (1, -1)
    }
    assert offsets[1] == [0, 1, 2, 3, 4]
    assert offsets[-1] == [0, 2, 3, 4, 5]

    endpoint_decode_tests = 0
    codebook_by_q = {}
    for q in range(12):
        codewords = set()
        for year_cycle, N in product(range(60), range(1, 6)):
            year_stem, Y = year_cycle % 10, year_cycle % 12
            sigma = 1 if year_stem % 2 == 0 else -1
            B = (Y + sigma * q) % 12
            yellow = (B + sigma * (N - 1)) % 12
            black = (B - sigma * (N - 1)) % 12
            delta = (yellow - black) % 12
            assert delta % 2 == 0
            n_minus_1 = (sigma * ((delta // 2) % 6)) % 6
            assert n_minus_1 <= 4 and n_minus_1 + 1 == N
            B_recovered = (yellow - sigma * n_minus_1) % 12
            Y_recovered = (B_recovered - sigma * q) % 12
            assert Y_recovered == Y
            codewords.add((yellow, black))
            endpoint_decode_tests += 1
        assert len(codewords) == 60
        codebook_by_q[q] = codewords

    same_parity_pair_space = {
        (p, k) for p in range(12) for k in range(12) if p % 2 == k % 2
    }
    assert len(same_parity_pair_space) == 72
    missing = {q: sorted(same_parity_pair_space - codebook_by_q[q]) for q in range(12)}
    assert all(len(missing[q]) == 12 for q in range(12))
    codebook_period_tests = 0
    for q in range(12):
        assert codebook_by_q[q] == codebook_by_q[(q + 2) % 12]
        codebook_period_tests += 1

    return {
        "node": "XVAL-011-A13",
        "formal_four_pillar_state_space": {
            "year_pillar": 60, "month_branch": 12, "day_pillar": 60, "hour_branch": 12,
            "total_states": full_state_count,
            "month_hour_stems": "generated by Five Tiger/Five Rat",
            "calendar_date_compatibility": "not imposed; formal pillar-state grid"
        },
        "month_hour_coordinate_transform": {
            "G_bazi_mingong": "M+H+2 mod12",
            "S_ziwei_shengong": "M+H+1 mod12",
            "A_ziwei_mingong": "M+1-H mod12",
            "J_ziwei_doujun": "Y-M+1+H mod12",
            "identities": [
                "G=S+1", "G+A=2M+3", "G-A=2H+1",
                "J=Y-A+2", "Taiyi T(x)=S-x=G-1-x"
            ],
            "input_states": 144,
            "coordinate_identity_tests": coordinate_identity_tests,
            "image_pairs": 72,
            "preimage_multiplicity": 2,
            "kernel": [[0, 0], [6, 6]],
            "image_condition": "G and A have opposite parity",
            "recoverable": "M mod6 and H mod6"
        },
        "reflection": {
            "involution_tests": reflection_tests,
            "states_with_two_fixed_points": reflection_two_fixed_states,
            "states_with_zero_fixed_points": reflection_zero_fixed_states,
            "rule": "two fixed points iff S is even; none iff S is odd"
        },
        "yellow_black_base": {
            "identity_tests": base_identity_tests,
            "polarity_conjugacy_tests": polarity_conjugacy_tests,
            "formula": "B=Y+sigma(M-D+H)=Y+sigma(S-D-1)=Y+sigma(G-D-2) mod12",
            "polarity_flip": "B(-sigma)=2Y-B(sigma) mod12",
            "day_12_alias_tests": day_12_alias_tests,
            "information_loss": ["M and H visible only through M+H", "D and D+12 indistinguishable mod12"]
        },
        "five_tiger_rat": {
            "operator": "F(A,b)=2A+b mod10",
            "tests_each": five_tiger_tests,
            "anchor_kernel": [0, 5],
            "year_to_month_tests": year_to_month_tests,
            "month_to_year_inverse_tests": month_to_year_inverse_tests,
            "day_to_hour_tests": day_to_hour_tests,
            "hour_to_day_inverse_tests": hour_to_day_inverse_tests
        },
        "nayin_five_state_fibers": {
            "valid_pillars": 60,
            "branch_fiber_tests": branch_fiber_tests,
            "branch_plus_nayin_to_stem_bijection": 60,
            "four_candidate_tests": dict(candidate_decode_tests),
            "each_candidate_has_all_five_codes_for_each_year_branch": True,
            "branch_permutations_stem_mod5_to_nayin": branch_permutations,
            "non_affine_branch_classes_over_Z5": non_affine_branch_classes,
            "opposite_branch_same_stem_nayin_tests": branch_pair_period_tests,
            "interpretation": "N_Y/N_M/N_D/N_H are all valid five-state stem codes; algebra alone cannot select historical source pillar"
        },
        "yellow_black_ordered_pair_code": {
            "decode_tests": endpoint_decode_tests,
            "q_values": 12,
            "codewords_per_q": 60,
            "same_parity_pair_space": 72,
            "unused_codewords_per_q": 12,
            "codebook_period": "depends only on q parity; q and q+2 have identical codebooks",
            "nayin_offset_Z6": {
                "yang": offsets[1], "yin": offsets[-1],
                "missing_yang_slot": 5, "missing_yin_slot": 1
            },
            "missing_pair_patterns_by_q_parity": {
                "even_q": missing[0], "odd_q": missing[1]
            },
            "codebook_period_tests": codebook_period_tests
        },
        "status": "PASS",
        "caveats": [
            "M is month ordinal; month branch m=M+1 mod12. D is day-of-month ordinal, not day branch. H is hour-branch index.",
            "The 518400 formal four-pillar states enforce Five Tiger/Five Rat consistency, not actual calendar-date compatibility.",
            "The frozen Huang/Hei formula is still pending direct collation of the 1594 target leaf.",
            "NaYin source pillar remains unresolved; no semantic/source-term search was performed.",
            "Mathematical structure does not establish deliberate concealment, historical transmission, or a celestial referent.",
            "XVAL-015 remains independent."
        ]
    }

if __name__ == "__main__":
    print(json.dumps(run_regression(), ensure_ascii=False, indent=2))
