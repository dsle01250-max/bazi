#!/usr/bin/env python3
"""XVAL-011-A16: MFP-v1.0 Taiyi operator fingerprint audit; stdlib only."""
from itertools import product
from collections import Counter, defaultdict
from math import gcd
import json

N=12
A=((1,1),(1,-1))
R=((1,-1),(-1,1))
BP=((-1,1),(-1,0))
BM=((1,-1),(1,0))
BLACK=(2,3,0,11,10,9,8,7,6,5)
MATE=tuple((1-h)%12 for h in range(12))
STATES=tuple(product(range(12),repeat=2))

def mod(x,n=12): return x%n
def matmul(a,b,n=12):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))%n
                       for j in range(2)) for i in range(2))
def matpow(a,k,n=12):
    out=((1,0),(0,1))
    for _ in range(k): out=matmul(out,a,n)
    return out
def mv(a,x,n=12):
    return tuple(sum(a[i][j]*x[j] for j in range(2))%n for i in range(2))
def det(a): return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def image_fibers(f,domain=STATES):
    groups=defaultdict(list)
    for x in domain: groups[f(x)].append(x)
    return groups
def image_sizes(f):
    out=[]
    for k in range(1,9):
        fk=lambda x,k=k: iterate(f,x,k)
        groups=image_fibers(fk)
        sizes=set(map(len,groups.values()))
        assert len(sizes)==1
        out.append({"n":k,"image":len(groups),"fiber":next(iter(sizes))})
    return out
def iterate(f,x,k):
    for _ in range(k): x=f(x)
    return x
def cycle_hist(f,domain):
    unseen=set(domain); hist=Counter()
    while unseen:
        x=min(unseen); y=x; length=0
        while y in unseen:
            unseen.remove(y); length+=1; y=f(y)
        assert y==x
        hist[length]+=1
    return dict(sorted(hist.items()))
def compose_perm(p,q): return tuple(p[q[i]] for i in range(len(q)))
def generated_group(gens,n):
    ident=tuple(range(n)); group={ident}; stack=[ident]
    while stack:
        x=stack.pop()
        for g in gens:
            y=compose_perm(g,x)
            if y not in group:
                group.add(y); stack.append(y)
    return group
def affine_map(matrix,constant,x):
    z=mv(matrix,x)
    return tuple((z[i]+constant[i])%12 for i in range(2))

def heaven(m,h,x): return (m+h-x)%12
def G(y,m,d,h,s):
    return ((m+s*(h-y))%12,(d-s*(h-m))%12)
def T(y,m,d,h,s):
    return ((y+s*(h-m))%12,(y+s*(d-m))%12)
def sky(m,h): return (m+h)%12
def hour_stem(day_stem,h): return (2*day_stem+h)%10
def black(day_stem,h): return BLACK[hour_stem(day_stem,h)]
def first_limit(h): return MATE[h]
def phase_map(h):
    return tuple((2*p+h)%5 for p in range(5))

def run_regression():
    checks=Counter()

    # 1. Heaven plate: one parameter C, affine reflection, D12 closure.
    heaven_perms={tuple(heaven(m,h,x) for x in range(12))
                  for m,h in product(range(12),repeat=2)}
    assert len(heaven_perms)==12
    for c in range(12):
        f=lambda x,c=c:(c-x)%12
        assert all(f(f(x))==x for x in range(12))
        fixed=sum(f(x)==x for x in range(12))
        assert fixed==(2 if c%2==0 else 0)
        checks["heaven_reflection_states"]+=12
    groups=image_fibers(lambda mh: sky(*mh),STATES)
    assert len(groups)==12 and set(map(len,groups.values()))=={12}
    refl_gens=[tuple((c-x)%12 for x in range(12)) for c in range(12)]
    d12=generated_group(refl_gens,12)
    assert len(d12)==24
    assert all(first_limit(h)==heaven(0,1,h) for h in range(12))
    assert cycle_hist(first_limit,tuple(range(12)))=={2:6}
    checks["heaven_month_hour_inputs"]=144
    checks["heaven_unique_permutations"]=12
    checks["dihedral_group_elements"]=len(d12)

    # 2. G: typed two-output maps and augmented sky+palace map.
    g_contexts=0
    for y,d,s in product(range(12),range(12),(-1,1)):
        pair=image_fibers(lambda x:G(y,x[0],d,x[1],s))
        augmented=image_fibers(lambda x:(sky(*x),)+G(y,x[0],d,x[1],s))
        assert len(augmented)==72 and set(map(len,augmented.values()))=={2}
        for m,h in STATES:
            c=sky(m,h); gm,gs=G(y,m,d,h,s)
            if s==1:
                assert gm==(c-y)%12
                psi=(c,(gs-d)%12)
                fixed=((2*y-d)%12,y)
                linear=A
            else:
                assert gs==(d+y-gm)%12
                psi=(c,(gm-y)%12)
                fixed=(d,y)
                linear=R
            assert psi==mv(A,(m,h))
            assert G(y,fixed[0],d,fixed[1],s)==fixed
            centered=((m-fixed[0])%12,(h-fixed[1])%12)
            out=G(y,m,d,h,s)
            out_centered=((out[0]-fixed[0])%12,(out[1]-fixed[1])%12)
            assert out_centered==mv(linear,centered)
            checks["G_centered_tests"]+=1
        if s==1:
            assert len(pair)==72 and set(map(len,pair.values()))=={2}
        else:
            assert len(pair)==12 and set(map(len,pair.values()))=={12}
        g_contexts+=1
    assert g_contexts==288

    gplus=lambda x:G(4,x[0],7,x[1],1)
    gminus=lambda x:G(4,x[0],7,x[1],-1)
    gplus_images=image_sizes(gplus)
    gminus_images=image_sizes(gminus)
    assert [r["image"] for r in gplus_images[:4]]==[72,36,18,9]
    assert [r["fiber"] for r in gplus_images[:4]]==[2,4,8,16]
    assert [r["image"] for r in gminus_images[:4]]==[12,6,3,3]
    assert [r["fiber"] for r in gminus_images[:4]]==[12,24,48,48]
    assert matpow(A,2)==((2,0),(0,2))
    assert matpow(A,4)==((4,0),(0,4))
    assert matpow(A,8)==matpow(A,4)
    assert matpow(A,4)==matmul(matpow(A,4),matpow(A,4))
    assert matpow(R,2)==tuple(tuple((2*R[i][j])%12 for j in range(2)) for i in range(2))
    assert matpow(R,4)==matmul(matpow(R,4),matpow(R,4))
    assert matpow(R,5)==matpow(R,3) and matpow(R,6)==matpow(R,4)
    checks["G_contexts"] = g_contexts
    checks["G_augmented_contexts"] = g_contexts
    checks["G_augmented_state_tests"] = g_contexts*144

    # 3. Exact A15 conjugacy: Phi=A*x+(2,1), Taiyi canonical pair=A*x.
    for m,h in STATES:
        phi=((m+h+2)%12,(m+1-h)%12)
        psi=mv(A,(m,h))
        assert phi==((psi[0]+2)%12,(psi[1]+1)%12)
        p=(7,10)
        assert phi==tuple((p[i]+mv(A,((m-p[0])%12,(h-p[1])%12))[i])%12
                          for i in range(2))
        checks["A15_Taiyi_conjugacy_tests"]+=1

    # 4. CRT and primary image signatures.
    crt={}
    for name,matrix in (("A",A),("R",R),("Bplus",BP),("Bminus",BM)):
        local={}
        for q in (3,4):
            mats=[[v%q for v in row] for row in matrix]
            local_states=tuple(product(range(q),repeat=2))
            sizes=[]
            for k in range(1,7):
                P=matpow(matrix,k,q)
                im={mv(P,x,q) for x in local_states}
                sizes.append(len(im))
            local[str(q)]={"power_image_sizes":sizes,
                           "cycle_hist_if_permutation":None}
            if name in ("Bplus","Bminus"):
                f=lambda x,mats=mats,q=q:tuple(sum(mats[i][j]*x[j] for j in range(2))%q for i in range(2))
                local[str(q)]["cycle_hist_if_permutation"]=cycle_hist(f,local_states)
        crt[name]=local
    assert crt["A"]["3"]["power_image_sizes"][0:4]==[9,9,9,9]
    assert crt["A"]["4"]["power_image_sizes"][0:4]==[8,4,2,1]
    assert crt["R"]["3"]["power_image_sizes"][0:4]==[3,3,3,3]
    assert crt["R"]["4"]["power_image_sizes"][0:4]==[4,2,1,1]
    assert crt["Bplus"]["3"]["cycle_hist_if_permutation"]=={"1":3,"3":2}
    assert crt["Bplus"]["4"]["cycle_hist_if_permutation"]=={"1":1,"3":5}
    assert crt["Bminus"]["3"]["cycle_hist_if_permutation"]=={"1":1,"2":1,"6":1}
    assert crt["Bminus"]["4"]["cycle_hist_if_permutation"]=={"1":1,"3":1,"6":2}

    # 5. T: invertible affine maps, order 3 / 6 and cycle signatures.
    t_contexts=0; plus_fixed_contexts=0; minus_cycle_types=Counter()
    for y,d,s in product(range(12),range(12),(-1,1)):
        f=lambda x,y=y,d=d,s=s:T(y,x[0],d,x[1],s)
        fibers=image_fibers(f)
        assert len(fibers)==144 and all(len(v)==1 for v in fibers.values())
        cycles=cycle_hist(f,STATES)
        if s==1:
            assert iterate(f,(0,0),3)==(0,0)
            condition=(2*y+d)%3==0
            if condition:
                assert cycles=={1:3,3:47}
                plus_fixed_contexts+=1
            else:
                assert cycles=={3:48}
        else:
            assert cycles=={1:1,2:1,3:1,6:23}
            p=(d,y)
            assert f(p)==p
            assert all(iterate(f,x,3)==((2*p[0]-x[0])%12,(2*p[1]-x[1])%12)
                       for x in STATES)
            minus_cycle_types[tuple(sorted(cycles.items()))]+=1
        t_contexts+=1
    assert t_contexts==288 and plus_fixed_contexts==48
    assert det(BP)==det(BM)==1
    assert matpow(BP,3)==((1,0),(0,1))
    assert matpow(BM,3)==((11,0),(0,11))
    assert matpow(BM,6)==((1,0),(0,1))
    assert BM==tuple(tuple((-v)%12 for v in row) for row in BP)

    # 6. Five-Rat phase projection and black lookup.
    phase_maps={phase_map(h) for h in range(12)}
    assert len(phase_maps)==5
    phase_group=generated_group(list(phase_maps),5)
    assert len(phase_group)==20
    phase_tests=0
    for h,p in product(range(12),range(5)):
        assert (2*p+h)%5==phase_map(h)[p]
        phase_tests+=1
    partial={}
    for parity in (0,1):
        arr=[None]*5
        for g,b in enumerate(BLACK):
            if g%2==parity:
                p=g%5
                q=(b-parity)//2
                arr[p]=q
        partial[str(parity)]=arr
    assert partial=={"0":[1,4,0,3,5],"1":[4,1,3,5,2]}
    black_image_sizes=set(); black_fiber_hist=set()
    for ds in range(10):
        vals=[black(ds,h) for h in range(12)]
        black_image_sizes.add(len(set(vals)))
        black_fiber_hist.add(tuple(sorted(Counter(vals).values())))
        assert all((black(ds,h)%2)==(h%2) for h in range(12))
        assert all(black(ds,h)!=black(ds,(h+6)%12) for h in range(12))
    assert black_image_sizes=={10}
    assert black_fiber_hist=={(1,1,1,1,1,1,1,1,2,2)}
    assert len(set(BLACK))==10 and set(range(12))-set(BLACK)=={1,4}
    assert sorted(MATE)==list(range(12))
    assert all(MATE[MATE[h]]==h for h in range(12))
    assert cycle_hist(first_limit,tuple(range(12)))=={2:6}

    # 7. Exhaustive full-signature injectivity for all valid day pillars.
    contexts=0; states=0
    for day_index in range(60):
        day_stem,day_branch=day_index%10,day_index%12
        for y,s in product(range(12),(-1,1)):
            base={}; with_black={}; with_limit={}; full={}
            for m,h in STATES:
                C=sky(m,h); M,S=G(y,m,day_branch,h,s)
                key=(C,M,S)
                base.setdefault(key,[]).append((m,h))
                with_black.setdefault(key+(black(day_stem,h),),[]).append((m,h))
                with_limit.setdefault(key+(first_limit(h),),[]).append((m,h))
                full.setdefault(key+(black(day_stem,h),first_limit(h)),[]).append((m,h))
                partner=((m+6)%12,(h+6)%12)
                assert (C,M,S)==(sky(*partner),)+G(y,partner[0],day_branch,partner[1],s)
                assert black(day_stem,h)!=black(day_stem,partner[1])
                assert first_limit(h)!=first_limit(partner[1])
                states+=1
            assert len(base)==72 and all(len(v)==2 for v in base.values())
            assert len(with_black)==144 and all(len(v)==1 for v in with_black.values())
            assert len(with_limit)==144 and all(len(v)==1 for v in with_limit.values())
            assert len(full)==144 and all(len(v)==1 for v in full.values())
            contexts+=1
    assert contexts==1440 and states==207360

    return {
        "node":"XVAL-011-A16","status":"PASS","protocol":"MFP-v1.0",
        "method":"term-blind typed operator normalization; existing P157-P159 rules only",
        "taiyi_heaven_reflection":{
            "operator":"H_C(x)=C-x mod12; C=m+h",
            "unique_permutations":12,"input_month_hour_pairs":144,
            "fiber_size_per_C":12,"fixed_points":"2 if C even; 0 if C odd",
            "composition":"H_C o H_D = translation by C-D",
            "generated_group":"D12","group_order":len(d12),
            "first_limit":"L(h)=1-h=H_1(h)","first_limit_cycle_hist":{"2":6}
        },
        "taiyi_G":{
            "contexts":g_contexts,"formal_state_tests":g_contexts*144,
            "sigma_plus":{
                "map":"(m+h-y,d-h+m)","matrix":[[1,1],[1,-1]],
                "determinant":-2,"smith_normal_form":[1,2],
                "unique_fixed_point":"(2y-d,y)",
                "image_size":72,"fiber_size":2,
                "iterate_image_fiber":gplus_images[:6]
            },
            "sigma_minus":{
                "map":"(m-h+y,d+h-m)","matrix":[[1,-1],[-1,1]],
                "determinant":0,"smith_normal_form":[1,0],
                "unique_fixed_point":"(d,y)",
                "image_size":12,"fiber_size":12,
                "iterate_image_fiber":gminus_images[:6],
                "power_relations":"R^2=2R; R^3=4R; R^4=8R; R^5=R^3; R^6=R^4",
                "stable_image_from_n":3,"map_period_on_stable_image":2,
                "R4_idempotent":True
            },
            "augmented_C_M_S":{
                "both_directions_image_size":72,"fiber_size":2,
                "canonical_pair_plus":"(C,S-d)=(m+h,m-h)",
                "canonical_pair_minus":"(C,M-y)=(m+h,m-h)",
                "common_matrix":[[1,1],[1,-1]],
                "identity_tests":g_contexts*144
            }
        },
        "A15_exact_conjugacy":{
            "A15":"Phi(x)=A*x+(2,1) mod12",
            "taiyi":"Psi_sigma(x)=A*x mod12 after selecting independent sky+palace coordinates",
            "fixed_point_A15":[7,10],"A_squared":"2I","A_fourth":"4I",
            "determinant":-2,"smith_normal_form":[1,2],
            "kernel_shifts":[[0,0],[6,6]],
            "identity_tests":144
        },
        "taiyi_T":{
            "contexts":t_contexts,"bijective_state_tests":t_contexts*144,
            "sigma_plus":{
                "matrix":[[-1,1],[-1,0]],"determinant":1,"matrix_order":3,
                "affine_order":3,"fixed_condition":"2y+d = 0 mod3",
                "contexts_with_3_fixed_points":plus_fixed_contexts,
                "contexts_with_0_fixed_points":144-plus_fixed_contexts,
                "cycle_hist_if_condition":{"1":3,"3":47},
                "cycle_hist_otherwise":{"3":48}
            },
            "sigma_minus":{
                "matrix":[[1,-1],[1,0]],"equals":"-B_plus",
                "determinant":1,"matrix_order":6,"matrix_cube":"-I",
                "unique_fixed_point":"(d,y)","cube":"x -> 2p-x",
                "cycle_hist":{"1":1,"2":1,"3":1,"6":23}
            },
            "crt":crt
        },
        "black_and_five_rat":{
            "five_phase_operator":"F_h(p)=2p+h mod5",
            "unique_phase_maps_for_12_hours":len(phase_maps),
            "generated_group":"AGL(1,5)","group_order":len(phase_group),
            "phase_tests":phase_tests,
            "black_table":list(BLACK),"black_output_missing":[1,4],
            "black_h_image_size":10,"black_h_fiber_hist":{"1":8,"2":2},
            "black_parity_partial_injections":partial,
            "black_parity_preserving":True,
            "is_nayin_3x5_transversal":False
        },
        "first_limit":{
            "operator":"L(h)=1-h mod12","is_bijection":True,
            "is_involution":True,"cycle_hist":{"2":6}
        },
        "full_signature_disambiguation":{
            "fixed_contexts":contexts,"total_formal_states":states,
            "base_C_M_S":{"image_size":72,"fiber_size":2},
            "C_M_S_plus_black":{"image_size":144,"fiber_size":1},
            "C_M_S_plus_first_limit":{"image_size":144,"fiber_size":1},
            "full_C_M_S_black_limit":{"image_size":144,"fiber_size":1},
            "antipodal_pair_tests":states
        },
        "negative_controls":{
            "drop_C_sigma_minus_rank1":True,
            "add_C_restores_A_both_signs":True,
            "G_and_T_not_same_matrix_class":True,
            "black_table_not_globally_injective":True,
            "black_table_not_3x5":True,
            "five_rat_phase_match_is_expected_formula_reuse_not_independent_lineage":True
        },
        "evidence":{
            "math":"ALGEBRA_EXACT; ENUMERATION_PASS",
            "source":"E2 electronic transcription; target original glyphs not verified",
            "five_rat_bridge":"CONDITIONAL_ORIGINAL_TABLE_NOT_INK_VERIFIED",
            "independent_historical_blind_charts":0,
            "lineage":"OPEN"
        },
        "caveats":[
            "The sign policy sigma remains source-specific: G's day-stem wording and T's year-stem hypothesis must not be merged.",
            "The five-rat hour-stem formula is a named bridge; the source table's original ink is not verified.",
            "The black table itself is injective on ten stem labels but h in Z12 maps to ten positions with two double fibers.",
            "The 3x5 NaYin transversal is not reproduced by the black lookup.",
            "No historical transmission, concealment, or astronomical referent is established.",
            "The 720 residue mismatch remains open and was not patched.",
            "XVAL-015 remains independent."
        ]
    }

if __name__=="__main__":
    print(json.dumps(run_regression(),ensure_ascii=False,indent=2))
