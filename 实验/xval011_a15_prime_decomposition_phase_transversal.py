#!/usr/bin/env python3
"""XVAL-011-A15: exact finite-algebra fingerprint audit; stdlib only."""
from itertools import product, combinations
from collections import Counter, defaultdict
import json
import math

NAYIN_PAIR_CODES = (4,2,3,5,4,2,1,5,4,3,1,5,2,3,1,4,2,3,5,4,2,1,5,4,3,1,5,2,3,1)
NATURAL_INDEX_TO_SOURCE_CODE = (4,5,1,3,2)  # [金,土,水,木,火] -> source codes
SOURCE_CODE_TO_NATURAL = {code:i for i,code in enumerate(NATURAL_INDEX_TO_SOURCE_CODE)}
PILLAR_INDEX = {(t % 10, t % 12): t for t in range(60)}
A = ((1,1),(1,-1))
FIXED_POINT = (7,10)

def phi(x):
    m,h=x
    return ((m+h+2)%12,(m+1-h)%12)

def mat_vec(mat,v,modulus):
    return tuple(sum(mat[i][j]*v[j] for j in range(2))%modulus for i in range(2))

def mat_mul(a,b,modulus):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))%modulus for j in range(2)) for i in range(2))

def mat_pow(a,n,modulus):
    out=((1,0),(0,1))
    for _ in range(n):
        out=mat_mul(out,a,modulus)
    return out

def phi_iter(x,n):
    for _ in range(n):
        x=phi(x)
    return x

def nayin(t):
    return NAYIN_PAIR_CODES[(t%60)//2]

def five_tiger_rat(anchor_stem,branch):
    return (2*anchor_stem+branch)%10

def stem_for_phase(branch,phase):
    matches=[g for g in range(10) if g%2==branch%2 and g%5==phase]
    assert len(matches)==1
    return matches[0]

def cycle_index(stem,branch):
    return PILLAR_INDEX[(stem%10,branch%12)]

def permutation_cycles(p):
    seen=set()
    cycles=[]
    for i in range(len(p)):
        if i not in seen:
            c=[]
            j=i
            while j not in seen:
                seen.add(j)
                c.append(j)
                j=p[j]
            cycles.append(tuple(c))
    return cycles

def perm_compose(p,q):
    return tuple(p[q[i]] for i in range(len(q)))

def perm_group(generators,n=5):
    ident=tuple(range(n))
    group={ident}
    front=[ident]
    while front:
        x=front.pop()
        for g in generators:
            y=perm_compose(g,x)
            if y not in group:
                group.add(y)
                front.append(y)
    return group

def affine_comp(f,g):
    a,b=f
    c,d=g
    return ((a*c)%5,(a*d+b)%5)

def affine_inv(f):
    a,b=f
    ai=pow(a,-1,5)
    return (ai,(-ai*b)%5)

def affine_commutator(f,g):
    return affine_comp(affine_comp(affine_comp(f,g),affine_inv(f)),affine_inv(g))

def affine_group(generators):
    ident=(1,0)
    group={ident}
    front=[ident]
    while front:
        x=front.pop()
        for g in generators:
            y=affine_comp(g,x)
            if y not in group:
                group.add(y)
                front.append(y)
    return group

def matrix_image_size(mat,modulus):
    return len({mat_vec(mat,x,modulus) for x in product(range(modulus),repeat=2)})

def run_regression():
    # A. Centered month-hour affine map
    fixed=[(m,h) for m,h in product(range(12),repeat=2) if phi((m,h))==(m,h)]
    assert fixed==[FIXED_POINT]
    centered_tests=0
    for x in product(range(12),repeat=2):
        centered=tuple((x[i]-FIXED_POINT[i])%12 for i in range(2))
        out=phi(x)
        out_centered=tuple((out[i]-FIXED_POINT[i])%12 for i in range(2))
        assert out_centered==mat_vec(A,centered,12)
        centered_tests+=1

    iterate_rows=[]
    for n in range(1,9):
        fibers=defaultdict(list)
        for x in product(range(12),repeat=2):
            fibers[phi_iter(x,n)].append(x)
        multiplicities=set(map(len,fibers.values()))
        assert len(multiplicities)==1
        iterate_rows.append({"n":n,"image_size":len(fibers),"fiber_size":next(iter(multiplicities))})

    phi2_tests=phi4_tests=phi4_idempotence_tests=0
    for x in product(range(12),repeat=2):
        c=tuple((x[i]-FIXED_POINT[i])%12 for i in range(2))
        phi2=tuple((FIXED_POINT[i]+2*c[i])%12 for i in range(2))
        phi4=tuple((FIXED_POINT[i]+4*c[i])%12 for i in range(2))
        assert phi_iter(x,2)==phi2
        assert phi_iter(x,4)==phi4
        assert phi_iter(phi4,4)==phi4
        phi2_tests+=1
        phi4_tests+=1
        phi4_idempotence_tests+=1

    # B. CRT decomposition Z12 = Z3 x Z4
    assert len({(x%3,x%4) for x in range(12)})==12
    A3=tuple(tuple(v%3 for v in row) for row in A)
    A4=tuple(tuple(v%4 for v in row) for row in A)
    I3=((1,0),(0,1))
    assert mat_pow(A3,2,3)==((2,0),(0,2))
    assert mat_pow(A3,4,3)==I3
    assert mat_pow(A3,1,3)!=I3
    A4_image_sizes=[matrix_image_size(mat_pow(A4,n,4),4) for n in range(1,5)]
    assert A4_image_sizes==[8,4,2,1]
    assert mat_pow(A4,4,4)==((0,0),(0,0))

    unseen=set(product(range(3),repeat=2))
    A3_orbits=[]
    while unseen:
        start=min(unseen)
        cyc=[]
        x=start
        while x not in cyc:
            cyc.append(x)
            unseen.discard(x)
            x=mat_vec(A3,x,3)
        A3_orbits.append(cyc)
    assert sorted(len(x) for x in A3_orbits)==[1,4,4]

    # C. Scalar doubling, calendar start, and negative controls
    Q=lambda x: (2*x)%12
    S=lambda x: (2*x+8)%12
    assert all(S(x)==(4+2*(x-4))%12 for x in range(12))
    def iterate_scalar(f,x,n):
        for _ in range(n):
            x=f(x)
        return x
    scalar={}
    for name,f in (("doubling",Q),("calendar_start",S)):
        fixeds=[x for x in range(12) if f(x)==x]
        images=[len({iterate_scalar(f,x,n) for x in range(12)}) for n in range(1,7)]
        scalar[name]={"fixed_points":fixeds,"image_sizes":images}
    assert scalar["doubling"]=={"fixed_points":[0],"image_sizes":[6,3,3,3,3,3]}
    assert scalar["calendar_start"]=={"fixed_points":[4],"image_sizes":[6,3,3,3,3,3]}
    scalar_kernel=[d for d in range(12) if all(Q((x+d)%12)==Q(x) for x in range(12))]
    calendar_kernel=[d for d in range(12) if all(S((x+d)%12)==S(x) for x in range(12))]
    assert scalar_kernel==calendar_kernel==[0,6]

    preserving_shifts=[]
    for dm,dh in product(range(12),repeat=2):
        if all(phi(((m+dm)%12,(h+dh)%12))==phi((m,h)) for m,h in product(range(12),repeat=2)):
            preserving_shifts.append((dm,dh))
    assert preserving_shifts==[(0,0),(6,6)]

    # D. Five-phase affine group F_b(p)=2p+b
    Fmaps={b:tuple((2*p+b)%5 for p in range(5)) for b in range(5)}
    F_orders={}
    F_fixed={}
    for b,pmap in Fmaps.items():
        cycles=permutation_cycles(pmap)
        F_orders[b]=math.lcm(*[len(c) for c in cycles])
        F_fixed[b]=[p for p in range(5) if pmap[p]==p]
        assert F_orders[b]==4 and len(F_fixed[b])==1
    agl=affine_group([(2,b) for b in range(5)])
    assert len(agl)==20
    commutators={affine_commutator(f,g) for f in agl for g in agl}
    derived=affine_group(list(commutators))
    assert len(derived)==5
    noncommuting_pairs=sum(
        1 for b,c in combinations(range(5),2)
        if any(Fmaps[b][Fmaps[c][p]]!=Fmaps[c][Fmaps[b][p]] for p in range(5))
    )
    assert noncommuting_pairs==10
    commutator_tests=0
    for b,c in product(range(5),repeat=2):
        assert affine_commutator((2,b),(2,c))==(1,(c-b)%5)
        commutator_tests+=1
    multiplier_group_sizes={str(a):len(affine_group([(a,b) for b in range(5)])) for a in range(1,5)}
    assert multiplier_group_sizes=={"1":5,"2":20,"3":20,"4":10}

    # E. NaYin 15-pair 3x5 transversal in independent 49-number order
    branch_maps_source={}
    branch_maps_natural={}
    branch_beta={}
    branch_coset={}
    branch_r={}
    for c in range(6):
        source=[]
        natural=[]
        rseq=[]
        for phase in range(5):
            stem=stem_for_phase(c,phase)
            t=cycle_index(stem,c)
            code=nayin(t)
            r=(t//2)%15
            source.append(code-1)
            natural.append(SOURCE_CODE_TO_NATURAL[code])
            rseq.append(r)
        beta=natural[0]
        assert natural==[(phase+beta)%5 for phase in range(5)]
        assert beta==(c-2*(c%2))%5
        assert rseq[0]%3==c//2
        assert all((rseq[(p+1)%5]-rseq[p])%15==3 for p in range(5))
        branch_maps_source[c]=tuple(source)
        branch_maps_natural[c]=tuple(natural)
        branch_beta[c]=beta
        branch_coset[c]=rseq[0]%3
        branch_r[c]=rseq

    opposite_branch_tests=0
    for c in range(6):
        for phase in range(5):
            stem=stem_for_phase(c,phase)
            assert nayin(cycle_index(stem,c))==nayin(cycle_index(stem,c+6))
            opposite_branch_tests+=1

    natural_sequence=[SOURCE_CODE_TO_NATURAL[x] for x in NAYIN_PAIR_CODES[:15]]
    periods=[d for d in range(1,16) if all(natural_sequence[i]==natural_sequence[(i+d)%15] for i in range(15))]
    assert periods==[15]
    latin_rows=[]
    for c in range(3):
        row=[natural_sequence[(c+3*k)%15] for k in range(5)]
        expected=[(k+4*c)%5 for k in range(5)]
        assert row==expected and set(row)==set(range(5))
        latin_rows.append(row)
    assert Counter(natural_sequence)==Counter({i:3 for i in range(5)})
    latin_formula_tests=0
    for r in range(15):
        c=r%3
        k=((r-c)//3)%5
        assert natural_sequence[r]==(k+4*c)%5
        assert natural_sequence[r]==(2*r+2*(r%3))%5
        latin_formula_tests+=1

    # Label sensitivity: source-code order vs canonical 49-number order
    source_unique=list(dict.fromkeys(branch_maps_source.values()))
    natural_unique=list(dict.fromkeys(branch_maps_natural.values()))
    source_group=perm_group(source_unique)
    natural_group=perm_group(natural_unique)
    assert len(source_unique)==5 and len(natural_unique)==5
    assert len(source_group)==120 and len(natural_group)==5
    pairwise_S5_pairs=0
    for p,q in combinations(source_unique,2):
        assert len(perm_group([p,q]))==120
        pairwise_S5_pairs+=1
    assert pairwise_S5_pairs==10

    # F. Exact five-tiger/five-rat lift to sexagenary cycle index
    beta_c={c:(c-2*(c%2))%5 for c in range(6)}
    def beta_prime(b):
        return (b+beta_c[b%6])%5
    beta_prime_sequence=[beta_prime(b) for b in range(30)]
    beta_prime_periods=[
        d for d in range(1,31)
        if all(beta_prime_sequence[i]==beta_prime_sequence[(i+d)%30] for i in range(30))
    ]
    assert beta_prime_periods==[30]
    assert Counter(beta_prime_sequence)==Counter({i:6 for i in range(5)})

    derived_link_tests=0
    for anchor_phase,branch in product(range(5),range(12)):
        derived_stem=five_tiger_rat(anchor_phase,branch)
        t=cycle_index(derived_stem,branch)
        assert t==(branch+12*anchor_phase)%60
        pair_index=(t//2)%15
        assert pair_index==((branch//2)+6*anchor_phase)%15
        assert pair_index%3==(branch//2)%3
        natural_code=SOURCE_CODE_TO_NATURAL[nayin(t)]
        assert natural_code==(2*anchor_phase+beta_prime(branch))%5
        derived_link_tests+=1

    # Full formal four-pillar state grid, including all four NaYin candidates
    decode={}
    for branch in range(12):
        for stem in range(10):
            if stem%2==branch%2:
                decode[(branch,nayin(cycle_index(stem,branch)))]=stem

    full_states=month_lift_tests=hour_lift_tests=full_candidate_decodes=0
    for ty,mb,td,hb in product(range(60),range(12),range(60),range(12)):
        ys,yb=ty%10,ty%12
        ds,db=td%10,td%12
        yp=ys%5
        dp=ds%5
        ms=five_tiger_rat(ys,mb)
        hs=five_tiger_rat(ds,hb)
        tm=cycle_index(ms,mb)
        th=cycle_index(hs,hb)
        assert tm==(mb+12*yp)%60
        assert th==(hb+12*dp)%60
        candidates=(
            (yb,nayin(ty),ys),
            (mb,nayin(tm),ms),
            (db,nayin(td),ds),
            (hb,nayin(th),hs),
        )
        for branch,code,expected_stem in candidates:
            assert decode[(branch,code)]==expected_stem
            full_candidate_decodes+=1
        assert SOURCE_CODE_TO_NATURAL[nayin(tm)]==(2*yp+beta_prime(mb))%5
        assert SOURCE_CODE_TO_NATURAL[nayin(th)]==(2*dp+beta_prime(hb))%5
        month_lift_tests+=1
        hour_lift_tests+=1
        full_states+=1
    assert full_states==518400
    assert full_candidate_decodes==2073600

    return {
        "node":"XVAL-011-A15",
        "status":"PASS",
        "protocol":"MFP-v1.0",
        "method":"term-blind mathematical/data-structure analysis; no new semantic search",
        "month_hour_affine_map":{
            "map":"Phi(M,H)=(M+H+2,M+1-H) mod12",
            "unique_fixed_point":list(FIXED_POINT),
            "linear_part":[list(row) for row in A],
            "centered_form":"Phi(x)-p=A(x-p), p=(7,10)",
            "determinant_mod12":10,
            "smith_normal_form_over_Z":[1,2],
            "A_squared":"2I mod12",
            "A_fourth":"4I mod12",
            "iterate_image_fiber":iterate_rows,
            "phi2_identity_tests":phi2_tests,
            "phi4_identity_tests":phi4_tests,
            "phi4_idempotence_tests":phi4_idempotence_tests,
            "phi4_projector":"p+4(x-p), image p+(4Z12)^2, 9 states",
            "centered_linearization_tests":centered_tests,
            "kernel_shifts":[list(x) for x in preserving_shifts]
        },
        "crt_primary_decomposition":{
            "Z12":"Z3 x Z4",
            "crt_bijection_states":12,
            "A_mod3_order":4,
            "A_mod3_square":"-I",
            "A_mod3_fourth":"I",
            "A_mod3_orbits":A3_orbits,
            "A_mod4_nilpotency_index":4,
            "A_mod4_image_sizes":A4_image_sizes,
            "A_mod4_fourth":"zero matrix"
        },
        "scalar_doubling_family":{
            "Q":"Q(x)=2x mod12",
            "calendar_start":"S(x)=2x+8=4+2(x-4) mod12",
            "fixed_points":{"Q":[0],"S":[4]},
            "kernel_shifts":{"Q":scalar_kernel,"S":calendar_kernel},
            "image_sizes":scalar,
            "Phi_squared":"coordinatewise Q centered at p; S is translate-conjugate to Q; YEL+BLK=Q(B)"
        },
        "five_phase_affine_family":{
            "operator":"F_b(p)=2p+b mod5",
            "orders":F_orders,
            "cycle_type":"one fixed point plus one 4-cycle",
            "fixed_points":F_fixed,
            "generated_group":"AGL(1,5)",
            "group_order":len(agl),
            "commutator_subgroup_order":len(derived),
            "commutator":"[F_b,F_c]=translation by c-b mod5",
            "commutator_tests":commutator_tests,
            "distinct_noncommuting_pairs":noncommuting_pairs,
            "multiplier_control_group_sizes":multiplier_group_sizes
        },
        "nayin_3x5_transversal":{
            "source_pair_codes_first15":list(NAYIN_PAIR_CODES[:15]),
            "natural_sequence":natural_sequence,
            "minimal_period":15,
            "each_natural_element_frequency":3,
            "latin_rectangle_rows":latin_rows,
            "formula":"r=c+3k; e(r)=k+4c mod5=(2r+2(r mod3)) mod5",
            "formula_tests":latin_formula_tests,
            "branch_maps_natural":{str(k):list(v) for k,v in branch_maps_natural.items()},
            "branch_offsets_beta":{str(k):v for k,v in branch_beta.items()},
            "branch_coset_rows":{str(k):v for k,v in branch_coset.items()},
            "opposite_branch_tests":opposite_branch_tests,
            "label_sensitivity":{
                "source_numeric_code_group_order":len(source_group),
                "natural_49_order_group_order":len(natural_group),
                "source_map_pairs_generating_S5":pairwise_S5_pairs,
                "interpretation":"A13 non-affinity/S5 is source-label dependent; in [金,土,水,木,火] order the maps are translations generating C5"
            }
        },
        "five_tiger_rat_nayin_composition":{
            "derived_cycle_index":"t'=(b+12p) mod60",
            "derived_pair_index":"r'=(floor(b/2)+6p) mod15",
            "natural_nayin":"2p+beta_prime(b) mod5",
            "beta_prime_formula":"beta_prime(b)=b+beta_(b mod6) mod5",
            "beta_prime_period30":beta_prime_sequence,
            "beta_prime_minimal_period":30,
            "beta_prime_frequency":dict(Counter(beta_prime_sequence)),
            "link_tests":derived_link_tests,
            "full_four_pillar_states":full_states,
            "month_lift_tests":month_lift_tests,
            "hour_lift_tests":hour_lift_tests,
            "four_candidate_decodes":full_candidate_decodes
        },
        "negative_controls":{
            "month_hour_kernel_exact":[[0,0],[6,6]],
            "single_axis_shift_not_in_kernel":True,
            "scalar_kernel_exact":[0,6],
            "output_label_recode_changes_affine_and_group_classification":True,
            "multiplier_controls":multiplier_group_sizes
        },
        "caveats":[
            "The 518400 four-pillar states enforce Five Tiger/Five Rat consistency but not actual calendar-date compatibility.",
            "M and H are residues in Z12; month ordinal 1..12 is one complete residue system, H=0..11.",
            "The NaYin 3x5 representation uses the independent 49-number arithmetic order [金,土,水,木,火]; the source Huang/Hei numeral order [水1,火2,木3,金4,土5] is a different output coding.",
            "A13 non-affinity is valid in source numeric labels but not invariant under output relabeling; canonical 49-number order makes branch maps translations.",
            "Permutation-group closure across differently coded input/output sets is coordinate-sensitive, not a label-free invariant.",
            "No historical transmission, concealment, celestial referent, or original NaYin source pillar is established.",
            "XVAL-015 remains independent."
        ]
    }

if __name__=="__main__":
    print(json.dumps(run_regression(),ensure_ascii=False,indent=2))
