#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A20: full identifiability lattice for month/hour and NaYin candidates.
stdlib only; no ephemeris or historical-source claims.
"""
from collections import Counter, defaultdict
from itertools import product
import csv, json
from pathlib import Path

NAYIN_PAIR_SOURCE=(4,2,3,5,4,2,1,5,4,3,1,5,2,3,1,4,2,3,5,4,2,1,5,4,3,1,5,2,3,1)
NATURAL_INDEX_TO_SOURCE=(4,5,1,3,2)
SOURCE_TO_NATURAL={code:i for i,code in enumerate(NATURAL_INDEX_TO_SOURCE)}
BLACK=(2,3,0,11,10,9,8,7,6,5)

def pidx(stem,branch):
    for i in range(60):
        if i%10==stem%10 and i%12==branch%12:return i
    raise ValueError((stem,branch))

def ny(index): return NAYIN_PAIR_SOURCE[(index%60)//2]
def g_a12(m,h): return (m+h+2)%12
def p_p38(m,h): return (4-m-h)%12
def a15_second(m,h): return (m+1-h)%12
def b0(m,h,y,sigma,d): return (y+sigma*(m-d+h))%12

def outputs(m,h,y,sigma,d,n,natural=False):
    g=g_a12(m,h); p=p_p38(m,h); base=b0(m,h,y,sigma,d)
    offset=SOURCE_TO_NATURAL[n] if natural else n-1
    return {"G_A12":g,"P38":p,"B0":base,
            "YEL":(base+sigma*offset)%12,
            "BLK":(base-sigma*offset)%12,
            "A15":a15_second(m,h)}

def histogram_for(keys,sigma_tied):
    fibers=Counter(); states=0
    for m,h,y,d,n in product(range(12),range(12),range(12),range(1,31),range(1,6)):
        sigmas=(1 if y%2==0 else -1,) if sigma_tied else (-1,1)
        for sigma in sigmas:
            row=outputs(m,h,y,sigma,d,n)
            fibers[tuple(row[k] for k in keys)]+=1; states+=1
    return {"states":states,"output_codes":len(fibers),
            "fiber_histogram":dict(sorted(Counter(fibers.values()).items())),
            "min_fiber":min(fibers.values()),"max_fiber":max(fibers.values())}

def run():
    base_fibers=Counter(); a15_fibers=Counter()
    p38_checks=anti_checks=residual_checks=0
    for m,h in product(range(12),repeat=2):
        g=g_a12(m,h); base_fibers[g]+=1
        a15_fibers[(g,a15_second(m,h))]+=1
        assert p_p38(m,h)==(6-g)%12; p38_checks+=1
        for t in range(12):
            m2,h2=(m+t)%12,(h-t)%12
            assert g_a12(m2,h2)==g and p_p38(m2,h2)==p_p38(m,h)
            anti_checks+=1
            if a15_second(m2,h2)==a15_second(m,h):
                assert t in (0,6); residual_checks+=1
    assert len(base_fibers)==12 and set(base_fibers.values())=={12}
    assert len(a15_fibers)==72 and set(a15_fibers.values())=={2}

    def matmap(x,n):
        m,h=x; return ((m+h)%n,(m-h)%n)
    crt={}
    for n in (3,4):
        image={matmap(x,n) for x in product(range(n),repeat=2)}
        kernel=[x for x in product(range(n),repeat=2) if matmap(x,n)==(0,0)]
        crt[str(n)]={"domain":n*n,"image":len(image),"kernel_size":len(kernel)}
    assert crt["3"]=={"domain":9,"image":9,"kernel_size":1}
    assert crt["4"]=={"domain":16,"image":8,"kernel_size":2}

    hour_tests=0
    for daystem in range(10):
        fibers=Counter((g_a12(m,h),a15_second(m,h),(2*daystem+h)%10)
                       for m,h in product(range(12),repeat=2))
        assert len(fibers)==144 and set(fibers.values())=={1}; hour_tests+=144

    black_tests=0
    assert len(set(BLACK))==10
    for daystem in range(10):
        for h in range(12):
            s0=(2*daystem+h)%10; s6=(2*daystem+(h+6)%12)%10
            assert s0!=s6 and BLACK[s0]!=BLACK[s6]; black_tests+=1

    nm_tests=nh_tests=0
    for yi in range(60):
        ys=yi%10
        for M in range(1,13):
            mb=(M+1)%12; ms=(2*ys+mb)%10
            mb6=(mb+6)%12; ms6=(2*ys+mb6)%10
            assert ny(pidx(ms,mb))!=ny(pidx(ms6,mb6)); nm_tests+=1
    for di in range(60):
        ds=di%10
        for h in range(12):
            hs=(2*ds+h)%10; h6=(h+6)%12; hs6=(2*ds+h6)%10
            assert ny(pidx(hs,h))!=ny(pidx(hs6,h6)); nh_tests+=1

    nm_bij=nh_bij=0
    for yi in range(60):
        ys=yi%10; fibers=Counter()
        for M,h in product(range(1,13),range(12)):
            mb=(M+1)%12; ms=(2*ys+mb)%10
            fibers[(g_a12(M,h),a15_second(M,h),ny(pidx(ms,mb)))]+=1
        assert len(fibers)==144 and set(fibers.values())=={1}; nm_bij+=144
    for di in range(60):
        ds=di%10; fibers=Counter()
        for M,h in product(range(1,13),range(12)):
            hs=(2*ds+h)%10
            fibers[(g_a12(M,h),a15_second(M,h),ny(pidx(hs,h)))]+=1
        assert len(fibers)==144 and set(fibers.values())=={1}; nh_bij+=144

    distinct=Counter(); natural_distinct=Counter(); pair_eq=Counter(); slot_mult=Counter()
    contexts=decodes=0
    for yi in range(60):
        ys=yi%10; nyv=ny(yi)
        for M in range(1,13):
            mb=(M+1)%12; ms=(2*ys+mb)%10; nm=ny(pidx(ms,mb))
            for di in range(60):
                ds=di%10; nd=ny(di)
                for h in range(12):
                    hs=(2*ds+h)%10; nh=ny(pidx(hs,h))
                    vals=(nyv,nm,nd,nh)
                    nvals=tuple(SOURCE_TO_NATURAL[v] for v in vals)
                    distinct[len(set(vals))]+=1; natural_distinct[len(set(nvals))]+=1
                    c=Counter(vals)
                    for v in vals: slot_mult[c[v]]+=1
                    for a,b in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)):
                        pair_eq[(a,b,vals[a]==vals[b])]+=1
                    contexts+=1; decodes+=4
                    assert ms%2==mb%2 and hs%2==h%2
    assert contexts==518400 and decodes==2073600 and distinct==natural_distinct
    assert all(pair_eq[(a,b,True)]==103680 for a,b in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)))

    nat_map=[SOURCE_TO_NATURAL[c] for c in range(1,6)]
    affine=[]
    for a in range(1,5):
        for b in range(5):
            if [(a*x+b)%5 for x in range(5)]==nat_map: affine.append((a,b))
    assert not affine
    offsets=[{"source_code":c,"source_offset":c-1,"natural_index":SOURCE_TO_NATURAL[c]} for c in range(1,6)]
    assert all(x["source_offset"]!=x["natural_index"] for x in offsets)

    fieldsets={
      "observable_G_YEL_BLK":["G_A12","YEL","BLK"],
      "plus_P38_reflection":["G_A12","P38","YEL","BLK"],
      "plus_derived_B0":["G_A12","B0","YEL","BLK"],
      "plus_independent_A15_difference":["G_A12","A15","YEL","BLK"],
      "plus_A15_difference_and_B0":["G_A12","A15","B0","YEL","BLK"]}
    equiv={}
    for mode,tied in (("sigma_independent",False),("legal_year_parity_sigma",True)):
        equiv[mode]={name:histogram_for(keys,tied) for name,keys in fieldsets.items()}

    pair_pre=defaultdict(list)
    for base in range(12):
        for sigma in (-1,1):
            for n in range(1,6):
                delta=sigma*(n-1); pair=((base+delta)%12,(base-delta)%12)
                pair_pre[pair].append((base,sigma,n))
    pair_hist=Counter(len(v) for v in pair_pre.values())
    assert len(pair_pre)==72 and pair_hist==Counter({1:24,2:48})
    fixed_sigma={str(s):len({((b+s*(n-1))%12,(b-s*(n-1))%12)
                              for b in range(12) for n in range(1,6)})
                 for s in (-1,1)}
    assert fixed_sigma=={"-1":60,"1":60}

    metrics={
      "node":"XVAL-011-A20","status":"PASS","protocol":"MFP-v1.0",
      "scope":"finite algebra and legal four-pillar form-space; no historical transmission or new ephemeris",
      "coordinate_audit":{"M":"1-based month sequence in Z12","H":"zero-based branch index; Zi=0 ... Hai=11",
        "A12_Bazi_Mingong_G":"G=(M+H+2) mod12","P38_rotator_readout":"P=(4-M-H) mod12",
        "exact_relation":"P=(6-G) mod12","relation_checks":p38_checks,
        "correction":"A19 field label P38_G was inaccurate; G is the A12 Bazi Mingong coordinate. P38 is its fixed reflection in this coordinate contract."},
      "kernel_hierarchy":{"common_normal_form":"S=M+H mod12",
        "A12_G_only":{"image":len(base_fibers),"fiber_histogram":dict(sorted(Counter(base_fibers.values()).items()))},
        "anti_diagonal_kernel":"{(t,-t): t in Z12}","anti_diagonal_shift_checks":anti_checks,
        "A15_second_coordinate":"A=M+1-H mod12",
        "A15_pair":{"image":len(a15_fibers),"fiber_histogram":dict(sorted(Counter(a15_fibers.values()).items()))},
        "residual_kernel":"{(0,0),(6,6)} ~= C2","residual_kernel_checks":residual_checks,
        "linear_matrix":[[1,1],[1,-1]],"determinant":-2,"smith_normal_form":[1,2],"CRT_Z3_Z4":crt,
        "with_hour_stem":{"image_per_fixed_day_stem":144,"fiber_size":1,"tests":hour_tests},
        "P38_reflection_adds_independent_information":False},
      "independent_axis_separators":{"N_Y":"invariant under residual (M,H)->(M+6,H+6); cannot break C2",
        "N_D":"invariant under residual (M,H)->(M+6,H+6); cannot break C2",
        "N_M":"changes for all antipodal month pairs","N_H":"changes for all 720 antipodal hour pairs",
        "hour_stem":"g=(2*day_stem+H) mod10; differs under H->H+6",
        "black_symbol":"A16 ten-stem lookup is injective","N_M_tests":nm_tests,"N_H_tests":nh_tests,
        "N_M_bijection_tests":nm_bij,"N_H_bijection_tests":nh_bij,
        "N_Y_N_D_note":"N_Y and N_D depend on fixed year/day pillars, so they are constant along the residual M/H C2 fiber",
        "black_symbol_separator_tests":black_tests},
      "full_parameter_equivalence":{"domain":"M,H,Y in Z12; sigma in {+1,-1}; D_lunar in 1..30; N_source in 1..5",
        "observable_fields":"G_A12, YEL, BLK; P38 is redundant; B0 is a derived intermediate unless explicitly recorded",
        "sigma_independent":equiv["sigma_independent"],"legal_year_parity_sigma":equiv["legal_year_parity_sigma"],
        "normal_form":"S=M+H; B0=Y+sigma*(S-D); delta=sigma*(N-1); YEL=B0+delta; BLK=B0-delta (mod12)",
        "ordered_pair_preimages":{"pair_code_count":len(pair_pre),"preimage_histogram":dict(sorted(pair_hist.items())),
          "fixed_sigma_pair_code_count":fixed_sigma,
          "interpretation":"With known sigma, (YEL,BLK) identifies (B0,N) in the chosen numeric code. If sigma is unknown, some pairs have two (B0,sigma,N) preimages."}},
      "nayin_source_candidates":{"formal_legal_four_pillar_contexts":contexts,"candidate_decode_tests":decodes,
        "source_code_distinct_count_distribution":dict(sorted(distinct.items())),
        "natural_code_distinct_count_distribution":dict(sorted(natural_distinct.items())),
        "pairwise_equal_counts":{f"{a}-{b}":pair_eq[(a,b,True)] for a,b in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))},
        "candidate_slot_multiplicity_distribution":dict(sorted(slot_mult.items())),
        "candidate_slot_multiplicity_percent":{str(k):round(100*v/(contexts*4),4) for k,v in sorted(slot_mult.items())},
        "source_to_natural_map_for_source_codes_1_to_5":nat_map,
        "source_to_natural_affine_Z5_representation_exists":bool(affine),"source_vs_natural_offsets":offsets,
        "encoding_note":"Bijective relabeling preserves equality/collision structure but changes numeric phase offsets. This source-to-natural permutation is not affine over Z5."},
      "evidence":{"ALGEBRA_EXACT":True,"ENUMERATION_PASS":True,"historical_transmission":"NOT_TESTED",
        "source_pillar_choice":"OPEN","XVAL_015":"UNTOUCHED","remote_CI":"NOT_RUN"}}
    fiber_rows=[]
    for mode,block in equiv.items():
        for name,stats in block.items():
            for size,count in stats["fiber_histogram"].items():
                fiber_rows.append({"mode":mode,"observable_fields":name,"states":stats["states"],
                  "output_codes":stats["output_codes"],"fiber_size":size,"number_of_codes":count})
    op_rows=[
      ["A20-01","M,H","G_A12","G=M+H+2 mod12","C12xC12 -> C12","anti-diagonal kernel C12; 144->12"],
      ["A20-02","M,H","P38","P=4-M-H mod12 = 6-G_A12","C12xC12 -> C12","fixed reflection of A12 G; no new information"],
      ["A20-03","M,H","B0","B0=Y+sigma*(M-D+H)","depends on S=M+H","shares anti-diagonal kernel with A12 G"],
      ["A20-04","M,H","A15 second coordinate","A=M+1-H mod12","complementary C12 coordinate","with G image72/fiber2; residual diagonal C2"],
      ["A20-05","day stem,H","hour stem","g=(2*day_stem+H) mod10","restricted separator","distinguishes residual H vs H+6"],
      ["A20-06","year pillar,M","N_M","49-number NaYin lookup","restricted separator","M->M+6 changes NaYin in 720/720 pairs"],
      ["A20-07","day pillar,H","N_H","49-number NaYin lookup","restricted separator","H->H+6 changes NaYin in 720/720 pairs"],
      ["A20-08","year pillar","N_Y","49-number NaYin lookup","invariant under residual action","does not separate M/H antipode"],
      ["A20-09","day pillar","N_D","49-number NaYin lookup","invariant under residual action","does not separate M/H antipode"],
      ["A20-10","hour stem","black symbol","A16 ten-stem lookup","restricted separator","injective on ten stems; distinguishes antipodal H pair"]]
    return metrics,fiber_rows,op_rows

if __name__=="__main__":
    metrics,fiber_rows,op_rows=run()
    root=Path(__file__).resolve().parents[1]/"研究整理"; root.mkdir(parents=True,exist_ok=True)
    (root/"xval011_a20_metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with (root/"xval011_a20_fiber_summary.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["mode","observable_fields","states","output_codes","fiber_size","number_of_codes"])
        w.writeheader(); w.writerows(fiber_rows)
    with (root/"xval011_a20_operator_graph.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f); w.writerow(["edge_id","input","output","operator","type","identifiability_note"]); w.writerows(op_rows)
    print(json.dumps(metrics,ensure_ascii=False,indent=2))
