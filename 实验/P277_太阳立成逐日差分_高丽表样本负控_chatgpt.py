#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P277 E1: Yuan solar Ying/Suo polynomial -> daily finite differences;
E2 Korean 34 sampled rates, and P276 366-day conditional integration.
Run in repository: python 实验/P277_太阳立成逐日差分_高丽表样本负控_chatgpt.py
No historical 1281 absolute day, no S1 facsimile and no claims on E5 astrology.
"""
import csv,math
from pathlib import Path

C,Y,A,B=365.2575,365.2425,88.909225,93.712025
Q=C/4
EDGES=[0,A,A+B,A+2*B,Y]
LENGTHS=[A,B,B,A]
def F(t):return (5133200-(31*t+24600)*t)*t/1e8
def S(t):return (4870600-(27*t+22100)*t)*t/1e8
def day_rate(stage,n):
    return 1+F(n+1)-F(n) if stage=="winter_ying" else 1-S(n+1)+S(n)
def g(k,u):
    return [lambda:u+F(u),lambda:u-S(B)+S(B-u),
            lambda:u-S(u),lambda:u+F(A)-F(A-u)][k]()
DELTA=[(Q-g(k,LENGTHS[k]))/LENGTHS[k] for k in range(4)]
def angle(t):
    assert 0<=t<=Y+1e-8
    k=next((i for i in range(4) if t<EDGES[i+1]),3)
    return k*Q+g(k,t-EDGES[k])+DELTA[k]*(t-EDGES[k])
def inverse(a):
    lo,hi=0.,Y
    for _ in range(72):
        md=(lo+hi)/2
        if angle(md)<a:lo=md
        else:hi=md
    return (lo+hi)/2
def save(path,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
        w.writeheader();w.writerows(rows)
WINTER={0:1.051085,1:1.050591,2:1.050096,3:1.049598,4:1.049099,
5:1.048597,10:1.046063,15:1.043482,16:1.042960,17:1.042437,
20:1.040855,30:1.035460,45:1.027020,60:1.018161,73:1.010145,
87:1.001161,88:1.000505}
SUMMER={0:.951516,1:.951959,2:.952405,3:.952851,4:.953300,
5:.953750,6:.954202,7:.954655,8:.955110,9:.955567,10:.956025,
15:.958340,16:.958808,20:.960696,28:.994549,29:.965038,30:.965529}

def run():
    root=Path(__file__).resolve().parents[1]
    out=root/"原证"
    out.mkdir(exist_ok=True)
    samples=[]
    for stage,items in (("winter_ying",WINTER),("summer_suo",SUMMER)):
        for n,published in sorted(items.items()):
            generated=day_rate(stage,n)
            diff=generated-published
            samples.append(dict(stage=stage,day=n,published_e2=published,
                generated_no_fit=f"{generated:.9f}",residual=f"{diff:.9f}",
                within_1p1e6=int(abs(diff)<=1.1e-6),
                source="Koryosa_52_E2_not_original_ink"))
    assert len(samples)==34 and sum(r["within_1p1e6"] for r in samples)==33
    # Column '日差' n16: electronic text 5.1362, but F second finite difference and
    # neighboring 5.2176/5.2548 give 5.2362. Preserve E2 5.1362, do not overwrite.
    derived=(day_rate("winter_ying",16)-day_rate("winter_ying",17))*10000
    assert abs(derived-5.2362)<1e-8
    assert abs((5.2176+5.2548)/2-derived)<1e-8

    members=[]
    for stage,count in (("winter_ying",89),("summer_suo",94)):
        fun=F if stage=="winter_ying" else S
        for n in range(count):
            members.append(dict(stage=stage,day=n,accumulated_old=f"{fun(n):.9f}",
                increment_old=f"{day_rate(stage,n):.9f}",
                extends_past_segment_limit=int((stage=="winter_ying" and n>=88)
                                                or (stage=="summer_suo" and n>=93))))
    assert len(members)==183
    daily=[]
    for n in range(math.ceil(Y)):
        t=min(n+1,Y)
        x0=angle(n);x1=angle(t)
        daily.append(dict(n=n,t0=n,t1=f"{t:.6f}",duration=f"{t-n:.6f}",
            old_longitude_t0=f"{x0:.9f}",old_longitude_t1=f"{x1:.9f}",
            old_degree_delta=f"{x1-x0:.9f}",
            old_degree_per_day=f"{(x1-x0)/(t-n):.9f}",
            normalization_is_P276_conditional_proxy=1,actual_1281_midnight=0))
    assert len(daily)==366
    assert abs(sum(float(r["old_degree_delta"]) for r in daily)-C)<1e-6

    p276=root/"原证/P276_元史四正盈缩_十二次相对历元条件日_chatgpt.csv"
    with p276.open(encoding="utf-8",newline="") as f:
        src=list(csv.DictReader(f))
    assert len(src)==12
    ingresses=[]
    for item in src:
        boundary=float(item["palace_boundary_old"])
        exact=inverse(boundary); n=int(exact)
        tlinear=n+(boundary-angle(n))/(angle(min(n+1,Y))-angle(n))
        err=(tlinear-exact)*86400
        assert abs(err)<7
        ingresses.append(dict(palace=item["palace"],target_old=boundary,
            p276_continuous_day=f"{exact:.9f}",p277_discrete_linear_day=f"{tlinear:.9f}",
            interpolation_error_seconds=f"{err:.6f}",actual_historical_date_known=0))
    save(out/"P277_高丽立成34行原证差分审计_chatgpt.csv",samples)
    save(out/"P277_两半季183行日行率生成_chatgpt.csv",members)
    save(out/"P277_条件全年366个离散日段_chatgpt.csv",daily)
    save(out/"P277_12宫离散日内插值误差_chatgpt.csv",ingresses)
    raw=2*(A+F(A))+2*(B-S(B))
    print("E1 PASS samples 33/34 one E2 anomaly",
          "day16_second_difference",derived,
          "unadjusted_annual_old",raw,"P276_normalization",C-raw,
          "max_interpolation_sec",max(abs(float(e["interpolation_error_seconds"])) for e in ingresses))
    print("E2 Korea table and later DaTong register; S1 ink missing; 1281 dates OPEN")
if __name__=="__main__":run()
