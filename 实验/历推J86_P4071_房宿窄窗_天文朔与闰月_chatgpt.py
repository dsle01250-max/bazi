#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J86 P.4071: literal Fang lodge versus fate-palace sign.
pip install pyswisseph==2.10.3.2. All years are Julian.
Astronomical true new moon + principal terms create month labels; this is
NOT a reproduction of a tenth-century official mean calendar. E3 original
text and E2 Fang boundaries are separate from E1 modern ephemeris.
"""
import json
import swisseph as swe
FM = swe.FLG_MOSEPH
def jd(y,m,d,h=0): return swe.julday(y,m,d,h,swe.JUL_CAL)
def lon(t,p):
    vals,flags=swe.calc_ut(t,p,FM)
    assert flags&FM
    return vals[0]
def phase(t): return (lon(t,swe.MOON)-lon(t,swe.SUN)+180)%360-180
def bisect(fn,a,b):
    assert fn(a)<0<fn(b),(fn(a),fn(b))
    for _ in range(50):
        t=(a+b)/2
        if fn(t)>0:b=t
        else:a=t
    return (a+b)/2
def newmoons(a,b):
    result=[];t=a;prev=phase(t)
    while t<b:
        u=min(t+.5,b);now=phase(u)
        if prev<0<=now and now-prev<35:result.append(bisect(phase,t,u))
        t=u;prev=now
    return result
def sunstep(a,b):
    x=lon(a,swe.SUN);v=(lon(b,swe.SUN)-x)%360
    assert 20<v<35
    return x,v
def has_term(a,b):
    x,v=sunstep(a,b)
    return int((x+v)/30)>int(x/30)
def has_solstice(a,b):
    x,v=sunstep(a,b)
    return any(x<=270+360*k<x+v for k in (0,1))
def local_day(t):
    y,m,d,h=swe.revjul(t+8/24,swe.JUL_CAL)
    return (y,m,d)
def julian_ut(t):
    y,m,d,h=swe.revjul(t,swe.JUL_CAL)
    return "%04d-%02d-%02d %02d:%02d"%(y,m,d,int(h),int((h%1)*60))
def label_months(moons):
    winters=[i for i in range(len(moons)-1) if has_solstice(moons[i],moons[i+1])]
    labels={}
    for beg,end in zip(winters,winters[1:]):
        length=end-beg;assert length in (12,13)
        leap=None
        if length==13:
            found=[i for i in range(beg+1,end) if not has_term(moons[i],moons[i+1])]
            assert found
            leap=found[0]
        mn=11
        for i in range(beg,end):
            if i==leap:labels[i]=(mn,True)
            else:
                if i!=beg:mn=mn%12+1
                labels[i]=(mn,False)
    return labels
def select(moons,labels,year,month):
    matches=[i for i,v in labels.items()
             if v==(month,False) and local_day(moons[i])[0]==year]
    assert len(matches)==1,(year,month,matches)
    i=matches[0]
    return local_day(moons[i]),local_day(moons[i+1])
def daily(a,b,extra=0):
    x=jd(*a,12)-extra
    end=jd(*b,12)+extra
    ret=[]
    while x<end:
        ret.append(lon(x,swe.MARS))
        x+=1
    return ret
def hits(values,lo,hi):return sum(lo<=x<hi for x in values)
def get_report():
    moons=newmoons(jd(986,1,1),jd(990,1,1))
    labels=label_months(moons)
    assert [local_day(moons[i]) for i,v in labels.items()
            if v==(5,True) and local_day(moons[i])[0]==988]==[(988,6,17)]
    bounds={(987,7):select(moons,labels,987,7),
            (988,7):select(moons,labels,988,7),
            (984,4):((984,5,3),(984,6,2)),
            (985,4):((985,4,22),(985,5,22))}
    assert bounds[(987,7)]==((987,7,28),(987,8,27))
    assert bounds[(988,7)]==((988,8,15),(988,9,14))
    rows={}
    for (year,month),(a,b) in bounds.items():
        values=daily(a,b)
        rows[str(year)+"_lunar_"+str(month)]={
          "start_inclusive_julian":a,"end_exclusive_julian":b,
          "days":len(values),
          "mars_min_deg":round(min(values),6),
          "mars_max_deg":round(max(values),6),
          "Scorpio_210_240_days":hits(values,210,240),
          "Di_208p40_226p23_days":hits(values,208.40,226.23),
          "Fang_226p23_231p09_days":hits(values,226.23,231.09),
          "Taurus_30_60_days":hits(values,30,60),
          "Leo_120_150_days":hits(values,120,150)}
    assert rows["987_lunar_7"]["Scorpio_210_240_days"]==9
    assert rows["987_lunar_7"]["Di_208p40_226p23_days"]==12
    assert rows["987_lunar_7"]["Fang_226p23_231p09_days"]==0
    assert rows["988_lunar_7"]["days"]==30
    assert rows["988_lunar_7"]["Fang_226p23_231p09_days"]==0
    assert rows["984_lunar_4"]["Taurus_30_60_days"]==10
    assert rows["985_lunar_4"]["Taurus_30_60_days"]==0
    sensitivity={}
    for year in (987,988):
        a,b=bounds[(year,7)]
        best=0
        for days in (0,1,2):
            values=daily(a,b,extra=days)
            for shift in (-5,-2,-1,0,1,2,5):
                best=max(best,hits(values,226.23+shift,231.09+shift))
        sensitivity[year]=best
        assert best==0
    enter=bisect(lambda t:lon(t,swe.MARS)-226.23,jd(987,8,25),jd(987,9,24))
    exit=bisect(lambda t:lon(t,swe.MARS)-231.09,jd(987,9,12),jd(987,10,12))
    assert jd(987,9,9)<enter<jd(987,9,12)
    return {"status":"LOCAL_E1_PASS","swiss":swe.version,
      "calendar":"Julian UT; month civil labels model UTC+8",
      "newmoon_987_seventh_UT":julian_ut([moons[i] for i,v in labels.items()
          if v==(7,False) and local_day(moons[i])[0]==987][0]),
      "newmoon_988_seventh_UT":julian_ut([moons[i] for i,v in labels.items()
          if v==(7,False) and local_day(moons[i])[0]==988][0]),
      "rows":rows,"Fang_robust_minus_plus_2_days_and_5deg":sensitivity,
      "987_Mars_enters_Fang_UT":julian_ut(enter),
      "987_Mars_leaves_Fang_UT":julian_ut(exit),
      "cautions":["2017 Fang bounds E2 are not ancient literal degrees",
         "historic 10th-c calendar month boundaries remain unverified",
         "house name and day-lodge are different functions from planetary lodge",
         "historical DE404/ancient ephemeris mismatch is not yet adjudicated"]}
if __name__=="__main__":
    print(json.dumps(get_report(),ensure_ascii=False,indent=2))
