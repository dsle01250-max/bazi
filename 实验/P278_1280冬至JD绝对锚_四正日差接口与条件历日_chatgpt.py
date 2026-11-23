#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P278 | Yuan epoch anchor and typed daily-distance correction.

Historical epoch: winter solstice preceding 1281 (1280-12-14 Julian,
1280-12-21 proleptic Gregorian), Qi Ying 55.06, Jiwei day.
Use source P276 12-ci boundaries, and Q=C/4 ONLY AS A PROXY endpoint.
Inputs for actual Yuan 1280/81 four-zheng midnight solar degrees remain OPEN.
Julian-day dates printed here represent *local apparent clock labels*, NOT UTC.
Sources: 元史52/54 E2; Mihn et al RAA 2014 Table 2 scholarly verification.
"""
import csv, math
from pathlib import Path
C=365.2575;YEAR=365.2425;A=88.909225;B=93.712025;Q=C/4
SEG=(A,B,B,A);EDGE=(0,A,A+B,A+2*B,YEAR);EPOCH=2188925.56

def jdn(y,m,d,gregorian=False):
    a=(14-m)//12;y+=4800-a;m+=12*a-3
    s=d+(153*m+2)//5+365*y+y//4
    return s-32045-y//100+y//400 if gregorian else s-32083
def from_jdn(z,gregorian=False):
    if gregorian:
        a=z+32044;b=(4*a+3)//146097;c=a-(146097*b)//4
    else:b=0;c=z+32082
    d=(4*c+3)//1461;e=c-(1461*d)//4;m=(5*e+2)//153
    return 100*b+d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1
def date_label(jd,gregorian=False):
    i=math.floor(jd+.5);t=round((jd+.5-i)*86400)
    if t>=86400:i+=1;t=0
    y,m,d=from_jdn(i,gregorian)
    return f"{y:04d}-{m:02d}-{d:02d} {t//3600:02d}:{(t%3600)//60:02d}:{t%60:02d}"
def F(t):return (5133200-(31*t+24600)*t)*t/1e8
def S(t):return (4870600-(27*t+22100)*t)*t/1e8
def raw(k,u):
    return (u+F(u),u-S(B)+S(B-u),u-S(u),u+F(A)-F(A-u))[k]
def build(targets):
    assert len(targets)==4 and all(targets[i]>(targets[i-1] if i else 0) for i in range(4))
    assert abs(targets[-1]-C)<1e-10
    widths=[targets[0]]+[targets[i]-targets[i-1] for i in range(1,4)]
    corrections=[(widths[i]-raw(i,SEG[i]))/SEG[i] for i in range(4)]
    def pos(t):
        if not 0<=t<=YEAR:raise ValueError("outside one year")
        k=3 if t==YEAR else next(i for i in range(4) if EDGE[i]<=t<EDGE[i+1])
        return (targets[k-1] if k else 0)+raw(k,t-EDGE[k])+corrections[k]*(t-EDGE[k])
    return pos,corrections
def invert(f,q):
    l,r=0.,YEAR
    for _ in range(68):
        m=(l+r)/2
        if f(m)<q:l=m
        else:r=m
    return (l+r)/2
def save(path,rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(rows)
def main():
    root=Path(__file__).resolve().parents[1]
    path=root/"原证/P276_元史四正盈缩_十二次相对历元条件日_chatgpt.csv"
    with path.open(encoding="utf-8-sig",newline="") as f: entries=list(csv.DictReader(f))
    assert len(entries)==12
    assert jdn(1280,12,14)==jdn(1280,12,21,True)==2188926
    assert jdn(1280,12,14)-jdn(1280,10,20)==55
    assert abs(EPOCH-(jdn(1280,12,14)-.5+.06))<1e-9
    assert date_label(EPOCH)=="1280-12-14 01:26:24"
    assert date_label(EPOCH,True)=="1280-12-21 01:26:24"
    base,corr=build([Q,2*Q,3*Q,C])
    up,_=build([Q+.02,2*Q-.02,3*Q+.02,C])
    down,_=build([Q-.02,2*Q+.02,3*Q-.02,C])
    assert all(abs(base(EDGE[i+1])-(i+1)*Q)<1e-8 for i in range(4))
    seasons=[dict(season_index=i,span_days=f"{SEG[i]:.6f}",
        original_daily_sum=f"{raw(i,SEG[i]):.9f}",assumed_target_old=f"{Q:.9f}",
        source_operator_correction_per_day=f"{corr[i]:.12f}",
        original_four_zheng_endpoint_available=0) for i in range(4)]
    stems="甲乙丙丁戊己庚辛壬癸";branches="子丑寅卯辰巳午未申酉戌亥"
    events=[]
    for r in entries:
        boundary=float(r["palace_boundary_old"])
        t=invert(base,boundary);n=int(t)
        if abs(t-float(r["palace_elapsed_solstice_days"]))>2e-7:raise AssertionError("P276 regression")
        f=n+(boundary-base(n))/(base(n+1)-base(n))
        idx=int(math.floor((55.06+t)%60))
        events.append(dict(term=r["term"],palace=r["palace"],old_boundary=f"{boundary:.7f}",
            relative_day=f"{t:.9f}",local_JD_conditional=f"{EPOCH+t:.9f}",
            julian_local_conditional=date_label(EPOCH+t),
            gregorian_local_conditional=date_label(EPOCH+t,True),
            conditional_sexagenary=stems[idx%10]+branches[idx%12],
            within_day_linear_error_seconds=f"{(f-t)*86400:.6f}",
            target_plus0p02_sensitivity_seconds=f"{(invert(up,boundary)-t)*86400:.3f}",
            target_minus0p02_sensitivity_seconds=f"{(invert(down,boundary)-t)*86400:.3f}",
            historical_ingress_verified=0,UTC_not_inferred=1))
    daily=[]
    for day in range(math.ceil(YEAR)):
        end=min(day+1,YEAR);delta=base(end)-base(day)
        daily.append(dict(relative_day=day,end_day=f"{end:.6f}",
            start_old=f"{base(day):.9f}",end_old=f"{base(end):.9f}",
            daily_old=f"{delta:.9f}",local_julian_day=date_label(EPOCH+day)[:10],
            used_Q_quarter_proxy=1,historical_midnight_L0_unverified=1))
    assert len(daily)==366 and abs(sum(float(r["daily_old"]) for r in daily)-C)<2e-7
    out=root/"原证"
    out.mkdir(exist_ok=True)
    save(out/"P278_1280冬至历元纪日互检_chatgpt.csv",[dict(
        julian_date="1280-12-14",proleptic_gregorian="1280-12-21",
        epoch_local_JD=f"{EPOCH:.6f}",jdn=jdn(1280,12,14),
        qi_ying="55.0600",day_stem_branch="己未",jiazi_reference="1280-10-20 Julian",
        E2_epoch_source="Yuanshi_52_54",S2_crosscheck="Mihn_2014_RAA_table2",
        utc_conversion_made=0)])
    save(out/"P278_四正相距度校正与缺失输入_chatgpt.csv",seasons)
    save(out/"P278_十二次1280冬至锚_条件历日与敏感性_chatgpt.csv",events)
    save(out/"P278_366条件逐日黄道日度及古纪日_chatgpt.csv",daily)
    print("P278 E1 PASS Julian calendar historical epoch JD",EPOCH,
        "12 conditional ingress labels, 366 conditional days",
        "max linear interp seconds",max(abs(float(x["within_day_linear_error_seconds"])) for x in events),
        "source four-zheng midnight degrees NOT obtained, no authentic 1281 solar ingress")
if __name__=="__main__":main()
