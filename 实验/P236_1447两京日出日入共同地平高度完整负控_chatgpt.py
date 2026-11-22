#!/usr/bin/env python3
"""P236: 1447 two-capitals sunrise + sunset + day/night-ke horizon audit.

Scientific *conditional* negative control: local apparent noon=12:00, a single
fixed apparent center altitude h at rise/set across both solstices, symmetric
solar altitude crossings, and whole-ke nearest-integer reporting. Does not claim
1447 historical instruments used these conventions. Historical source: Ming
Yingzong shilu vol160, Zhengtong 12, eleventh lunar month, jia-yin.
"""
from fractions import Fraction as F
import math
import swisseph as swe

BRANCHES='子丑寅卯辰巳午未申酉戌亥'
KE=F(864)
DAY=F(86400)
SMALL=F(144)
PARTS='初一二三四'
ROWS={
 'Nanjing':[(('辰','初','初'),('申','正','四'),41,'winter'),
            (('寅','正','四'),('戌','初','初'),59,'summer')],
 'Beijing':[(('辰','初','一'),('申','正','二'),38,'winter'),
            (('寅','正','二'),('戌','初','一'),62,'summer')],
}

def solstice(year,target,month):
    left=swe.julday(year,month,15,0,swe.GREG_CAL); right=left+14
    for _ in range(55):
        mid=(left+right)/2
        if swe.calc_ut(mid,swe.SUN,swe.FLG_MOSEPH)[0][0]<target:left=mid
        else:right=mid
    return (left+right)/2

def declination(year,month,target):
    return swe.calc_ut(solstice(year,target,month),swe.SUN,
                       swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][1]

def bucket(label, model):
    br, half, part=label
    b=F((23+2*BRANCHES.index(br))%24)*3600+(3600 if half=='正' else 0)
    n=PARTS.index(part)
    if model=='EARLY':
        return ((b,b+SMALL) if n==0 else
                (b+SMALL+(n-1)*KE,b+SMALL+n*KE))
    if model=='LATE':
        return ((b+n*KE,b+(n+1)*KE) if n<4 else
                (b+4*KE,b+4*KE+SMALL))
    raise ValueError(model)

def joint_sunrise_window(rise,set_,day_ke):
    # Sunrise and sunset symmetric about true solar noon 12:00.
    # Day_ke rounded to nearest integer k: k-.5 <= true_ke < k+.5.
    r0,r1=rise; s0,s1=set_
    return (max(r0,DAY-s1,DAY/2-(F(day_ke)+F(1,2))*KE/2),
            min(r1,DAY-s0,DAY/2-(F(day_ke)-F(1,2))*KE/2))

def required_center_alt(phi,dec,t_seconds):
    p,d=math.radians(phi),math.radians(dec)
    H=math.radians((12-float(t_seconds)/3600)*15)
    return math.degrees(math.asin(math.sin(p)*math.sin(d)+math.cos(p)*math.cos(d)*math.cos(H)))

def alt_intersection(phi,city,model,decs):
    horizons=[];time_windows=[]
    for rise,set_,k,season in ROWS[city]:
        w=joint_sunrise_window(bucket(rise,model),bucket(set_,model),k)
        if w[0]>=w[1]:return None
        time_windows.append(w)
        horizons.append((required_center_alt(phi,decs[season],w[0]),
                         required_center_alt(phi,decs[season],w[1])))
    both=(max(horizons[0][0],horizons[1][0]),
          min(horizons[0][1],horizons[1][1]))
    return time_windows,horizons,both

def fmt_interval(v):
    return '[{:.6f},{:.6f}]'.format(*v)

def find_feasible_latitudes(city,model,decs):
    # 0.01-degree grid is explicit resolution, not a historical observation.
    feasible=[]
    for cdeg in range(0,6001):
        phi=cdeg/100
        r=alt_intersection(phi,city,model,decs)
        if r is not None and r[2][0]<r[2][1]:feasible.append(phi)
    return (min(feasible),max(feasible)) if feasible else None

def main():
    assert swe.version=='2.10.03'
    assert KE*100==DAY and SMALL*6==KE
    decs={'winter':declination(1447,12,270),'summer':declination(1447,6,90)}
    print('P236 AUTHORED MODEL: 1447 solstices, true solar noon12, one physical h, rounded integer ke')
    print('SWISS',swe.version,'MOSEPH; declinations',decs)
    tests=[('Nanjing',32.5,'EARLY',False),('Nanjing',32.5,'LATE',False),
           ('Nanjing',36*360/365.25,'EARLY',False),('Nanjing',36*360/365.25,'LATE',False),
           ('Nanjing',36,'EARLY',False),('Nanjing',36,'LATE',False),
           ('Beijing',40,'EARLY',False),('Beijing',40,'LATE',True),
           ('Nanjing',31.5,'EARLY',True),('Nanjing',31.5,'LATE',True)]
    for city,phi,model,expect in tests:
        out=alt_intersection(phi,city,model,decs)
        result=out is not None and out[2][0]<out[2][1]
        assert result==expect,(city,phi,model,result,expect)
        print(f'{city} phi={phi:.6f} {model} PASS={result} ' +
              ('h_winter='+fmt_interval(out[1][0])+' h_summer='+fmt_interval(out[1][1])+' h_common='+fmt_interval(out[2]) if out else 'label/rounding windows disjoint'))
    for city in ('Nanjing','Beijing'):
        for model in ('EARLY','LATE'):
            print('CONDITIONAL LAT GRID',city,model,find_feasible_latitudes(city,model,decs))
    print('E1 PASS. E2 historical wording; S1 source scan and E5 algorithm lineage NOT_ESTABLISHED.')

if __name__=='__main__':main()
