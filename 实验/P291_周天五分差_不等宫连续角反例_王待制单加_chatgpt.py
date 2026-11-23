#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P291 E1: textual totals vs partition sums, border counterexample and one direct Wang add.
WARNING: numerical partition is a synthetic model of source E2 rounded widths, not a proven historical ecliptic map.
"""
from fractions import Fraction
import json

def mod(x, n=12):
    return x % n

def run():
    # All integer values are 1/10000 ancient degree ("second") here.
    units=10000
    widths=[304380 if i in (0,6) else 304379 for i in range(12)]
    C_items=sum(widths)
    C_text=365*units+20*100+50
    C_yuan=365*units+25*100+75
    assert C_items==3652550 and C_text==3652050 and C_yuan==3652575
    assert C_items-C_text==500  # 5 old minutes
    assert C_yuan-C_items==25   # 25 old seconds
    boundaries=[0]
    for w in widths:
        boundaries.append(boundaries[-1]+w)
    assert boundaries[-1]==C_items
    # Integer half-second units permit an unambiguous strictly-inside boundary example.
    def palace(coord):
        coord %= (2*C_items)
        return next(i for i in range(12)
                    if boundaries[i]*2<=coord<boundaries[i+1]*2)
    theta=2*widths[0]-1
    arc=2*widths[0]
    result=(theta+arc)%(2*C_items)
    assert palace(theta)==0 and palace(result)==2
    assert (palace(theta)+1)%12==1
    assert (theta,arc,result,2*boundaries[2])==(608759,608760,1217519,1217518)
    # The four exact source mansion-degree labels are PRESENT only in P285's 120-cell secondary sheet.
    markers=[("卯","氐",1),("寅","尾",3),("丑","斗",3),("子","女",1),
             ("亥","危",12),("戌","奎",1),("酉","胃",3),("申","畢",6),
             ("未","井",8),("午","柳",3),("巳","張",14),("辰","軫",9)]
    observed={("斗",3):("丑",30),("女",1):("丑",1),
              ("張",14):("午",1),("軫",9):("巳",1)}
    counted={"found":0,"same_palace":0,"neighbor_palace":0,"unknown":0}
    order="子丑寅卯辰巳午未申酉戌亥"
    detail=[]
    for target,mansion,degree in markers:
        obs=observed.get((mansion,degree))
        if obs is None:
            counted["unknown"]+=1;status="NOT_OBSERVED_120_SECONDARY"
        else:
            counted["found"]+=1
            diff=mod(order.index(obs[0])-order.index(target))
            if diff==0:
                status="SAME_SECONDARY";counted["same_palace"]+=1
            elif diff in (1,11):
                status="NEIGHBOR_SECONDARY";counted["neighbor_palace"]+=1
            else:
                raise AssertionError((target,mansion,degree,obs))
        detail.append((target,mansion,degree,obs,status))
    assert counted=={"found":4,"same_palace":1,"neighbor_palace":3,"unknown":8}
    # Named partial held-out book example, with one directly stated planet placement and add.
    m=4 # 辰
    h=2 # 寅时
    lower=2 # 金在寅
    upper=1 # 丑加寅
    assert mod(lower+3-m)==upper
    assert mod(lower+m-3)==3 != upper
    assert mod(lower+3-h)==3 != upper
    return {
        "status":"E1_PASS",
        "old_degree": {"source_total":str(Fraction(C_text,units)),
            "summed_12_palaces":str(Fraction(C_items,units)),
            "source_deficit":str(Fraction(C_items-C_text,units)),
            "yuan_365_2575_minus_partition":str(Fraction(C_yuan-C_items,units))},
        "angular_vs_branch_negative_control":{
            "theta":str(Fraction(theta,2*units)),
            "angular_shift":str(Fraction(arc,2*units)),
            "shifted_theta":str(Fraction(result,2*units)),
            "boundary_B2":str(Fraction(boundaries[2],units)),
            "bin_before":0,"bin_after":2,"naive_one_palace_after":1},
        "twelve_boundary_markers":len(markers),
        "P285_secondary_cell_comparison":counted,
        "WangDaizhi_single_direct_add":{"M":4,"H":2,"star_earth":2,"star_upper":1,"V":1,"U_wrong":3,"hour_only":3},
        "original_print_S1":0,"independent_birth_E3":0,
        "complete_historical_body_degree_chart_E4":0,
        "cross_cultural_provenance_E5":"OPEN"
    }
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,sort_keys=True,indent=2))
