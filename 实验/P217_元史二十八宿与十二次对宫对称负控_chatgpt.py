#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P217 E1 arithmetic audit on E2 transcriptions; not an original-print test."""
from decimal import Decimal,getcontext
from math import floor,pi,atan2,sin,cos
import json
getcontext().prec=28
ORDER=('斗','牛','女','虚','危','室','壁','奎','娄','胃','昴','毕','觜','参','井','鬼','柳','星','张','翼','轸','角','亢','氐','房','心','尾','箕')
WIDTHS={'角':'12.87','亢':'9.56','氐':'16.40','房':'5.48','心':'6.27','尾':'17.95','箕':'9.59',
 '斗':'23.47','牛':'6.90','女':'11.12','虚':'9.0075','危':'15.95','室':'18.32','壁':'9.34',
 '奎':'17.87','娄':'12.36','胃':'15.81','昴':'11.08','毕':'16.50','觜':'0.05','参':'10.28',
 '井':'31.03','鬼':'2.11','柳':'13.00','星':'6.31','张':'17.79','翼':'20.09','轸':'18.75'}
BRANCHES=('丑','子','亥','戌','酉','申','未','午','巳','辰','卯','寅')
YUAN={'丑':('斗','3.7685'),'子':('女','2.0638'),'亥':('危','12.6491'),
 '戌':('奎','1.7363'),'酉':('胃','3.7456'),'申':('毕','6.8805'),
 '未':('井','8.3494'),'午':('柳','3.8680'),'巳':('张','15.2606'),
 '辰':('轸','10.0797'),'卯':('氐','1.1452'),'寅':('尾','3.0115')}
ZHANG={'丑':4,'子':2,'亥':12,'戌':1,'酉':3,'申':6,'未':8,'午':3,'巳':15,'辰':10,'卯':1,'寅':3}
DACHENG={'丑':3,'子':1,'亥':12,'戌':1,'酉':3,'申':6,'未':8,'午':3,'巳':14,'辰':9,'卯':1,'寅':3}
D=sum((Decimal(WIDTHS[x]) for x in ORDER),Decimal(0))
assert D==Decimal('365.2575') and D-Decimal('365.2425')==Decimal('0.0150')
def positions(dou='3.7685'):
    loc=dict(YUAN);loc['丑']=('斗',dou);result={};p=Decimal(0)
    for lodge in ORDER:
        for b,(star,amount) in loc.items():
            if star==lodge:result[b]=p+Decimal(amount)
        p+=Decimal(WIDTHS[lodge])
    assert p==D and len(result)==12
    return result
def arcs(dou='3.7685'):
    p=positions(dou)
    return [((p[BRANCHES[(i+1)%12]]-p[BRANCHES[i]])+D)%D for i in range(12)]
def opposites(dou='3.7685'):
    a=arcs(dou);res=[a[i]-a[i+6] for i in range(6)]
    sq=sum((x*x for x in res),Decimal(0))
    return {'max_abs_old_degrees':float(max(abs(x) for x in res)),
      'rms_old_degrees':float((sq/Decimal(6)).sqrt()),
      'residuals_old_degrees':[float(x) for x in res],
      'arcs_old_degrees':[float(x) for x in a]}
def ecliptic(alpha,eps):
    a=alpha*pi/180;e=eps*pi/180
    return atan2(sin(a)/cos(e),cos(a))
def run():
    rows=[]
    for b in BRANCHES:
        star,v=YUAN[b];x=Decimal(v)
        rows.append({'branch':b,'lodge':star,'yuan':float(x),'zhang':ZHANG[b],
          'xingxue':DACHENG[b],'floor':floor(x),'nearest':floor(x+Decimal('.5'))})
    assert sum(x['floor']==x['zhang'] for x in rows)==11
    assert sum(x['floor']==x['xingxue'] for x in rows)==9
    assert sum(x['nearest']==x['zhang'] for x in rows)==7
    assert sum(x['nearest']==x['xingxue'] for x in rows)==3
    v3,v2=opposites(),opposites('2.7685')
    assert v3['max_abs_old_degrees']==.0102 and v2['max_abs_old_degrees']==1.0067
    assert v2['rms_old_degrees']>80*v3['rms_old_degrees']
    assert sum(arcs())==D and sum(arcs('2.7685'))==D
    for a in (0,17,45,123,171):
        x=(ecliptic(a+180,23.5)-ecliptic(a,23.5))%(2*pi)
        assert abs(x-pi)<1e-12
    f=(Decimal('1.7363')-Decimal('1.5000'))/Decimal('1.0000')
    assert f==Decimal('.2363')
    dbias=Decimal('7.960050101640624')-Decimal('7.815363134227224')
    hours=dbias/(Decimal(360)/Decimal('365.2422'))*Decimal(24)
    assert Decimal('3.5')<hours<Decimal('3.6')
    return {'status':'PASS_E1_CONDITIONAL','N_lodges':28,
      'D_old_degrees':float(D),'year_days_different_unit':365.2425,
      'xu_virtual_width_old':9.0075,'floor_zg':11,'floor_dacheng':9,
      'nearest_zg':7,'nearest_dacheng':3,'dou_3':v3,'dou_2':v2,
      'synthetic_entry_hour_after_midnight':float(f*24),
      'P216_delta_candidates_diff_deg':float(dbias),
      'required_mean_solar_timing_resolution_hours':float(hours),
      'original_glyph_reads':0,'historical_births':0,'historical_roles':0,
      'E5':'OPEN','remote_ci':'NOT_RUN'}
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,indent=2))
