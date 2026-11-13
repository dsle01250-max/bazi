#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J109: Shoushi 'Lijing' initial vs 'Tonggui' revised coupled epoch inputs.
E1 fractional arithmetic on E2 digital text, NOT an exact clerkly Yuan
table/rounding reconstruction or independent historic calendar E3 proof.
Sources: Yuan Shi 54; Ming Shi 35; Goryeosa 51; Huang Zongxi ch.4.
"""
from fractions import Fraction as Q
import json

YEAR=Q(3652425,10000)
SYNODIC=Q(29530593,1000000)
ANOM_PERIOD=Q(275546,10000)
MEAN_MOON=Q(1336875,100000)
LIMITS_PER_DAY=Q(122,10)
PER_LIMIT_820=Q(820,10000)
ORIGINAL={'leap':Q(201850,10000),'turn':Q(131904,10000),
          'node':Q(26018786,1000000)}
REVISED={'leap':Q(202050,10000),'turn':Q(130205,10000),
         'node':Q(260388,10000)}
# Yuan Shi 54 "Chi-ji zhuan-ding ji ji-du" printed daily rows.
# key=integer lunar anomalistic day; (correction magnitude, true daily rate)
LUNAR_TABLE={
    5:(Q(49938,10000),Q(137271,10000)),
    7:(Q(54281,10000),Q(132353,10000)),
    9:(Q(48735,10000),Q(126948,10000)),
   11:(Q(33086,10000),Q(122960,10000)),
   15:(Q(15923,10000),Q(122122,10000)),
}

def solar_signed(t,w):
    age=(t-w)%YEAR
    if age<=YEAR/2:
        x=min(age,YEAR/2-age)
        return x*(5133200-x*(24600+31*x))/100000000
    a=age-YEAR/2
    x=min(a,YEAR/2-a)
    return -x*(4870600-x*(22100+27*x))/100000000

def curve(x):
    return x*(11111000-x*(28100+325*x))/100000000

def lunar_model(phase,method):
    fast=phase<=ANOM_PERIOD/2
    if method=='table':
        day=phase//1
        e,r=LUNAR_TABLE[int(day)]
        remainder=phase-day
        if fast:
            em=e+remainder*(r-MEAN_MOON)
        else:
            em=e+remainder*(MEAN_MOON-r)
        v=r/LIMITS_PER_DAY
    elif method=='limit_step':
        p=phase if fast else phase-ANOM_PERIOD/2
        z=p*LIMITS_PER_DAY
        x=min(z,Q(168)-z)
        n=x//1
        f=x-n
        em=curve(n)+f*(curve(n+1)-curve(n))
        slope=curve(n+1)-curve(n)
        direction=(1 if z<=84 else -1)*(1 if fast else -1)
        v=MEAN_MOON/LIMITS_PER_DAY+direction*slope
    else:
        raise ValueError(method)
    assert v>0
    return (em if not fast else -em),v

def compute(T,k,params,method='table',limit_part=PER_LIMIT_820):
    mid=T*YEAR
    winter=mid+Q(550600,10000)
    runyu=(mid+params['leap'])%SYNODIC
    mean0=winter-runyu
    mean=mean0+k*SYNODIC
    phase=(mid+params['turn']-runyu+k*SYNODIC)%ANOM_PERIOD
    moon_sign,v=lunar_model(phase,method)
    eqsun=solar_signed(mean,winter)
    delta=(eqsun+moon_sign)*limit_part/v
    calculated=mean+delta
    return dict(T=T,k=k,mean=float(mean),phase=float(phase),
                correction=float(delta),true_day=float(calculated),
                civil_index=int(calculated),fraction=float(calculated%1))

def julian_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jdn_julian(j):
    c=j+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    return (d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)

def main():
    assert julian_jdn(1287,1,29)==2191163
    # Independent absolute Julian anchor from J105/J107.
    origin=julian_jdn(1287,1,15)-2278
    assert origin==2188871
    assert ORIGINAL['leap']==Q(201850,10000)
    assert REVISED['turn']-ORIGINAL['turn']==Q(-1699,10000)
    assert REVISED['leap']-ORIGINAL['leap']==Q(200,10000)
    assert float(ANOM_PERIOD*10000/336-820)==float(Q(26,336))
    assert abs(float(ANOM_PERIOD-Q(820,10000)*336)*86400-224.64)<1e-9
    assert abs(float(ANOM_PERIOD-Q(82008,1000000)*336)*86400+7.6032)<1e-9
    out=[]
    for k in [2,3,4,5,7]:
        a=compute(6,k,ORIGINAL)
        b=compute(6,k,REVISED)
        c=compute(6,k,ORIGINAL,method='limit_step')
        d=compute(6,k,REVISED,method='limit_step')
        assert a['civil_index']==c['civil_index']
        assert b['civil_index']==d['civil_index']
        expected=({2:(2278,2278),3:(2308,2308),4:(2338,2338),
                   5:(2367,2367),7:(2427,2426)})[k]
        assert (a['civil_index'],b['civil_index'])==expected
        out.append(dict(k=k,initial=a,revised=b,
            initial_julian=jdn_julian(origin+a['civil_index']),
            revised_julian=jdn_julian(origin+b['civil_index']),
            revised_minus_initial_minutes=round((b['true_day']-a['true_day'])*1440,6),
            limit_step_initial_index=c['civil_index'],
            limit_step_revised_index=d['civil_index']))
    # Test that replacing turn alone is a controlled ablation, NOT
    # a historically coherent revised Tonggui model.
    ablation=dict(ORIGINAL)
    ablation['turn']=REVISED['turn']
    only_turn=compute(6,2,ablation)
    coupled=compute(6,2,REVISED)
    assert abs(only_turn['true_day']-coupled['true_day'])>Q(20,1440)
    # A printed MODERN Yuan calendar reconstructs May first=06-13;
    # not independent Yuan-era ink. Exact historical implementation OPEN.
    print(json.dumps({
      'test':'J109_E1_PAIRED_EPOCH_AND_MIDNIGHT_DISCRIMINANT_PASS',
      'warning':'Daily-table interpolation and limit-step polynomial; not full ancient rounding',
      'history':'Ming Shi 35 says Shoushi Lijing and Tonggui revised three responses',
      'modern_external_table':'Y.T. Liu 1287 May first 06-13; E2 modern reconstruction, not E3 primary source',
      'rows':out,'only_turn_ablation':only_turn,
      'actual_1287_used_which_epoch':'UNDECIDED',
      'remote_CI':'NOT_RUN'},ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
