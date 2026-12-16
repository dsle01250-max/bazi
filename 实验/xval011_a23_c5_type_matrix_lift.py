#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A23: typed C5 coordinates, A15 matrix lift to C60, and 49-number bridge.
Python standard library only. No ephemeris or historical-transmission claims.
"""
from collections import Counter
from itertools import product, combinations
from pathlib import Path
import csv
import json
import os

A = ((1, 1), (1, -1))
NAYIN_PAIR_CODES = (4,2,3,5,4,2,1,5,4,3,1,5,2,3,1,
                   4,2,3,5,4,2,1,5,4,3,1,5,2,3,1)
NATURAL_INDEX_TO_SOURCE = (4,5,1,3,2)  # [金,土,水,木,火] -> source labels
SOURCE_TO_NATURAL = {code:i for i,code in enumerate(NATURAL_INDEX_TO_SOURCE)}
ELEMENTS = ("金","土","水","木","火")

def crt60(branch, phase):
    return (branch + 12 * ((3 * (phase - branch)) % 5)) % 60

def mat_vec(mat, vector, modulus):
    return tuple(sum(mat[i][j] * vector[j] for j in range(2)) % modulus for i in range(2))

def mat_mul(a, b, modulus):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) % modulus
                       for j in range(2)) for i in range(2))

def mat_pow(mat, exponent, modulus):
    out = ((1,0),(0,1))
    for _ in range(exponent):
        out = mat_mul(out, mat, modulus)
    return out

def image_size(mat, modulus):
    return len({mat_vec(mat, x, modulus) for x in product(range(modulus), repeat=2)})

def kernel(mat, modulus):
    return [x for x in product(range(modulus), repeat=2) if mat_vec(mat, x, modulus) == (0,0)]

def orbit_histogram(mat, modulus, subset=None):
    unseen = set(subset) if subset is not None else set(product(range(modulus), repeat=2))
    counts = Counter()
    while unseen:
        start = min(unseen)
        cycle = []
        current = start
        while current not in cycle:
            cycle.append(current)
            unseen.discard(current)
            current = mat_vec(mat, current, modulus)
        assert current == start
        counts[len(cycle)] += 1
    return dict(sorted(counts.items()))

def stem(index):
    return index % 10

def branch(index):
    return index % 12

def phase5(index):
    return index % 5

def nayin_source(index):
    return NAYIN_PAIR_CODES[(index % 60) // 2]

def nayin_natural(index):
    return SOURCE_TO_NATURAL[nayin_source(index)]

def beta(branch_index):
    c = branch_index % 6
    return (c - 2 * (c % 2)) % 5

def pair_slot(index):
    return ((index % 60) // 2) % 15

def element49(pair_index):
    return (2 * pair_index + 2 * (pair_index % 3)) % 5

def pillar_index(stem_index, branch_index):
    return crt60(branch_index, stem_index % 5)

def month_pillar(year_index, month_branch):
    return pillar_index((2 * stem(year_index) + month_branch) % 10, month_branch)

def hour_pillar(day_index, hour_branch):
    return pillar_index((2 * stem(day_index) + hour_branch) % 10, hour_branch)

def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))

def permutation_group(generators, degree=5):
    identity = tuple(range(degree))
    group = {identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            candidate = compose(generator, current)
            if candidate not in group:
                group.add(candidate)
                frontier.append(candidate)
    return group

def permutation_cycles(permutation):
    unseen = set(range(len(permutation)))
    cycles = []
    while unseen:
        start = min(unseen)
        current = start
        cycle = []
        while current not in cycle:
            cycle.append(current)
            unseen.discard(current)
            current = permutation[current]
        cycles.append(tuple(cycle))
    return cycles

def matrix_order(mat, modulus, limit=64):
    identity = ((1,0),(0,1))
    if image_size(mat, modulus) != modulus * modulus:
        return None
    for exponent in range(1, limit + 1):
        if mat_pow(mat, exponent, modulus) == identity:
            return exponent
    return None

def run():
    # A. C60 CRT and the 49-number / natural-NaYin bridge.
    crt_checks = 0
    crt_add_checks = 0
    for index in range(60):
        b, p = index % 12, index % 5
        assert crt60(b, p) == index
        assert crt60(b, p) % 12 == b and crt60(b, p) % 5 == p
        crt_checks += 1
    for a, b in product(range(60), repeat=2):
        assert ((a + b) % 60) % 12 == (a % 12 + b % 12) % 12
        assert ((a + b) % 60) % 5 == (a % 5 + b % 5) % 5
        crt_add_checks += 1

    beta_table = [beta(b) for b in range(12)]
    assert beta_table == [0,4,2,1,4,3,0,4,2,1,4,3]
    assert all(beta_table[b] == beta_table[b % 6] for b in range(12))

    bridge_rows = []
    for index in range(60):
        b, p = branch(index), phase5(index)
        r = pair_slot(index)
        c, k = r % 3, (r - (r % 3)) // 3
        c_expected = (b % 6) // 2
        epsilon = b % 2
        k_expected = (p - 2 * c_expected - epsilon) % 5
        n49 = element49(r)
        nn = nayin_natural(index)
        assert c == c_expected and k == k_expected
        assert n49 == nn == (p + beta(b)) % 5
        bridge_rows.append([index,b,p,r,c,k,epsilon,beta(b),n49,nn,nayin_source(index)])
    assert len(set((row[1],row[8]) for row in bridge_rows)) == 60
    assert set(Counter(pair_slot(i) for i in range(60)).values()) == {4}
    assert set(Counter(element49(r) for r in range(15)).values()) == {3}
    assert all(pair_slot(i + 30) == pair_slot(i) and
               nayin_natural(i + 30) == nayin_natural(i) and
               nayin_source(i + 30) == nayin_source(i) for i in range(30))

    # B. Source labels are a typed bijection, not an affine Z5 relabeling.
    phi = tuple(SOURCE_TO_NATURAL[s] for s in range(1,6))
    inv_phi = tuple(phi.index(i) for i in range(5))
    assert phi == (2,4,3,0,1)
    cycle_type = sorted(len(c) for c in permutation_cycles(phi))
    assert cycle_type == [2,3]
    phi_order = 1
    current = phi
    identity_perm = tuple(range(5))
    while current != identity_perm:
        current = compose(phi, current)
        phi_order += 1
    assert phi_order == 6

    affine_maps = [(a,b,tuple((a*x+b)%5 for x in range(5)))
                   for a in range(1,5) for b in range(5)]
    affine_matches = [(a,b) for a,b,p in affine_maps if p == phi]
    distances = [(sum(x != y for x,y in zip(phi,p)),a,b)
                 for a,b,p in affine_maps]
    min_affine_distance = min(row[0] for row in distances)
    nearest_affine = [(a,b) for d,a,b in distances if d == min_affine_distance]
    assert affine_matches == [] and min_affine_distance == 2 and len(nearest_affine) == 2

    beta_values = sorted(set(beta(b) for b in range(6)))
    translations = [tuple((p + z) % 5 for p in range(5)) for z in beta_values]
    natural_translation_group = permutation_group(translations)
    # Correctly typed source endomorphisms are conjugates: phi^-1 T phi.
    typed_source_maps = [compose(inv_phi, compose(t, phi)) for t in translations]
    typed_source_group = permutation_group(typed_source_maps)
    # These are arrows stem-phase -> source-label. Treating them as self-maps
    # erases the input/output types and creates the S5 negative-control result.
    untyped_arrows = [compose(inv_phi, t) for t in translations]
    untyped_group = permutation_group(untyped_arrows)
    pairwise_untyped_orders = [len(permutation_group([p,q]))
                               for p,q in combinations(untyped_arrows,2)]
    tiger_maps = [tuple((2*p+b)%5 for p in range(5)) for b in range(5)]
    tiger_group = permutation_group(tiger_maps)
    assert len(natural_translation_group) == 5
    assert len(typed_source_group) == 5
    assert len(untyped_group) == 120
    assert pairwise_untyped_orders == [120] * 10
    assert len(tiger_group) == 20

    # A is also invertible on C5 natural and source coordinates.
    def source_conjugate_A(pair):
        natural_pair = (phi[pair[0]], phi[pair[1]])
        out = mat_vec(A, natural_pair, 5)
        return (inv_phi[out[0]], inv_phi[out[1]])
    source_A_image = {source_conjugate_A(x) for x in product(range(5), repeat=2)}
    assert len(source_A_image) == 25
    source_A_order = 1
    state = tuple(product(range(5), repeat=2))
    while True:
        state = tuple(source_conjugate_A(x) for x in state)
        if state == tuple(product(range(5), repeat=2)):
            break
        source_A_order += 1
        assert source_A_order <= 16
    assert source_A_order == 8

    # C. Lift the A15 matrix from C12^2 to the full C60^2 CRT coordinates.
    matrix_rows = []
    for modulus, label in ((3,"C3"),(4,"C4"),(5,"C5"),(12,"C12"),(15,"C15"),(60,"C60")):
        images = [image_size(mat_pow(A,n,modulus),modulus) for n in range(1,9)]
        matrix_rows.append([label,modulus,modulus*modulus,*images,
                            len(kernel(A,modulus)),matrix_order(A,modulus),
                            "8" if modulus == 60 else "4" if modulus == 12 else ""])
    assert [row[2:11] for row in matrix_rows if row[1] == 60][0] == [3600,1800,900,450,225,225,225,225,225]

    assert image_size(A,12) == 72 and set(kernel(A,12)) == {(0,0),(6,6)}
    assert image_size(A,5) == 25 and kernel(A,5) == [(0,0)]
    assert matrix_order(A,5) == 8
    assert image_size(A,15) == 225 and matrix_order(A,15) == 8
    assert image_size(A,60) == 1800 and set(kernel(A,60)) == {(0,0),(30,30)}
    assert [image_size(mat_pow(A,n,60),60) for n in range(1,5)] == [1800,900,450,225]

    A8_60 = mat_pow(A,8,60)
    assert A8_60 == ((16,0),(0,16))
    assert mat_mul(A8_60,A8_60,60) == A8_60
    assert mat_pow(A,4,60) != mat_pow(A,8,60)
    stable_image = {mat_vec(mat_pow(A,4,60),x,60)
                    for x in product(range(60),repeat=2)}
    assert len(stable_image) == 225
    stable_cycles = orbit_histogram(A,60,stable_image)
    assert stable_cycles == {1:1,4:2,8:27}
    assert orbit_histogram(A,5) == {1:1,8:3}
    assert orbit_histogram(A,3) == {1:1,4:2}

    affine_fixed = [x for x in product(range(60),repeat=2)
                   if tuple((v+c)%60 for v,c in zip(mat_vec(A,x,60),(2,1))) == x]
    assert affine_fixed == [(55,58)]
    assert (55 % 12,58 % 12) == (7,10)
    assert (55 % 5,58 % 5) == (0,3)

    # D. The 49 natural element projection is not equivariant with A on C15 slots.
    def A15_pair(pair):
        return ((pair[0]+pair[1])%15,(pair[0]-pair[1])%15)
    def A5_pair(pair):
        return ((pair[0]+pair[1])%5,(pair[0]-pair[1])%5)
    defects = Counter()
    for pair in product(range(15),repeat=2):
        lhs = tuple(element49(z) for z in A15_pair(pair))
        rhs = A5_pair((element49(pair[0]),element49(pair[1])))
        defects[((lhs[0]-rhs[0])%5,(lhs[1]-rhs[1])%5)] += 1
    assert defects[(0,0)] == 100 and sum(defects.values()) == 225
    assert sum(v for k,v in defects.items() if k != (0,0)) == 125
    additive_pairs = sum(1 for r,s in product(range(15),repeat=2)
                         if element49((r+s)%15) == (element49(r)+element49(s))%5)
    assert additive_pairs == 150

    # E. Exact kernel and the minimum one-bit selector.
    def A60(y,d):
        return ((y+d)%60,(y-d)%60)
    def eta(index):
        return (index % 60) // 30
    pair_image = {A60(y,d) for y,d in product(range(60),repeat=2)}
    assert len(pair_image) == 1800
    pair_fibers = Counter(A60(y,d) for y,d in product(range(60),repeat=2))
    assert set(pair_fibers.values()) == {2}
    assert len({(A60(y,d),eta(y)) for y,d in product(range(60),repeat=2)}) == 3600
    assert len({(A60(y,d),eta(d)) for y,d in product(range(60),repeat=2)}) == 3600
    assert len({(A60(y,d),branch(y)) for y,d in product(range(60),repeat=2)}) == 3600
    eta_hom = all(eta((a+b)%60) == (eta(a)+eta(b))%2
                  for a,b in product(range(60),repeat=2))
    assert not eta_hom

    invariant_checks = 0
    for y,d in product(range(60),repeat=2):
        y2,d2 = (y+30)%60,(d+30)%60
        assert A60(y,d) == A60(y2,d2)
        left = (stem(y),stem(d),phase5(y),phase5(d),
                nayin_source(y),nayin_source(d),nayin_natural(y),nayin_natural(d),
                pair_slot(y),pair_slot(d),element49(pair_slot(y)),element49(pair_slot(d)))
        right = (stem(y2),stem(d2),phase5(y2),phase5(d2),
                 nayin_source(y2),nayin_source(d2),nayin_natural(y2),nayin_natural(d2),
                 pair_slot(y2),pair_slot(d2),element49(pair_slot(y2)),element49(pair_slot(d2)))
        assert left == right
        invariant_checks += 1

    four_pillar_checks = 0
    for y,d,M,h in product(range(60),range(60),range(1,13),range(12)):
        mb = (M+1)%12
        mi,hi = month_pillar(y,mb),hour_pillar(d,h)
        mi2,hi2 = month_pillar((y+30)%60,mb),hour_pillar((d+30)%60,h)
        assert mi == mi2 and hi == hi2
        assert (nayin_natural(y),nayin_natural(mi),nayin_natural(d),nayin_natural(hi)) == (
            nayin_natural((y+30)%60),nayin_natural(mi2),
            nayin_natural((d+30)%60),nayin_natural(hi2))
        four_pillar_checks += 1
    assert four_pillar_checks == 518400

    full_domain = 24*12*60*60
    full_image_without_selector = 24*12*1800
    full_image_with_selector = full_image_without_selector*2
    assert (full_domain,full_image_without_selector,full_image_with_selector) == (1036800,518400,1036800)

    metrics = {
      "node":"XVAL-011-A23",
      "status":"PASS",
      "protocol":"MFP-v1.0",
      "scope":"finite typed algebra and exact enumerations; no ephemeris, semantic search, or historical-transmission claim",
      "typed_coordinates":{
        "C5_stem":"sexagenary pillar index mod5",
        "C5_Nayin_natural":"natural element index [金,土,水,木,火]",
        "C5_Nayin_source":"raw source labels 1..5; not assumed to carry standard Z5 addition",
        "C5_49_natural":"same five-element order as natural NaYin, generated from the 15-pair transversal",
        "C15_49_pair_slot":"r=(floor(i/2) mod15); distinct from the C5 element code"
      },
      "C60_CRT":{"checks":crt_checks,"addition_checks":crt_add_checks,
        "map":"i -> (i mod12, i mod5)","inverse":"i=b+12*(3*(p-b) mod5) mod60",
        "group_isomorphism":True},
      "49_NaYin_bridge":{
        "element_formula":"e49(r)=(2*r+2*(r mod3)) mod5",
        "3x5_rows":[[0,1,2,3,4],[4,0,1,2,3],[3,4,0,1,2]],
        "beta_by_branch":[0,4,2,1,4,3,0,4,2,1,4,3],
        "beta_period":6,
        "branch_split":"c=floor((b mod6)/2), epsilon=b mod2",
        "pair_slot_phase":"k=(p-2*c-epsilon) mod5",
        "pair_slot":"r=c+3*k mod15",
        "identity":"e49(r)=k+4*c=p+beta(b)=N_natural(i)",
        "pillar_checks":60,"pair_slot_fiber_from_C60":4,
        "element_fiber_from_C15":3,"branch_plus_element_is_bijective":True,
        "t_plus_30_invariance_checks":30,
        "e49_C15_to_C5_homomorphic_addition_pairs":additive_pairs,
        "e49_C15_to_C5_total_addition_pairs":225,
        "e49_is_group_homomorphism":False
      },
      "source_recode":{
        "source_to_natural_zero_based":list(phi),
        "permutation_cycle_type":cycle_type,"permutation_order":phi_order,
        "affine_Z5_matches":affine_matches,
        "nearest_affine_hamming_distance":min_affine_distance,
        "nearest_affine_maps":nearest_affine,
        "interpretation":"non-affine under the standard arithmetic on both labels; still a bijection and can transport a different group law"
      },
      "permutation_groups":{
        "natural_branch_translation_group":"C5","natural_branch_translation_order":len(natural_translation_group),
        "type_correct_source_conjugate_group":"C5","type_correct_source_group_order":len(typed_source_group),
        "untyped_arrow_closure":"S5","untyped_arrow_closure_order":len(untyped_group),
        "distinct_untyped_arrow_pairs_generating_S5":sum(v==120 for v in pairwise_untyped),
        "Five_Tiger_Rat_affine_group":"AGL(1,5)","Five_Tiger_Rat_group_order":len(tiger_group)
      },
      "A15_matrix_lift":{
        "matrix":[[1,1],[1,-1]],"determinant":-2,
        "C12_branch":{"domain":144,"image":72,"fiber":2,"kernel":[[0,0],[6,6]]},
        "C5_stem":{"domain":25,"image":25,"fiber":1,"order":8,"orbit_histogram":{"1":1,"8":3}},
        "C60_pair":{"domain":3600,"image":1800,"fiber":2,"kernel":[[0,0],[30,30]],
          "iterate_images_A1_to_A8":[1800,900,450,225,225,225,225,225],
          "A4_idempotent":False,"A8_matrix":[[16,0],[0,16]],"A8_idempotent":True,
          "stable_image":225,"stable_cycle_histogram":{"1":1,"4":2,"8":27},
          "stable_period":8,"affine_lift_fixed_point":[55,58]},
        "CRT_primary":{"C3":"invertible, order4","C4":"nilpotent, index4",
          "C5":"invertible, order8","stable_projector":"A^8; identity on C3xC5 and zero on C4"}
      },
      "C15_pair_slot_matrix":{
        "A_bijection":True,"A_order":8,"states":225,
        "e49_A_equivariant_states":100,"non_equivariant_states":125,
        "non_equivariance_rate":125/225,
        "defect_vector_histogram":{str(k):v for k,v in sorted(defects.items())}
      },
      "joint_observability":{
        "C60_pair_domain":3600,"A_output_image":1800,"fiber":2,"kernel_shift":[30,30],
        "minimum_extra_information_bits":1,
        "restorers":["eta(Y)=floor(Y/30)","eta(D)=floor(D/30)","Y_branch:C12","D_branch:C12"],
        "non_restorers":["Y/D stems","C5_stem phases","N_Y/N_D","N_M/N_H",
          "source NaYin labels","49 pair slots","49 natural element codes"],
        "antipodal_invariance_checks":invariant_checks,
        "four_pillar_month_hour_invariance_checks":four_pillar_checks,
        "full_product_domain":full_domain,
        "full_product_image_without_selector":full_image_without_selector,
        "full_product_image_with_selector":full_image_with_selector,
        "eta_is_group_homomorphism":eta_hom
      },
      "evidence":{"finite_algebra":"PASS","enumeration":"PASS","ephemeris":"NOT_RUN",
        "semantic_search":"NOT_RUN","historical_transmission":"NOT_TESTED_BY_DESIGN",
        "XVAL_015":"UNTOUCHED","remote_CI":"NOT_RUN"}
    }

    bridge_header = ["pillar_index","branch_C12","stem_phase_C5","pair_slot_C15",
      "pair_coset_C3","pair_phase_k_C5","branch_parity_epsilon","beta_branch",
      "natural49_element_C5","nayin_natural_C5","nayin_source_label"]
    matrix_header = ["component","modulus","domain","A1_image","A2_image","A3_image",
      "A4_image","A5_image","A6_image","A7_image","A8_image","A1_kernel_size",
      "A_order_if_invertible","stable_projector_power"]
    operator_rows = [
      ["A23-01","i:C60","(b:C12,p:C5_stem)","CRT i -> (i mod12,i mod5)",60,60,1,"group isomorphism"],
      ["A23-02","(b:C12,p:C5_stem)","N_nat:C5","p+beta(b) mod5",60,60,1,"branch-conditioned set shear"],
      ["A23-03","r:C15_pair_slot","e49:C5_element","2*r+2*(r mod3) mod5",15,5,3,"3x5 transversal; not a group homomorphism"],
      ["A23-04","(b:C12,e49:C5)","i:C60","CRT inverse after subtracting beta(b)",60,60,1,"branch plus natural element recovers pillar"],
      ["A23-05","(C5_stem)^2","(C5_stem)^2","A=[[1,1],[1,-1]] mod5",25,25,1,"invertible; order8"],
      ["A23-06","(C12_branch)^2","(C12_branch)^2","A mod12",144,72,2,"kernel diagonal (6,6)"],
      ["A23-07","(C60_year,C60_day)","A60_pair","(Y+D,Y-D) mod60",3600,1800,2,"kernel diagonal half-cycle (30,30)"],
      ["A23-08","A60_pair","A60_pair + eta(Y):C2","eta(Y)=floor(Y/30)",3600,3600,1,"minimum one-bit selector"],
      ["A23-09","(C15_pair_slot)^2","(C15_pair_slot)^2","A mod15",225,225,1,"automorphism order8"],
      ["A23-10","(C15_pair_slot)^2","(C5_49_element)^2","e49 x e49 after A",225,100,not_applicable,"A-equivariance fails on 125/225 states"],
      ["A23-11","C5_source","C5_natural","phi=[2,4,3,0,1]",5,5,1,"bijection; not affine in standard Z5 labels"],
      ["A23-12","(C5_source)^2","(C5_source)^2","phi^-1 A phi",25,25,1,"typed conjugate retains order8"]
    ]
    return metrics, bridge_rows, matrix_rows, bridge_header, matrix_header, operator_rows

def main():
    metrics, bridge_rows, matrix_rows, bridge_header, matrix_header, operator_rows = run()
    out = Path(os.environ.get("XVAL_OUTPUT_DIR", Path(__file__).resolve().parents[1] / "研究整理"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "xval011_a23_metrics.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (out / "xval011_a23_c60_49_bridge.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(bridge_header); w.writerows(bridge_rows)
    with (out / "xval011_a23_matrix_crt_fibers.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(matrix_header); w.writerows(matrix_rows)
    with (out / "xval011_a23_typed_operator_graph.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["edge","typed_input","output","normal_form","domain","image","fiber","note"])
        w.writerows(operator_rows)
    with (out / "xval011_a23_source_recode.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source_label","element","natural49_index","zero_based_source","phi_cycle_type","phi_order"])
        for natural, source in enumerate(NATURAL_INDEX_TO_SOURCE):
            w.writerow([source, ELEMENTS[natural], natural, source-1, "3+2", 6])
    print("XVAL-011-A23 PASS")
    print("CRT60:", metrics["C60_CRT"]["checks"], "pillar states;", metrics["C60_CRT"]["addition_checks"], "addition checks")
    print("49/NaYin bridge:", metrics["49_NaYin_bridge"]["pillar_checks"], "checks")
    print("A60:", metrics["A15_matrix_lift"]["C60_pair"]["image"], "image / fiber", metrics["A15_matrix_lift"]["C60_pair"]["fiber"])
    print("A60 stable image:", metrics["A15_matrix_lift"]["C60_pair"]["stable_image"],
          "cycles", metrics["A15_matrix_lift"]["C60_pair"]["stable_cycle_histogram"])
    print("Source group: typed C5; type-erased negative control S5")
    print("A-equivariance 49:", metrics["C15_pair_slot_matrix"]["non_equivariant_states"], "/225 mismatches")
    print("Four-pillar antipodal invariance:", metrics["joint_observability"]["four_pillar_month_hour_invariance_checks"])
    print("Remote CI: NOT_RUN")

if __name__ == "__main__":
    main()
