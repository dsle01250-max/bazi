#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J193: ten source-tagged Goryeosa eclipse cases, no blind eclipse fitting.
Dates are Julian pre-1582 per EclipseWise. Korean lunar month != solar Qi.
E2 ancient text descriptions; E1 Swiss Ephemeris; E3 original leaves OPEN.
Requires pyswisseph, fails explicitly when missing (no success-on-skip).
"""
import swisseph as swe
from dataclasses import dataclass

KAE=(126.55,37.97,60.0)  # provisional Songdo/Kaesong
DADU=(116.40,39.90,45.0)  # provisional Yuan Dadu
@dataclass(frozen=True)
class Case:
    date:tuple
    dt:float
    sigma:float
    record:str
    provenance:str
    source:str
CASES=[
 Case((1014,1,4),1484,52,'顯宗4 十二月戊午朔 日食','local_observation_report','kr_047r_0010_0020_0020'),
 Case((1024,12,4),1426.3,51,'顯宗15 十一月乙酉朔 日當食不食','predicted_not_observed','kr_047r_0010_0020_0020'),
 Case((1025,11,23),1421,50,'顯宗16 十一月己卯朔 日當食不食','predicted_not_observed','kr_047r_0010_0020_0020'),
 Case((1049,2,5),1305.4,47.6,'文宗2 十二月甲午晦 日食','local_observation_report','kr_047_0010_0020_0050_0020'),
 Case((1080,12,14),1158,44,'文宗34 十一月己丑朔 日食','local_observation_report','kr_047_0010_0020_0050'),
 Case((1106,12,27),1048.8,41,'睿宗1 十二月戊午朔 日食','local_observation_report','kr_012r_0060_0120'),
 Case((1144,1,7),908.1,37,'仁宗21 十二月癸未朔 日當食不食','predicted_not_observed','kr_017r_0050_0110_0010'),
 Case((1174,11,26),804,33,'明宗4 十一月甲申朔 日食','local_observation_report','kr_047_0010_0020_0120'),
 Case((1183,11,17),776,32,'明宗13 十一月壬戌朔 日食','local_observation_report','kr_047_0010_0020_0120'),
 Case((1320,2,10),446.4,20,'忠肅王7 元來告日當食 高麗不食','imported_yuan_forecast','kr_035_0010_0010_0010'),
]
def run_case(c,dt_seconds,location):
    swe.set_delta_t_userdef(dt_seconds/86400.)
    y,m,d=c.date
    jd=swe.julday(y,m,d,0,swe.JUL_CAL)
    _,global_times=swe.sol_eclipse_when_glob(jd-5)
    assert abs(global_times[0]-jd)<1.6,(c.record,'global eclipse mismatch')
    _,loc_times,attr=swe.sol_eclipse_when_loc(jd-5,location)
    local=abs(loc_times[0]-jd)<1.6
    lon=swe.calc_ut(jd+0.5,swe.SUN)[0][0]
    winter=(225<=lon<315)
    if not local:
        # Local search skipped this global eclipse; this is stronger than
        # testing solar-eclipse-how only at the global maximum.
        return {'local':False,'lambda':lon,'winter':winter}
    _,trans=swe.rise_trans(jd-.5,swe.SUN,swe.CALC_MTRANSIT,location)
    _,setting=swe.rise_trans(jd-.5,swe.SUN,swe.CALC_SET,location)
    return {'local':True,'lambda':lon,'winter':winter,
       'noon_min':(loc_times[0]-trans[0])*1440,
       'to_sunset_min':(setting[0]-loc_times[0])*1440,
       'diameter_mag':attr[0],'alt_true':attr[5],'alt_apparent':attr[6]}
out={}
for case in CASES:
    sims=[]
    for k in (-2,0,2):
        try:sims.append(run_case(case,case.dt+k*case.sigma,KAE))
        finally:swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
    assert len({s['local'] for s in sims})==1,case
    assert len({s['winter'] for s in sims})==1,case
    out[case.date]=sims
    if sims[1]['local']:
        print('CASE',case.date,'local YES','winter',sims[1]['winter'],
          'noon_min',tuple(round(s['noon_min'],2) for s in sims),
          'mag',round(sims[1]['diameter_mag'],4),
          'true_alt',round(sims[1]['alt_true'],2),
          'apparent_alt',round(sims[1]['alt_apparent'],2))
    else:
        print('CASE',case.date,'local NO','winter',sims[1]['winter'],case.provenance)
assert len(CASES)==10
assert all(out[d][1]['local'] for d in ((1014,1,4),(1049,2,5),(1080,12,14),(1174,11,26),(1183,11,17)))
assert all(not out[d][1]['local'] for d in ((1024,12,4),(1025,11,23),(1106,12,27),(1144,1,7)))
assert all(out[d][1]['winter'] for d in ((1014,1,4),(1024,12,4),(1025,11,23),(1080,12,14),(1106,12,27),(1144,1,7),(1174,11,26),(1183,11,17)))
assert not out[(1049,2,5)][1]['winter'] and not out[(1320,2,10)][1]['winter']
assert max(x['noon_min'] for x in out[(1014,1,4)]) < -100
assert min(x['noon_min'] for x in out[(1049,2,5)]) > 75
assert max(x['noon_min'] for x in out[(1080,12,14)]) < -30
assert max(x['noon_min'] for x in out[(1183,11,17)]) < -45
assert min(x['noon_min'] for x in out[(1174,11,26)]) > 250
assert abs(out[(1174,11,26)][1]['to_sunset_min']) < 5
assert out[(1174,11,26)][1]['alt_true'] < 0 < out[(1174,11,26)][1]['alt_apparent']
assert .01 < out[(1320,2,10)][1]['diameter_mag'] < .05
case=CASES[-1]
try: dadusims=[run_case(case,case.dt+k*case.sigma,DADU) for k in (-2,0,2)]
finally:swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
assert all(s['local'] for s in dadusims)
assert min(s['diameter_mag'] for s in dadusims)>4*max(s['diameter_mag'] for s in out[case.date])
print('YUAN_1320',round(out[case.date][1]['diameter_mag'],5),round(dadusims[1]['diameter_mag'],5),
  'ratio',round(dadusims[1]['diameter_mag']/out[case.date][1]['diameter_mag'],2))
quantitative_ancient_witnesses=0
assert quantitative_ancient_witnesses==0
print('J193 branch/noon/horizon/provenance gates PASS; ancient quantitative sign HOLDOUT OPEN')
