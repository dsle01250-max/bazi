#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A22: CRT decomposition of Jiazi, Five Tiger/Rat phase transport,
NaYin branch shear, and full Four-Pillar observability.
Python standard library only. No ephemeris or historical-transmission claims.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import csv, json, os

NY_SOURCE=(4,2,3,5,4,2,1,5,4,3,1,5,2,3,1,4,2,3,5,4,2,1,5,4,3,1,5,2,3,1)
SOURCE_TO_NATURAL={1:2,2:4,3:3,4:0,5:1}

def crt60(b,p):
    return (b+12*((3*(p-b))%5))%60
def pillar_index(s,b):
    return crt60(b,s%5)
def stem(i): return i%10
def branch(i): return i%12
def phase5(i): return i%5
def ny_source(i): return NY_SOURCE[(i%60)//2]
def ny_nat(i): return SOURCE_TO_NATURAL[ny_source(i)]
def month_pillar(y,mb):
    return pillar_index((2*stem(y)+mb)%10,mb)
def hour_pillar(d,h):
    return pillar_index((2*stem(d)+h)%10,h)
def five_tiger_phase(y,mb):
    return ((stem(month_pillar(y,mb))-mb)%10)//2
def five_rat_phase(d,h):
    return ((stem(hour_pillar(d,h))-h)%10)//2
def cycles(f,n):
    seen=set(); out=[]
    for x in range(n):
        if x in seen: continue
        y=x; size=0
        while y not in seen:
            seen.add(y); size+=1; y=f(y)
        out.append(size)
    return tuple(sorted(out))
def split24(k):
    return (k//2+1,k%2)  # set coordinates, not a group isomorphism

def run():
    crt_checks=0
    for i in range(60):
        b,p=i%12,i%5
        assert crt60(b,p)==i
        assert crt60(b,p)%12==b and crt60(b,p)%5==p
        crt_checks+=1
    for a,b in product(range(60),repeat=2):
        assert (a+b)%60%12==(a%12+b%12)%12
        assert (a+b)%60%5==(a%5+b%5)%5

    beta=[]
    for b in range(12):
        offsets={(ny_nat(crt60(b,p))-p)%5 for p in range(5)}
        assert len(offsets)==1
        beta.append(offsets.pop())
    assert beta==[0,4,2,1,4,3,0,4,2,1,4,3]
    assert all(beta[b]==beta[b%6] for b in range(12))
    shear_checks=0; branch_nayin_pairs=set()
    for i in range(60):
        b,p=branch(i),phase5(i); n=ny_nat(i)
        assert n==(p+beta[b])%5
        assert crt60(b,(n-beta[b])%5)==i
        branch_nayin_pairs.add((b,n)); shear_checks+=1
    assert len(branch_nayin_pairs)==60
    beta_hom=all(beta[(a+b)%12]==(beta[a]+beta[b])%5
                 for a,b in product(range(12),repeat=2))
    assert not beta_hom

    ft=fr=0; ft_cycles=set(); fr_cycles=set()
    for y in range(60):
        y5=phase5(y); yb=branch(y); nyy=ny_nat(y)
        for mb in range(12):
            mi=month_pillar(y,mb); ms=stem(mi)
            assert five_tiger_phase(y,mb)==y5
            assert phase5(mi)==(2*y5+mb)%5
            assert ny_nat(mi)==(2*y5+mb+beta[mb])%5
            assert ny_nat(mi)==(2*nyy+mb+beta[mb]-2*beta[yb])%5
            assert crt60(yb,((ms-mb)%10)//2)==y
            ft+=1
            c=(mb+beta[mb])%5
            ft_cycles.add(cycles(lambda p,c=c:(2*p+c)%5,5))
    for d in range(60):
        d5=phase5(d); db=branch(d); nyd=ny_nat(d)
        for h in range(12):
            hi=hour_pillar(d,h); hs=stem(hi)
            assert five_rat_phase(d,h)==d5
            assert phase5(hi)==(2*d5+h)%5
            assert ny_nat(hi)==(2*d5+h+beta[h])%5
            assert ny_nat(hi)==(2*nyd+h+beta[h]-2*beta[db])%5
            assert crt60(db,((hs-h)%10)//2)==d
            fr+=1
            c=(h+beta[h])%5
            fr_cycles.add(cycles(lambda p,c=c:(2*p+c)%5,5))
    assert ft==fr==720 and ft_cycles==fr_cycles=={(1,4)}

    month_hour=Counter(); ybranch_month=Counter(); dbranch_hour=Counter()
    states=0
    for y,d,M,h in product(range(60),range(60),range(1,13),range(12)):
        mb=(M+1)%12; mi=month_pillar(y,mb); hi=hour_pillar(d,h)
        month_hour[(mi,hi)]+=1
        ybranch_month[(branch(y),mi)]+=1
        dbranch_hour[(branch(d),hi)]+=1
        states+=1
    assert states==518400
    assert len(month_hour)==3600 and set(month_hour.values())=={144}
    assert len(ybranch_month)==len(dbranch_hour)==720
    ym={(branch(y),month_pillar(y,mb)) for y in range(60) for mb in range(12)}
    dh={(branch(d),hour_pillar(d,h)) for d in range(60) for h in range(12)}
    assert len(ym)==len(dh)==720

    full=24*12*60*60
    reduced_checks=q_checks=b_checks=nayin_pair_checks=0
    for y,d,M,h in product(range(60),range(60),range(1,13),range(12)):
        mb=(M+1)%12; mi=month_pillar(y,mb); hi=hour_pillar(d,h)
        y5=((stem(mi)-branch(mi))%10)//2
        d5=((stem(hi)-branch(hi))%10)//2
        Mrec=((branch(mi)-2)%12)+1; Hrec=branch(hi)
        assert (crt60(branch(y),y5),crt60(branch(d),d5),Mrec,Hrec)==(y,d,M,h)
        reduced_checks+=1
        G=(M+h+2)%12; J=(1-M)%12
        nvec=(ny_nat(y),ny_nat(mi),ny_nat(d),ny_nat(hi))
        pair=[]
        for q in (0,1):
            k=2*(M-1)+q
            assert split24(k)==(M,q)
            Q=(1-M-q)%12; B=(6-G-q)%12
            qQ=(1-Mrec-Q)%12
            qB=(6-(Mrec+Hrec+2)%12-B)%12
            assert qQ==q and qB==q
            pair.append((J,Q,B,nvec))
            q_checks+=1; b_checks+=1
        assert pair[0][0]==pair[1][0]
        assert pair[0][1]!=pair[1][1] and pair[0][2]!=pair[1][2]
        assert pair[0][3]==pair[1][3]
        nayin_pair_checks+=1
    assert reduced_checks==518400 and q_checks==b_checks==full

    c24_a,c24_b=1,1
    Ma,qa=split24(c24_a); Mb,qb=split24(c24_b)
    Mc,qc=split24((c24_a+c24_b)%24)
    pair_sum=(((Ma-1)+(Mb-1))%12,(qa+qb)%2)
    assert pair_sum!=(Mc-1,qc)

    core_checks=0
    for k,h in product(range(24),range(12)):
        M,q=split24(k); G=(M+h+2)%12; J=(1-M)%12
        Q=(1-M-q)%12; B=(6-G-q)%12
        assert (1-M-Q)%12==q and (6-G-B)%12==q
        assert B==(6-G-J+Q)%12
        core_checks+=1

    residual=0; dnM=Counter(); dnH=Counter(); dmS=Counter(); dhS=Counter()
    for y,d,M,h in product(range(60),range(60),range(1,13),range(12)):
        M2=(M+5)%12+1; h2=(h+6)%12
        mb=(M+1)%12; mb2=(M2+1)%12
        ms=(2*stem(y)+mb)%10; ms2=(2*stem(y)+mb2)%10
        hs=(2*stem(d)+h)%10; hs2=(2*stem(d)+h2)%10
        tauY=((ms-mb)%10)//2; tauY2=((ms2-mb2)%10)//2
        tauD=((hs-h)%10)//2; tauD2=((hs2-h2)%10)//2
        nM=ny_nat(month_pillar(y,mb)); nM2=ny_nat(month_pillar(y,mb2))
        nH=ny_nat(hour_pillar(d,h)); nH2=ny_nat(hour_pillar(d,h2))
        G=(M+h+2)%12; G2=(M2+h2+2)%12
        A=(M+1-h)%12; A2=(M2+1-h2)%12
        assert G==G2 and A==A2
        assert tauY==tauY2==phase5(y) and tauD==tauD2==phase5(d)
        assert ms!=ms2 and hs!=hs2 and nM!=nM2 and nH!=nH2
        dnM[(nM2-nM)%5]+=1; dnH[(nH2-nH)%5]+=1
        dmS[(ms2-ms)%10]+=1; dhS[(hs2-hs)%10]+=1
        residual+=1
    assert residual==518400
    assert dnM==dnH==Counter({1:259200,4:259200})
    assert dmS==dhS==Counter({6:259200,4:259200})

    src_map=[SOURCE_TO_NATURAL[s] for s in range(1,6)]
    affine=[(a,b) for a in range(1,5) for b in range(5)
            if [((a*x+b)%5) for x in range(5)]==src_map]
    assert not affine
    return {
      "node":"XVAL-011-A22","status":"PASS","protocol":"MFP-v1.0",
      "scope":"finite typed algebra; no new ephemeris and no historical-source search",
      "typed_state_space":{"core":"C24_solar x C12_hour x C60_year x C60_day","cardinality":full,
        "decomposition":"C24 set coordinates (M_solar 1..12,q in C2); each C60 anchor ~= C12 x C5 by CRT",
        "warning":"C24 -> (C12,C2) is a set split, not a group isomorphism","year_day_C5_type":"stem residue mod5, not NaYin element code"},
      "crt_C60":{"map":"i -> (i mod12,i mod5)","inverse":"i=b+12*(3*(p-b) mod5) mod60",
        "checks":crt_checks,"group_isomorphism":True,"gcd_12_5":1,
        "NaYin_source_to_natural":[2,4,3,0,1],"source_to_natural_affine_Z5":False,
        "natural_element_distribution":dict(sorted(Counter(ny_nat(i) for i in range(60)).items()))},
      "nayin_branch_shear":{"formula":"N_nat(i)=(i mod5+beta(i mod12)) mod5",
        "beta_by_branch":beta,"beta_period":6,"all_60_pillars_checked":shear_checks,
        "branch_plus_natural_NaYin_is_bijection":len(branch_nayin_pairs)==60,
        "shear_is_group_homomorphism":beta_hom,
        "interpretation":"Natural NaYin C5 is a branch-conditioned set shear of CRT stem phase; source labels remain a non-affine relabeling."},
      "five_tiger":{"formula":"month_stem=2*year_stem+month_branch mod10",
        "phase":"((month_stem-month_branch) mod10)/2=year_pillar_index mod5",
        "month_pillar_C5":"month_pillar_index mod5=2*Y5+month_branch mod5",
        "nayin_month":"N_M_nat=2*Y5+month_branch+beta(month_branch) mod5",
        "checks":ft,"fixed_branch_affine_cycle_type":"1+4; p->2p+c has order4"},
      "five_rat":{"formula":"hour_stem=2*day_stem+hour_branch mod10",
        "phase":"((hour_stem-hour_branch) mod10)/2=day_pillar_index mod5",
        "hour_pillar_C5":"hour_pillar_index mod5=2*D5+hour_branch mod5",
        "nayin_hour":"N_H_nat=2*D5+hour_branch+beta(hour_branch) mod5",
        "checks":fr,"fixed_branch_affine_cycle_type":"1+4; p->2p+c has order4"},
      "nayin_cross_pillar_relations":{
        "month":"N_M=2*N_Y+month_branch+beta(month_branch)-2*beta(year_branch) mod5",
        "hour":"N_H=2*N_D+hour_branch+beta(hour_branch)-2*beta(day_branch) mod5",
        "year_month_checks":ft,"day_hour_checks":fr},
      "pillar_fibers":{"formal_four_pillar_states":states,"month_hour_pair_image":len(month_hour),
        "month_hour_pair_fiber_histogram":dict(sorted(Counter(month_hour.values()).items())),
        "year_branch_plus_month_pillar":{"domain":720,"image":len(ym),"fiber":1},
        "day_branch_plus_hour_pillar":{"domain":720,"image":len(dh),"fiber":1},
        "reduced_four_field_encoding":{"fields":["year_branch:C12","month_pillar:C60","day_branch:C12","hour_pillar:C60"],
          "domain":518400,"image":518400,"fiber":1,"inverse_checks":reduced_checks,
          "minimum_field_count_lower_bound":4,"lower_bound_reason":"Any three registers of cardinality at most60 encode at most216000 states."}},
      "four_pillar_phase_loss":{"domain":"C24 x C12 x C60 x C60","states":full,
        "four_pillar_image":518400,"fiber":2,"lost_register":"q=k mod2, the 15-degree solar half-bin",
        "restorers":["Q=1-M-q mod12","B=6-G-q mod12"],
        "non_restorers":["J","G","N_Y","N_M","N_D","N_H"],
        "Q_inverse_checks":q_checks,"B_inverse_checks":b_checks,"NaYin_q_pair_invariance_checks":nayin_pair_checks},
      "residual_C2_ablation":{"fixed_year_day_contexts":3600,"M_H_states_per_context":144,
        "directed_state_checks":residual,"unique_unordered_pairs":residual//2,
        "G_and_A15_invariant":True,"FiveTiger_phase_invariant":True,"FiveRat_phase_invariant":True,
        "raw_month_hour_stems_change":True,"NaYin_NM_NH_change":True,"NY_ND_invariant":True,
        "natural_NM_delta_mod5":dict(dnM),"natural_NH_delta_mod5":dict(dnH),
        "month_hour_stem_delta_mod10":dict(dmS),
        "interpretation":"Extracted Five Rat phase is fixed D5; raw hour stem and N_H are mixed branch-anchor readouts that separate the local quotient."},
      "c24_warning":{"set_split":"k=2*(M-1)+q","group_product_isomorphism":False,
        "counterexample_addends":[c24_a,c24_b],"coordinate_sum_in_C12xC2":pair_sum,
        "actual_sum_coordinates":[Mc-1,qc],"reason":"C24 has an element of order24; C12 x C2 has exponent12."},
      "evidence":{"algebra":"ALGEBRA_EXACT","enumeration":"PASS","ephemeris":"NOT_RUN",
        "historical_transmission":"NOT_TESTED_BY_DESIGN","XVAL_015":"UNTOUCHED","remote_CI":"NOT_RUN"}
    }

if __name__=="__main__":
    metrics=run()
    out=Path(os.environ.get("XVAL_OUTPUT_DIR",Path(__file__).resolve().parents[1]/"研究整理"))
    out.mkdir(parents=True,exist_ok=True)
    (out/"xval011_a22_metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with (out/"xval011_a22_pillar_crt_nayin.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["pillar_index","stem_index","branch_index","CRT_phase_C5","NaYin_source_code","NaYin_natural_C5","beta_branch"])
        for i in range(60):
            w.writerow([i,stem(i),branch(i),phase5(i),ny_source(i),ny_nat(i),metrics["nayin_branch_shear"]["beta_by_branch"][branch(i)]])
    with (out/"xval011_a22_fiber_summary.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["mapping","domain_states","image_states","fiber_size","interpretation"])
        w.writerows([
          ["(Y60,D60,M,H)->(M60,H60)",518400,3600,144,"year/day branch coordinates lost"],
          ["(Y_branch,M60)->(Y60,M_branch)",720,720,1,"Five Tiger cross-pillar recovery"],
          ["(D_branch,H60)->(D60,H_branch)",720,720,1,"Five Rat cross-pillar recovery"],
          ["(k,H,Y60,D60)->four pillars",1036800,518400,2,"q half-bin omitted"],
          ["four pillars + Q",1036800,1036800,1,"restores q"],
          ["four pillars + B",1036800,1036800,1,"restores q"],
          ["four pillars + J",1036800,518400,2,"J is determined by month branch"],
          ["four pillars + all four NaYin",1036800,518400,2,"NaYin fields are pillar-derived"]
        ])
    with (out/"xval011_a22_typed_operator_graph.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["edge","typed_input","output","normal_form","domain","image","fiber","note"])
        w.writerows([
          ["A22-01","i:C60","(branch:C12,stem_phase:C5)","(i mod12,i mod5)",60,60,1,"CRT group isomorphism"],
          ["A22-02","(branch:C12,stem_phase:C5)","NaYin_nat:C5","p+beta(branch) mod5",60,60,1,"branch-conditioned set shear"],
          ["A22-03","(Y60,M_branch:C12)","month_pillar:C60","month_stem=2*Y_stem+M_branch mod10",720,60,12,"month pillar alone loses year branch"],
          ["A22-04","(Y_branch:C12,month_pillar:C60)","Y60 x M_branch","tauY=(month_stem-M_branch)/2; CRT",720,720,1,"Five Tiger phase recovers year C5"],
          ["A22-05","(D60,H_branch:C12)","hour_pillar:C60","hour_stem=2*D_stem+H_branch mod10",720,60,12,"hour pillar alone loses day branch"],
          ["A22-06","(D_branch:C12,hour_pillar:C60)","D60 x H_branch","tauD=(hour_stem-H_branch)/2; CRT",720,720,1,"Five Rat phase recovers day C5"],
          ["A22-07","(Y5:C5,M_branch:C12)","M_pillar_C5:C5","2*Y5+M_branch mod5",60,60,1,"affine phase transport multiplier2"],
          ["A22-08","(D5:C5,H_branch:C12)","H_pillar_C5:C5","2*D5+H_branch mod5",60,60,1,"affine phase transport multiplier2"],
          ["A22-09","(k:C24,H:C12,Y60,D60)","four_pillars","M/H/Y/D pillars; q omitted",1036800,518400,2,"exact two-sheeted phase loss"],
          ["A22-10","four_pillars + Q:C12","(k,H,Y60,D60)","q=(1-M-Q) mod12",1036800,1036800,1,"minimal half-bin restoration"],
          ["A22-11","four_pillars + B:C12","(k,H,Y60,D60)","q=(6-G-B) mod12",1036800,1036800,1,"alternative half-bin restoration"],
          ["A22-12","(Y5,year_branch,M_branch)","N_M_nat:C5","2*Y5+M_branch+beta(M_branch)",720,720,1,"NaYin natural coordinate transports year phase"],
          ["A22-13","(D5,day_branch,H_branch)","N_H_nat:C5","2*D5+H_branch+beta(H_branch)",720,720,1,"NaYin natural coordinate transports day phase"]
        ])
