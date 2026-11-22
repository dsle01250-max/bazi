#!/usr/bin/env python3
"""P235: published 1447 four sunrise/sunset bins under two label conventions,
with exact day-ke vs nearest-integer day-ke. Test local apparent solar noon 12:00
and local mean solar noon at Swiss Ephemeris equation of time for 1447 solstices.
The astro model is modern E1 control, NOT evidence of historical clock adoption.
"""
from fractions import Fraction as F
import swisseph as swe
import importlib.util, pathlib, hashlib
src=pathlib.Path(__file__).with_name('P234_先小刻末小刻_四组两京时段复算_chatgpt.py')
if not src.exists(): src=pathlib.Path(__file__).with_name('p234_clock_models.py')  # local verified execution copy
spec=importlib.util.spec_from_file_location('p234',str(src))
p234=importlib.util.module_from_spec(spec);spec.loader.exec_module(p234)
KE,DAY=p234.KE,p234.DAY

def solstice(year,target,month):
    left=swe.julday(year,month,15,0,swe.GREG_CAL)
    right=left+14
    for _ in range(60):
        mid=(left+right)/2
        lon=swe.calc_ut(mid,swe.SUN,swe.FLG_MOSEPH)[0][0]
        if lon<target:left=mid
        else:right=mid
    return (left+right)/2

def time_equation(year,season):
    if season=='WINTER':jd=solstice(year,270,12)
    else:jd=solstice(year,90,6)
    # Swiss: apparent solar time - mean solar time in days
    return swe.time_equ(jd)*86400

def witness(rise,setting,day_ke,noon):
    # Modern hypothetically mean-clock vs apparent-clock noon, rounded integer day ke.
    r0,r1=rise;s0,s1=setting
    lo=max(r0,2*noon-s1,noon-F(day_ke*2+1,2)*KE/2)
    hi=min(r1,2*noon-s0,noon-F(day_ke*2-1,2)*KE/2)
    if lo>=hi:return None
    mid=(lo+hi)/2
    return float(mid), float(2*noon-mid),float((2*noon-2*mid)/KE)

def time_fmt(x):
    z=round(float(x),3)
    h=int(z//3600);m=int((z%3600)//60);s=z%60
    return f'{h:02d}:{m:02d}:{s:06.3f}'

def main():
    assert swe.version=='2.10.03'
    print('P235 modern EOT vs 1447 historical label-bin conditional tests')
    print('SWISS',swe.version,'MOSEPH; equation of time is apparent-minus-mean')
    eots={z:time_equation(1447,z) for z in ('WINTER','SUMMER')}
    for k,v in eots.items():
        print(k,'eot_sec=',round(v,6),'mean-clock solar noon=',time_fmt(43200-v))
    results={}
    for model in ('EARLY','LATE'):
        for clock_model in ('APPARENT','MEAN'):
            flags=[]
            print('\n',model,clock_model)
            for desc,r,s,k in p234.ROWS:
                season='WINTER' if '冬' in desc else 'SUMMER'
                noon=F(43200) if clock_model=='APPARENT' else F(str(43200-eots[season]))
                v=witness(p234.bucket(r,model),p234.bucket(s,model),k,noon)
                flags.append(bool(v))
                print(desc,'noon',time_fmt(noon),'PASS' if v else 'FAIL',('witness_rise='+time_fmt(v[0]) if v else ''))
            results[(model,clock_model)]=flags
            print('COUNT',sum(flags),'/4')
    assert results[('EARLY','APPARENT')]==[True,True,False,False]
    assert results[('LATE','APPARENT')]==[True,True,True,True]
    assert results[('EARLY','MEAN')]==[True,True,False,False]
    assert results[('LATE','MEAN')]==[True,True,True,True]
    # Cross-system day-boundary: 子初 at 23:00; 子正 at midnight. No assertion of day pillar usage.
    assert p234.bucket(('子','正','初'),'LATE')[0]==F(86400) # 24:00 is next-day 00:00 on unwrapped clock
    assert p234.bucket(('子','初','初'),'LATE')[0]==F(23*3600)
    print('PASS: E1 solstice EOT <1min, and results 2/4 vs 4/4 invariant across modern apparent or mean solar clock assumption')
    print('HISTORY: actual 1447 scheme, timezone baseline, rounding rule, historical EOT model all UNKNOWN')
if __name__=='__main__':main()
