#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J179: 43 consecutive lunar eclipse-window controls, Julian dates.
E1 arithmetic + E2 retrospective external check, NOT a blinded E3 test.
Standard-library fractions; optional Swiss Ephemeris local visibility.
"""
from fractions import Fraction as F
U,A,M,R,N=8400,3068055,248057,91371,7070138
P=F(2285826512,10000);H=P/2;G=F(M)-P
FRONT=12*U+F(37541512,10000)
REAR=U+F(13371744,10000)
FRONT_GORYEO=12*U+F(45541512,10000)
Y=F(A,U);ANOM=F(23145819,100)/U;MM=F(M,U)
LEAP=(N%M)*R%M
X0=F(N*A-LEAP)%P
LUNAR0=(F(N*A-LEAP)%(ANOM*U))/U
assert LEAP==160264 and X0==F(1276956384,10000)
assert FRONT+REAR==H and M-P==G

SOL=(0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0)
ADV=(0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646)
RET=(0,820,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)
TERMS=((14,4235,5),(14,5235,5),(14,6235,5),(14,7235,5),
(15,35,5),(15,1235,5),(15,2435,5),(15,3635,5),
(15,4835,5),(15,5835,5),(15,6835,5),(15,7835,5),
(15,7835,5),(15,6835,5),(15,5835,5),(15,4835,5),
(15,3635,5),(15,2435,5),(15,1235,5),(15,35,5),
(14,7235,5),(14,6235,5),(14,5235,5),(14,4235,5))
INTERVALS=tuple(F(d)+(F(m)+F(s,8))/U for d,m,s in TERMS)
assert sum(INTERVALS,F(0))==Y

def jdn(y,m,d):
    a=(14-m)//12;yy=y+4800-a;mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jul_date(j):
    c=j+32082;d=(4*c+3)//1461;e=c-(1461*d)//4
    m=(5*e+2)//153
    return d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1

def gate(x,front=FRONT):
    z=x%H
    return z<=REAR or z>=front

def solar(k):
    t=(-F(LEAP,U)+k*MM)%Y
    for i,d1 in enumerate(INTERVALS):
        if t<d1:
            d2=INTERVALS[(i+1)%24]
            dv1=F(SOL[i+1]-SOL[i])
            dv2=F(SOL[i+2]-SOL[i+1]) if i<23 else F(SOL[1]-SOL[0])
            return F(SOL[i])+t*dv1/d1+t*(dv1/d1-dv2/d2)*(d1-t)/(d1+d2)
        t-=d1
    raise AssertionError("solar term indexing")

def moon(k):
    p=(LUNAR0+k*(MM-ANOM))%ANOM
    first=p<=ANOM/2
    t=p if first else p-ANOM/2
    i=int(t);tbl=ADV if first else RET
    if i<13:
        val=F(tbl[i])+(tbl[i+1]-tbl[i])*(t-i)
    elif i==13:
        val=F(646)-F(646)*(t-13)*U/6529
    else:
        raise ValueError((i,t))
    return val if first else -val

NASA=((822,10,18,"A"),(823,4,14,"T"),(823,10,8,"A"),
      (824,4,3,"P"),(824,9,26,"P"),(825,2,21,"A"),(825,8,17,"T"))
anchor=F(jdn(821,11,28))+F(5726,U)
rows=[]
for k in range(6,49): # 43 consecutive mean new moons, no skipped negatives
    x=(X0+k*G)%P
    sun,ml=solar(k),moon(k)
    adjusted=(x+sun+ml*F(202,2573))%P
    mean=anchor+k*MM
    hits=[v for v in NASA if abs(float(mean-jdn(*v[:3])))<2.0]
    assert len(hits)<=1
    rows.append((k,jul_date(int(mean)),gate(x),gate(adjusted),
                 gate(x,FRONT_GORYEO),float((x%H)/U),
                 float((adjusted%H)/U),float(sun),float(ml),hits))
assert len(rows)==43
assert all(a==b==c for _,_,a,b,c,*_ in rows)
tp=sum(bool(r[2]) and bool(r[-1]) for r in rows)
fp=sum(bool(r[2]) and not r[-1] for r in rows)
fn=sum(not r[2] and bool(r[-1]) for r in rows)
tn=sum(not r[2] and not r[-1] for r in rows)
assert (tp,fp,fn,tn)==(7,0,0,36)
for k,d,raw,corr,koryo,y,yc,sun,ml,hits in rows:
    print(f"k={k:02} mean(Julian)={d} global_gate={int(raw)} "
          f"adjusted={int(corr)} half_day={y:.6f} "
          f"adjusted_half_day={yc:.6f} sun_units={sun:.3f} "
          f"moon_units={ml:.3f} NASA={hits}")
print("SUMMARY TP",tp,"FP",fp,"FN",fn,"TN",tn)
# Nearly touching the limits; corrected table does NOT change sign.
assert rows[34-6][2:4]==(False,False)
assert rows[35-6][2:4]==(True,True)
# Julian JDN sexagenary day baseline frozen by earlier J126.
ref=(jdn(1287,1,15)-58)%60
assert (jdn(822,4,25)-ref)%60==57  # 辛酉
assert (jdn(823,10,8)-ref)%60==48  # 壬子

try:
    import swisseph as swe
except ImportError:
    print("Local ephemeris skipped: install pyswisseph (optional)")
else:
    sites={"Changan":(108.95,34.27,410),"Luoyang":(112.45,34.62,150),
           "Kyoto":(135.77,35.02,60)}
    for year,mo,day,dt in ((822,4,25,2760.5),(823,10,8,2749)):
        swe.set_delta_t_userdef(dt/86400)
        start=swe.julday(year,mo,day-3,0,swe.JUL_CAL)
        for name,geo in sites.items():
            flag,tt,attr=swe.sol_eclipse_when_loc(start,geo,swe.FLG_MOSEPH)
            local=swe.revjul(tt[0]+geo[0]/360,swe.JUL_CAL)
            assert local[:3]==(year,mo,day)
            print("LOCAL",year,mo,day,name,
                  "visible_flag",bool(flag&swe.ECL_VISIBLE),
                  "magnitude",round(attr[0],6),
                  "obscured_fraction",round(attr[2],6),
                  "sun_altitude_deg",round(attr[5],3),
                  "local_mean_hours",round(local[3],5))
    swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
