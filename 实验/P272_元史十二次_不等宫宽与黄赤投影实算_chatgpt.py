#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P272 E1: Yuan shi 54 28 Huangdao mansion widths -> 12 cis boundaries.
Historical source: https://zh.wikisource.org/wiki/元史/卷054
Units: ancient 365.25 degrees per circumference, 100 fen per degree;
point fractions in centesimal du/fen/miao, NOT modern arcminutes.
Electronic S2 transcription, original facsimile S1 unverified.
The two-parameter RA projection fit is a MODEL, not historical attribution.
"""
import csv, math
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
NAMES=list('角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫')
WIDTHS=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,
        9.00,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,0.05,
        10.28,31.03,2.11,13.00,6.31,17.79,20.09,18.75]
# Ascending through the sky: the 12 sector start positions from 元史/卷054.
STARTS=[('娵訾','危',12.6491),('降婁','奎',1.7363),
        ('大梁','胃',3.7456),('實沈','畢',6.8805),
        ('鶉首','井',8.3494),('鶉火','柳',3.8680),
        ('鶉尾','張',15.2606),('壽星','軫',10.0797),
        ('大火','氐',1.1452),('析木','尾',3.0115),
        ('星紀','斗',3.7685),('玄枵','女',2.0638)]
# Alternate electronic recensions have 張十五度三十六分六秒 and 女二度六分二十八秒.
assert len(NAMES)==len(WIDTHS)==28
assert abs(sum(WIDTHS)-365.25)<1e-10
def old_spans(starts=STARTS):
    cum={}
    s=0.
    for name,w in zip(NAMES,WIDTHS):
        cum[name]=s;s+=w
    pts=[(label,(cum[name]+p)%365.25,name,p) for label,name,p in starts]
    assert all(pts[(i+1)%12][1] != pts[i][1] for i in range(12))
    return pts,[(pts[(i+1)%12][1]-pts[i][1])%365.25 for i in range(12)]
def lon_from_ra(ra,obliquity):
    r=math.radians(ra);e=math.radians(obliquity)
    return math.degrees(math.atan2(math.sin(r)/math.cos(e),math.cos(r)))%360
def ra_proj(a,e):
    p=[lon_from_ra(a+i*30,e) for i in range(13)]
    return np.array([(p[i+1]-p[i])%360 for i in range(12)])
def fit(width):
    res=least_squares(lambda v:ra_proj(v[0],v[1])-width,[154.5,23.5],
                      bounds=([0,0],[360,45]),xtol=1e-13,ftol=1e-13,gtol=1e-13)
    return res.x,float(np.sqrt(np.mean(res.fun**2)))
def main(outfile=None):
    pts,span=old_spans()
    width=np.array(span)*360/365.25
    assert len(span)==12 and abs(sum(span)-365.25)<1e-8
    assert max(abs(width[:6]-width[6:]))<0.009
    coeff,rmse=fit(width)
    baseline=float(np.sqrt(np.mean((width-30)**2)))
    assert 22<coeff[1]<24 and rmse<0.03 and baseline>1.6
    variant=[(name,star,15.3606 if star=='張' else p) for name,star,p in STARTS]
    _,vspan=old_spans(variant)
    vwidth=np.array(vspan)*360/365.25
    _,vrmse=fit(vwidth)
    assert vrmse>rmse and vrmse<0.05
    rows=[dict(index=i+1,palace=pts[i][0],start_mansion=pts[i][2],
               mansion_offset_ancient=pts[i][3],
               cumulative_ancient=round(pts[i][1],4),
               width_ancient=round(span[i],4),width_360_deg=round(width[i],6),
               opposition_delta_deg=round(width[i]-width[(i+6)%12],6))
          for i in range(12)]
    if outfile:
        with open(outfile,"w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,rows[0].keys(),lineterminator="\n")
            w.writeheader();w.writerows(rows)
    print("P272_YUAN_28_MANSIONS 28 SUM",sum(WIDTHS),
          "12_NEXT_BOUNDARIES",round(sum(span),6),"normalized",round(sum(width),6))
    print("RAW_12_PALACE_WIDTHS",[round(v,6) for v in width])
    print("MIN_MAX",round(min(width),6),round(max(width),6),
          "MAX_OPPOSITE_PAIR_DIFF",round(max(abs(width[:6]-width[6:])),6))
    print("FIT_RA_PROJECTION epsilon",round(coeff[1],6),
          "ra0",round(coeff[0],6),"rmse",round(rmse,6),
          "uniform_30_rmse",round(baseline,6))
    print("VERSION_VARIANT_ZHANG_15_36_06_fit_rmse",round(vrmse,6))
    print("HISTORICAL_SOURCE_GATES E2 text, facsimile S1 NOT_VALIDATED",
          "fit mathematical alternative, no transmission proof")
    return rows
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--csv",type=Path)
    main(p.parse_args().csv)
