#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P273 authentic Yuan Huangchi-daolv table reconstruction (E2 transcription).
28 equatorial mansion widths + source Zhouying -> Huangdao widths.
12-cis: 1 source anchor, 11 held out, equatorial 1/12 circumference.
No obliquity fitted. See P273 memo for E2 / S1 caveats.
"""
import bisect,csv,math
from pathlib import Path
C=365.2575
Q=C/4
NAMES=list("角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫")
RED=[12.10,9.20,16.30,5.60,6.50,19.10,10.40,25.20,7.20,11.35,8.9575,15.40,17.10,8.60,16.60,11.80,15.60,11.30,17.40,.05,11.10,33.30,2.20,13.30,6.30,17.25,18.75,17.30]
YELLOW=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
PALACES=[("娵訾","危",12.6491),("降婁","奎",1.7363),("大梁","胃",3.7456),("實沈","畢",6.8805),
("鶉首","井",8.3494),("鶉火","柳",3.8680),("鶉尾","張",15.2606),("壽星","軫",10.0797),
("大火","氐",1.1452),("析木","尾",3.0115),("星紀","斗",3.7685),("玄枵","女",2.0638)]
# 黃赤道率：integer 黃道 old degrees y=0..91, corresponding accumulated 赤道 degrees.
# Source: 元史54 黃赤道率. Full facsimile not double-checked, E2 only.
R=[0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.5970,8.6793,9.7605,10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.4230,20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.8740,28.9196,29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,48.3059,49.3010,50.2935,51.2836,52.2712,53.2563,54.2390,55.2193,56.1973,57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,65.8485,66.8014,67.7523,68.7010,69.6480,70.5930,71.5357,72.4769,73.4161,74.3546,75.2899,76.2242,77.1571,78.0886,79.0190,79.9476,80.8751,81.8016,82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.2630,89.1840,90.1044,91.0248]
X=list(range(92))+[Q]
Y=R+[Q]
def interp(v,xp,yp):
    k=max(0,min(bisect.bisect_right(xp,v)-1,len(xp)-2))
    assert xp[0]-1e-9<=v<=xp[-1]+1e-9
    return yp[k]+(v-xp[k])*(yp[k+1]-yp[k])/(xp[k+1]-xp[k])
def to_y(r):
    v=r%C;k=min(int(v/Q),3);u=v-k*Q
    return (k*Q+(interp(u,Y,X) if k%2==0 else Q-interp(Q-u,Y,X)))%C
def to_r(y):
    v=y%C;k=min(int(v/Q),3);u=v-k*Q
    return (k*Q+(interp(u,X,Y) if k%2==0 else Q-interp(Q-u,X,Y)))%C
def diffs(x):return [(x[(i+1)%len(x)]-x[i])%C for i in range(len(x))]
def rmse(vals):return math.sqrt(sum(v*v for v in vals)/len(vals))
def circular(a,b):return (a-b+C/2)%C-C/2
def write_csv(path,rows):
    with open(path,"w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
def main(csv28=None,csv12=None):
    assert len(NAMES)==len(RED)==len(YELLOW)==28
    assert len(R)==92 and all(Y[i+1]>Y[i] for i in range(92))
    assert abs(sum(RED)-C)<1e-10 and abs(sum(YELLOW)-C)<1e-10
    red_c=[0.];yellow_c=[0.]
    for a,b in zip(RED[:-1],YELLOW[:-1]):
        red_c.append(red_c[-1]+a);yellow_c.append(yellow_c[-1]+b)
    # 周應315.1075古度 and 赤道虛宿6度; NOT chosen by a fit.
    w=red_c[NAMES.index("虛")]+6+315.1075
    predicted=diffs([to_y(r-w) for r in red_c])
    e=[predicted[i]-YELLOW[i] for i in range(28)]
    zero_control=red_c[NAMES.index("虛")]+6
    ec=[a-b for a,b in zip(diffs([to_y(r-zero_control) for r in red_c]),YELLOW)]
    assert rmse(e)<.005 and rmse(ec)>1
    origin=to_y(-w)
    observed=[(yellow_c[NAMES.index(star)]+off+origin)%C for _,star,off in PALACES]
    # Freeze only FIRST Yellow 12-ci source boundary to recover red-equatorial anchor.
    a=to_r(observed[0])
    pred12=[to_y(a+i*C/12) for i in range(12)]
    es=[circular(x,y) for x,y in zip(pred12,observed)]
    modern=360/C
    assert rmse(es[1:])*modern<.01
    assert max(abs(e) for e in es[1:])*modern<.018
    orig_spans=diffs(observed)
    predicted_spans=diffs(pred12)
    assert abs(sum(orig_spans)-C)<1e-8
    alt=list(observed);alt[6]=(alt[6]+.1)%C;alt[11]=(alt[11]-.001)%C
    alt_rmse=rmse([circular(pred12[i],alt[i]) for i in range(1,12)])*modern
    assert alt_rmse>rmse(es[1:])*modern
    rows28=[dict(mansion=NAMES[i],red_old=RED[i],recorded_yellow_old=YELLOW[i],
        reconstructed_old=round(predicted[i],7),residual_old=round(e[i],7)) for i in range(28)]
    rows12=[dict(idx=i+1,palace=PALACES[i][0],source_width_old=round(orig_spans[i],7),
        source_width_modern_deg=round(orig_spans[i]*modern,7),equatorial_step_old=round(C/12,7),
        predicted_width_old=round(predicted_spans[i],7),heldout_error_modern_deg=round(es[i]*modern,7))
        for i in range(12)]
    if csv28:write_csv(csv28,rows28)
    if csv12:write_csv(csv12,rows12)
    print("WEEK_OLD_C",C,"28_MANSION_RMSE_OLD",rmse(e),"WITHOUT_ZHOUYING_RMSE_OLD",rmse(ec))
    print("12_CIS_11_HOLDOUT_RMSE_MODERN_DEG",rmse(es[1:])*modern,
          "MAX_MODERN_DEG",max(abs(e) for e in es[1:])*modern)
    print("12_CIS_WIDTHS_MODERN_DEG",[round(w*modern,6) for w in orig_spans])
    print("VERSION_ZHANG_NV_ALT_HOLDOUT_RMSE_MODERN_DEG",alt_rmse)
    print("E1_PASS / E2_source_transcribed / S1_scan_pending / E5_unknown")
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--csv28",type=Path);p.add_argument("--csv12",type=Path)
    a=p.parse_args();main(a.csv28,a.csv12)
