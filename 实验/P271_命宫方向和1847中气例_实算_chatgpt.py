#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P271: independent regression for P269/P270 counting direction and month types.
E1 mathematics + modern Swiss astronomical positions; E2 history is NOT S1.
Run from repo: python 实验/P271_命宫方向和1847中气例_实算_chatgpt.py
Requires pyswisseph==2.10.03; optionally regenerates corrected CSV.
"""
from datetime import datetime, date, timedelta, timezone
from pathlib import Path
import csv
import swisseph as swe
assert swe.version=="2.10.03"
U=timezone.utc
C=timezone(timedelta(hours=8))
BR="子丑寅卯辰巳午未申酉戌亥"
def zp(m,h):return (4-m-h)%12
def old(m,h):return (m+h+2)%12
def shen(m,h):return (m+1+h)%12
def yuans_14_26(m,h):
    t=(h-2)%12+1  # 寅1...丑12
    return ((14-m-t-1)%12+2)%12
def jd(t):return swe.julday(t.year,t.month,t.day,t.hour+t.minute/60+t.second/3600,swe.GREG_CAL)
def lon(t,body=swe.SUN):return swe.calc_ut(jd(t),body,swe.FLG_MOSEPH)[0][0]
def lun_delta(t):return (lon(t,swe.MOON)-lon(t)+180)%360-180
def bisect(f,left,right):
    a,b=f(left),f(right)
    assert a*b<=0
    for _ in range(55):
        mid=left+(right-left)/2
        v=f(mid)
        if a*v<=0:right,b=mid,v
        else:left,a=mid,v
    return left+(right-left)/2
def main():
    base=[]
    same=0
    for m in range(1,13):
        for h in range(12):
            z=zp(m,h)
            assert z==yuans_14_26(m,h)
            assert (z+shen(m,h))%12==5
            same+=int(z==old(m,h))
            base.append(dict(month=m,hour=h,source=BR[z],old_P269=BR[old(m,h)],
                             yuan_14_26=BR[yuans_14_26(m,h)],different=int(z!=old(m,h))))
    assert same==24
    assert zp(3,10)==old(3,10)==3
    assert zp(1,8)==7 and old(1,8)==11
    assert all((zp(a,h)+shen(b,h))%12==(5+b-a)%12
        for a in range(1,13) for b in range(1,13) for h in range(12))
    nm=bisect(lun_delta,datetime(1847,1,16,tzinfo=U),datetime(1847,1,18,tzinfo=U))
    dah=bisect(lambda t:lon(t)-300,datetime(1847,1,19,tzinfo=U),datetime(1847,1,22,tzinfo=U))
    lich=bisect(lambda t:lon(t)-315,datetime(1847,2,3,tzinfo=U),datetime(1847,2,6,tzinfo=U))
    assert nm.astimezone(C).date()==date(1847,1,17)
    assert dah.astimezone(C).date()==date(1847,1,20)
    assert lich.astimezone(C).date()==date(1847,2,4)
    assert (date(1847,2,4)-nm.astimezone(C).date()).days+1==19
    signatures={}
    for name,t in [("1847_pre_lichun",datetime(1847,2,4,16,tzinfo=C)),
                   ("1847_post_lichun",datetime(1847,2,5,16,tzinfo=C))]:
        ut=t.astimezone(U); s=lon(ut)
        lunar=12
        jie=1+int(((s-315)%360)//30)
        zhong_current=1+int(((s-330)%360)//30)   # P270 candidate; NOT Yuan's rule
        yuan_zhong_next=1+int(((s-300)%360)//30) # post-Dahan => first month
        signatures[name]=tuple(BR[zp(m,8)] for m in
            (lunar,jie,zhong_current,yuan_zhong_next))
    assert signatures["1847_pre_lichun"]==("申","申","申","未")
    assert signatures["1847_post_lichun"]==("申","未","申","未")
    p270=Path(__file__).resolve().parents[1]/"原证/P270_七真实时刻_十一历月情景_chatgpt.csv"
    with open(p270,encoding="utf-8",newline="") as f: source=list(csv.DictReader(f))
    assert len(source)==11
    newer=[]
    for r in source:
        lunar,leap,day,h=(int(r[k]) for k in ("lunar_month","is_leap","lunar_day","h"))
        s=float(r["sun_deg"])
        jie=1+int(((s-315)%360)//30)
        current=1+int(((s-330)%360)//30)
        next_=1+int(((s-300)%360)//30)
        assert jie==int(r["solar_jie_month"]) and current==int(r["solar_zhong_month"])
        for kind,m in (("lunar",lunar),("jie",jie),("p270_zhong_current",current),("yuan_zhong_next",next_)):
            for policy in ("current","next","split16"):
                delta=0 if policy=="current" else leap if policy=="next" else int(leap and day>=16)
                mm=(lunar+delta-1)%12+1
                z,b=zp(m,h),shen(mm,h)
                assert (z+b)%12==(5+mm-m)%12
                assert all((zp(m,k)+shen(mm,k))%12==(5+mm-m)%12 for k in range(12))
                newer.append(dict(case=r["case"],utc=r["utc"],timezone=r["tz_hours"],hour=h,
                  sun_deg=r["sun_deg"],lunar_month=lunar,leap=leap,lunar_day=day,
                  zp_month_type=kind,zw_leap_policy=policy,m_zp=m,m_zw=mm,
                  zp_ming=z,zw_shen=b,sum_mod12=(z+b)%12,
                  predicted_sum=(5+mm-m)%12,old_difference_1=int((z-b)%12==1)))
    assert len(newer)==132
    out=Path(__file__).resolve().parent
    for name,records in (("P271_144计数方向与历史心算法_chatgpt.csv",base),
                         ("P271_132跨月相位重算_chatgpt.csv",newer)):
        with open(out/name,"w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,records[0].keys(),lineterminator="\n")
            w.writeheader();w.writerows(records)
    print("P271 E1 PASS; correction matches P269 only",same,"/144, wrong 120/144")
    print("Yuan mental 14/26 144/144; correct SUM identity 1728/1728")
    print("1847 newmoon",nm.isoformat(),"DaHan",dah.isoformat(),"LiChun",lich.isoformat())
    print("1847 month signatures",signatures)
    print("P270 corrected/retyped 11x4x3=132 SUM PASS; 1584 branch checks")
    print("S1 original pages NOT checked, E3/E4 not upgraded, E5 OPEN")
if __name__=="__main__":main()
