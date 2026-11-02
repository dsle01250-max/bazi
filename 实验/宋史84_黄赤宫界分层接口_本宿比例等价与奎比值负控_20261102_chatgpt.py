#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理44：宋84黄赤宫界接口的分层、等价性与奎比值必要条件负控。
标准库 Fraction；所有比值均为表内宿内宫界值反推的“必要 H/R”，
不是独立测得的同年28宿全宽，也不是12/12预测。
"""
from fractions import Fraction as F

NAMES=["危","奎","胃","毕","井","柳","张","轸","氐","尾","斗","女"]
RED_LOCAL=list(map(F,[
    "12.9616","2.1498","4.0880","8.2762","10.4644","5.1526",
    "15.0908","9.5290","1.7172","4.1554","4.8436","3.0318"
]))
YELLOW_LOCAL=list(map(F,[
    "13.4717","1.3725","4.1915","7.8204","9.4289","5.0027",
    "15.6244","9.6500","1.7451","3.8664","4.3592","2.9507"
]))
JING_SIKU=F("9.4189")
LOW, HIGH=F("0.899"),F("1.101")

def local_ratio(x_red, y_yellow):
    """Song84: y_local = x_local * H_i/R_i; invert to required slope."""
    return y_yellow/x_red

def map_by_full_widths(red_widths, yellow_widths, host_i, x_local):
    """Accumulate prior yellow widths, then scale local red offset."""
    return sum(yellow_widths[:host_i],F(0)) + x_local*yellow_widths[host_i]/red_widths[host_i]

def map_by_local_ratio(red_widths, yellow_widths, host_i, x_local):
    """Same mapping, written as prefix + local Song84 proportion."""
    prefix_y=sum(yellow_widths[:host_i],F(0))
    return prefix_y + x_local*(yellow_widths[host_i]/red_widths[host_i])

def main():
    # Algebraic equivalence of the two correct computation orders.
    R=list(map(F,["10","20","30","15"]))
    H=list(map(F,["11","18","31","16"]))
    for i in range(len(R)):
        x=R[i]*F(2,5)
        a=map_by_full_widths(R,H,i,x)
        b=map_by_local_ratio(R,H,i,x)
        assert a==b
    # A single global circumference ratio is a different, unsupported map.
    i,x=1,F(5)
    correct=map_by_full_widths(R,H,i,x)
    global_scale=sum(H,F(0))/sum(R,F(0))
    wrong=(sum(R[:i],F(0))+x)*global_scale
    assert correct!=wrong

    rows=[]
    for n,x,y in zip(NAMES,RED_LOCAL,YELLOW_LOCAL):
        ratio=local_ratio(x,y)
        rows.append((n,ratio))
    assert len(rows)==12
    ratios=dict(rows)
    assert ratios["奎"]==F(4575,7166)
    assert ratios["奎"]<LOW
    assert all(LOW<=v<=HIGH for n,v in rows if n!="奎")
    # 张赤宫缺行，15.0908 is conditional Li Rui/model reconstruction.
    assert ratios["张"]==F("15.6244")/F("15.0908")
    # Two transcribed values for Yellow Jing both pass the broad necessary bound.
    jing_ordinary=F("9.4289")/F("10.4644")
    jing_siku=JING_SIKU/F("10.4644")
    assert LOW<=jing_ordinary<=HIGH and LOW<=jing_siku<=HIGH
    #柳 alternate 5.0024 also remains inside the bound.
    liu_alt=F("5.0024")/F("5.1526")
    assert LOW<=liu_alt<=HIGH

    print("Piecewise full-width accumulation == local mansion-ratio conversion: PASS")
    print("Single global circumference scaling is not equivalent: PASS")
    for n,v in rows:
        print(f"{n}\t{float(v):.9f}\t{'OUTLIER' if not LOW<=v<=HIGH else 'within'}")
    print("Jing ordinary / Siku implied ratios:",
          f"{float(jing_ordinary):.9f}",f"{float(jing_siku):.9f}")
    print("Liu alternate implied ratio:",f"{float(liu_alt):.9f}")
    print("conditional 101-formula derivative band:",float(LOW),float(HIGH))
    print("non-Kui rows within bound: 11/11 (10 red entries printed + conditional Zhang reconstruction)")
    print("Kui ratio:",float(ratios["奎"]),"below lower bound by",float(LOW-ratios["奎"]))
    print("PASS: necessary-condition audit only; no same-year H_i/R_i input, no 12/12 claim.")

if __name__=="__main__":
    main()
