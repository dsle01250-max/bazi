#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A29 exact phase-feature dependency and clock-cycle audit."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import acos, cos, degrees, gcd, log2, radians, sin
import argparse, csv, json
from pathlib import Path

GRID=1080
CHALDEAN_ORDER=("Saturn","Jupiter","Mars","Sun","Venus","Mercury","Moon")

def integrate_z_density(left,right):
    total=Fraction(0)
    a,b=max(left,Fraction(-36)),min(right,Fraction(0))
    if b>a: total+=(b*b-a*a)/4+18*(b-a)
    a,b=max(left,Fraction(0)),min(right,Fraction(44))
    if b>a: total+=18*(b-a)
    a,b=max(left,Fraction(44)),min(right,Fraction(80))
    if b>a: total+=40*(b-a)-(b*b-a*a)/4
    return total

def continuous_triple_area_pattern(tithi_index):
    base=-36*tithi_index
    first=(base-36)//40-1
    last=(base+80)//40+2
    areas=[]
    for y in range(first,last+1):
        area=integrate_z_density(Fraction(40*y-base),Fraction(40*(y+1)-base))
        if area>0: areas.append(area)
    return tuple(sorted(areas))

def pair_summary(counter,expected_pairs,expected_fiber):
    vals=list(counter.values())
    return {"observed_pairs":len(counter),"expected_pairs":expected_pairs,
            "fiber_min":min(vals),"fiber_max":max(vals),
            "uniform":len(set(vals))==1,"fiber_value":vals[0] if len(set(vals))==1 else None,
            "expected_fiber":expected_fiber}

def phase_grid_audit(n=GRID):
    pc={k:Counter() for k in ("N_T","N_Y","T_Y","N_K","K_Y","T_K")}
    triples=Counter(); grouped=defaultdict(Counter); image=set()
    for sun in range(n):
        for moon in range(n):
            d=(moon-sun)%n; u=(moon+sun)%n
            image.add((d,u))
            N=moon//40; T=d//36; Y=u//40; K=d//18
            pc["N_T"][(N,T)]+=1; pc["N_Y"][(N,Y)]+=1; pc["T_Y"][(T,Y)]+=1
            pc["N_K"][(N,K)]+=1; pc["K_Y"][(K,Y)]+=1; pc["T_K"][(T,K)]+=1
            triples[(N,T,Y)]+=1; grouped[(N,T)][Y]+=1
    expected={"N_T":(810,1440),"N_Y":(729,1600),"T_Y":(810,1440),
              "N_K":(1620,720),"K_Y":(1620,720),"T_K":(60,n*18)}
    pair={k:pair_summary(v,*expected[k]) for k,v in pc.items()}
    nt_rows=[]; patterns=Counter(); yhist=Counter()
    for (N,T),yc in sorted(grouped.items()):
        pat=tuple(sorted(yc.values())); patterns[pat]+=1; yhist[len(yc)]+=1
        if tuple(Fraction(x) for x in pat)!=continuous_triple_area_pattern(T):
            raise AssertionError("grid/continuous area mismatch")
        nt_rows.append({"nakshatra_index":N,"tithi_index":T,"yoga_count":len(yc),
                        "yoga_indices":";".join(map(str,sorted(yc))),
                        "area_pattern_units2":";".join(map(str,pat))})
    triple_rows=[{"nakshatra_index":a,"tithi_index":b,"yoga_index":c,"area_units_squared":v}
                 for (a,b,c),v in sorted(triples.items())]
    ah=Counter(triples.values()); total=n*n
    hj=-sum((v/total)*log2(v/total)*mult for v,mult in ah.items())
    hn,ht,hy=log2(27),log2(30),log2(27)
    k=gcd(2,n)
    if len(image)!=n*n//k: raise AssertionError("phase image/kernel mismatch")
    phase={
      "grid_modulus":n,"grid_unit_degrees":"1/3","domain_states":n*n,
      "phase_pair_map":{"outputs":["D=m-s","U=m+s"],"matrix":[[-1,1],[1,1]],
        "determinant":-2,"smith_normal_form":[1,2],"kernel_size":k,
        "image_states":len(image),"fiber_size_on_image":k,
        "image_condition":"D and U have the same parity"},
      "pairwise_quantizer_audit":pair,
      "NTY_triple":{"cartesian_combinations":21870,"observed_combinations":len(triples),
        "support_fraction":"19/135","NT_pairs_with_3_Y":yhist[3],"NT_pairs_with_4_Y":yhist[4],
        "three_yoga_tithi_indices":[j for j in range(30) if len(continuous_triple_area_pattern(j))==3],
        "area_min_units2":min(triples.values()),"area_max_units2":max(triples.values()),
        "area_histogram":{str(a):b for a,b in sorted(ah.items())},
        "NT_pair_area_patterns":{str(list(a)):b for a,b in sorted(patterns.items())},
        "entropy_bits":{"H_N":hn,"H_T":ht,"H_Y":hy,"H_NTY":hj,
          "I_N_T":0.0,"I_N_Y":0.0,"I_T_Y":0.0,"total_correlation":hn+ht+hy-hj}},
      "tithi_karana_refinement":{"tithi_bins":30,"karana_slots":60,
        "relation":"T=floor(K/2)","karana_slots_per_tithi":2,
        "observed_T_K_pairs":len(pc["T_K"]),"all_cartesian_T_K_pairs":1800}}
    return phase,nt_rows,triple_rows

def yoga_nakshatra_offset_audit():
    rows=[]
    for r in range(40):
        ov=Counter(); aa={i:set() for i in range(27)}; bb={i:set() for i in range(27)}
        for x in range(GRID):
            a=x//40; b=((x+r)%GRID)//40
            ov[(a,b)]+=1; aa[a].add(b); bb[b].add(a)
        graph={("A",i):[("B",j) for j in aa[i]] for i in range(27)}
        graph.update({("B",j):[("A",i) for i in bb[j]] for j in range(27)})
        seen=set(); comps=0
        for node in graph:
            if node in seen: continue
            comps+=1; stack=[node]; seen.add(node)
            while stack:
                cur=stack.pop()
                for nxt in graph[cur]:
                    if nxt not in seen: seen.add(nxt); stack.append(nxt)
        rows.append({"solar_offset_units_mod_40":r,"common_refinement_cells":len(ov),
          "connected_components":comps,
          "edge_weight_histogram_units":{str(k):v for k,v in sorted(Counter(ov.values()).items())},
          "degree_A_histogram":{str(k):v for k,v in sorted(Counter(len(x) for x in aa.values()).items())},
          "degree_B_histogram":{str(k):v for k,v in sorted(Counter(len(x) for x in bb.values()).items())}})
    return rows

def hour_pillar_crt_inverse(stem,branch):
    if (stem-branch)%2: raise ValueError("stem/branch parity mismatch")
    return (stem+10*(((stem-branch)//2)%6))%60

def clock_cycle_audit():
    pillars={(t%10,t%12) for t in range(60)}
    assert len(pillars)==60 and all(a%2==b%2 for a,b in pillars)
    assert all(hour_pillar_crt_inverse(a,b)<60 for a,b in pillars)
    five=Counter()
    for d in range(10):
        for b in range(12): five[((2*d+b)%10,b)]+=1
    assert len(five)==60 and set(five.values())=={2}
    rows=[]; joint=set()
    for t in range(420):
        p=(2*t)%7; joint.add((t%10,t%12,p))
        rows.append({"two_hour_slot":t,"hour_stem_index":t%10,"hour_branch_index":t%12,
                     "planetary_hour_lord_index":p,"planetary_hour_lord":CHALDEAN_ORDER[p]})
    bp={(t%12,(2*t)%7) for t in range(84)}
    wd=[(24*d)%7 for d in range(7)]
    assert wd==[(3*d)%7 for d in range(7)] and len(joint)==420 and len(bp)==84
    return {"chaldean_order":list(CHALDEAN_ORDER),"weekday_lord_indices_from_saturn_day":wd,
      "weekday_lords":[CHALDEAN_ORDER[i] for i in wd],"weekday_step_mod_7":3,
      "chinese_hour_pillar_CRT":{"period_two_hour_slots":60,"period_hours":120,"period_days":5,
        "valid_pairs":60,"ambient_product_pairs":120,"validity":"stem ≡ branch (mod 2)",
        "inverse":"t=stem+10*(((stem-branch)/2) mod 6) mod 60",
        "five_rat_rule":"hour_stem=(2*day_stem+branch) mod 10",
        "five_rat_input_states":120,"five_rat_output_states":60,"five_rat_fiber_size":2},
      "planetary_hour_x_hour_pillar":{"sampled_two_hour_slots":420,"elapsed_hours":840,
        "elapsed_days":35,"chinese_hour_pillar_states":60,"planetary_hour_lord_states":7,
        "product_states":420,"observed_joint_states":len(joint),"bijection":True,
        "planet_index_at_slot_start":"(2*t) mod 7","crt_reason":"gcd(60,7)=1; 2 invertible mod 7",
        "scope":"synchronized equal-hour baseline only"},
      "branch_x_planetary_hour":{"sampled_two_hour_slots":84,"observed_joint_states":len(bp),
        "expected_joint_states":84,"elapsed_hours":168,"elapsed_days":7}},rows

def daylight_geometry(phi_deg,dec_deg,h0_deg=0.0):
    phi,dec,h0=map(radians,(phi_deg,dec_deg,h0_deg)); den=cos(phi)*cos(dec)
    if abs(den)<1e-12: raise ValueError("polar limit requires separate treatment")
    x=(sin(h0)-sin(phi)*sin(dec))/den
    if x<=-1: return {"day_length_hours":24.0,"status":"POLAR_DAY"}
    if x>=1: return {"day_length_hours":0.0,"status":"POLAR_NIGHT"}
    H0=degrees(acos(x)); day=2*H0/15
    return {"day_length_hours":day,"night_length_hours":24-day,
      "day_temporal_hour_minutes":day*5,"night_temporal_hour_minutes":(24-day)*5,"status":"NORMAL"}

def build_metrics():
    phase,nt,triple=phase_grid_audit()
    offsets=yoga_nakshatra_offset_audit()
    clock,clock_rows=clock_cycle_audit()
    temporal=[
      {"latitude_deg":40.0,"solar_declination_deg":0.0,"season":"equinox",**daylight_geometry(40,0)},
      {"latitude_deg":40.0,"solar_declination_deg":23.44,"season":"summer_solstice",**daylight_geometry(40,23.44)},
      {"latitude_deg":40.0,"solar_declination_deg":-23.44,"season":"winter_solstice",**daylight_geometry(40,-23.44)}]
    metrics={"node":"XVAL-011-A29","date":"2026-12-16","method":"MFP-v2.1",
      "phase":phase,"yoga_nakshatra_offset_sweep":offsets,"clock_cycle":clock,
      "temporal_hour_geometry":temporal}
    return metrics,nt,triple,offsets,clock_rows

def assert_metrics(metrics,nt,triple,offsets,clock_rows):
    p=metrics["phase"]; assert p["domain_states"]==1080*1080
    assert p["phase_pair_map"]["image_states"]==583200 and p["phase_pair_map"]["kernel_size"]==2
    q=p["pairwise_quantizer_audit"]
    for name,count,fiber in [("N_T",810,1440),("N_Y",729,1600),("T_Y",810,1440),("N_K",1620,720),("K_Y",1620,720)]:
        assert q[name]["observed_pairs"]==count and q[name]["fiber_value"]==fiber
    assert q["T_K"]["observed_pairs"]==60 and q["T_K"]["fiber_value"]==19440
    n=p["NTY_triple"]; assert n["observed_combinations"]==3078 and n["support_fraction"]=="19/135"
    assert n["NT_pairs_with_3_Y"]==162 and n["NT_pairs_with_4_Y"]==648
    assert abs(n["entropy_bits"]["total_correlation"]-3.254678025059638)<1e-10
    assert len(nt)==810 and len(triple)==3078
    assert offsets[0]["common_refinement_cells"]==27 and offsets[0]["connected_components"]==27
    assert offsets[1]["common_refinement_cells"]==54 and offsets[1]["connected_components"]==1
    assert offsets[20]["edge_weight_histogram_units"]=={"20":54}
    assert metrics["clock_cycle"]["planetary_hour_x_hour_pillar"]["observed_joint_states"]==420
    assert len(clock_rows)==420
    assert abs(metrics["temporal_hour_geometry"][1]["day_temporal_hour_minutes"]-74.22276931416279)<1e-9
    return {"status":"PASS","phase_states":p["domain_states"],"phase_pair_image":583200,
      "NTY_triples":3078,"offset_classes":len(offsets),"clock_product_states":len(clock_rows)}

def write_csv(path,rows,fields):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n"); w.writeheader(); w.writerows(rows)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--out-dir",default=None); args=ap.parse_args()
    metrics,nt,triple,offsets,clock=build_metrics()
    metrics["test_result"]=assert_metrics(metrics,nt,triple,offsets,clock)
    if args.out_dir:
        out=Path(args.out_dir); out.mkdir(parents=True,exist_ok=True)
        (out/"xval011_a29_metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        pairs=[{"pair":k,**v} for k,v in metrics["phase"]["pairwise_quantizer_audit"].items()]
        write_csv(out/"xval011_a29_phase_pair_counts.csv",pairs,
          ["pair","observed_pairs","expected_pairs","fiber_min","fiber_max","uniform","fiber_value","expected_fiber"])
        write_csv(out/"xval011_a29_nt_y_support.csv",nt,
          ["nakshatra_index","tithi_index","yoga_count","yoga_indices","area_pattern_units2"])
        write_csv(out/"xval011_a29_triple_area.csv",triple,
          ["nakshatra_index","tithi_index","yoga_index","area_units_squared"])
        offset_rows=[{k:(json.dumps(v,sort_keys=True) if isinstance(v,dict) else v) for k,v in r.items()} for r in offsets]
        write_csv(out/"xval011_a29_yoga_nakshatra_offset.csv",offset_rows,
          ["solar_offset_units_mod_40","common_refinement_cells","connected_components","edge_weight_histogram_units","degree_A_histogram","degree_B_histogram"])
        write_csv(out/"xval011_a29_clock_product.csv",clock,
          ["two_hour_slot","hour_stem_index","hour_branch_index","planetary_hour_lord_index","planetary_hour_lord"])
    print(json.dumps(metrics,ensure_ascii=False,indent=2))

if __name__=="__main__": main()
