#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J93 P4071 Ketu vs T1308 Ketu at same 930 Julian Oct 3 instant.
Requires pyswisseph==2.10.3.2. UT and Julian calendar exclusively.
T1308 solar month boundaries: modern TRUE jie, and explicit MODEL mean jie.
Neither substitutes unverified tenth-century official mean-qì calendar.
Original historical P4071 'Niu 3' documented in Isahaya & Lin 2017, p166.
"""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import swisseph as swe
STARS="\n".join([
 "Dabih ,beCap,ICRS,20,21,00.67326,-14,46,52.9791,44.92,7.38,-19,9.98,3.08,-15,5629",
 "Albali ,epAqr,ICRS,20,47,40.55260,-09,29,44.7877,33.98,-34.77,-15.3,15.7,3.77,-10,5506",
 "Sadalmelik ,alAqr,ICRS,22,05,47.036,-00,19,11.46,18.25,-9.39,6.85,6.23,2.94,-01,4246"
])+"\n"
F=swe.FLG_MOSEPH
ROW1=["牛五","女初","女四","女八","女十一","虚三","虚七","虚十","危四","危七","危十","危十四"]
def jd(y,m,d,h=0):return swe.julday(y,m,d,h,swe.JUL_CAL)
def pos(t,obj,extra=0):
 v,flags=swe.calc_ut(t,obj,F|extra)
 assert flags&F
 return v[0]%360
def star(t,name):
 v,_,flags=swe.fixstar2_ut(name,t,F|swe.FLG_EQUATORIAL)
 assert flags&F
 return v[0]%360
def arc(a,b):return ((a-b+180)%360)-180
def event(sun_deg,a,b):
 def f(t):return arc(pos(t,swe.SUN),sun_deg)
 assert f(a)<0<f(b)
 for _ in range(55):
  m=(a+b)/2
  if f(m)<0:a=m
  else:b=m
 return (a+b)/2
def date(t):
 y,m,d,h=swe.revjul(t,swe.JUL_CAL)
 return f"{y:04d}-{m:02d}-{d:02d} UT {h:08.5f}h"
def month(t):return 1+int(((pos(t,swe.SUN)-315)%360)//30)
def table930(m):
 cycles,rowzero=divmod(930-806,62)
 assert cycles==2 and rowzero==0
 col=m+cycles
 assert 1<=col<=12
 return {"cycle":cycles,"month":m,"year_row":1,"col":col,"result":ROW1[col-1]}
def report():
 with TemporaryDirectory(prefix="j93-stars-") as folder:
  Path(folder,"sefstars.txt").write_text(STARS,encoding="utf-8")
  swe.set_ephe_path(folder)
  t=jd(930,10,3,9)
  j8=event(165,jd(930,8,25),jd(930,9,12))
  j9=event(195,jd(930,9,28),jd(930,10,10))
  winter=event(270,jd(929,12,10),jd(929,12,25))
  mj9=winter+19*365.25/24
  assert all(month(jd(930,10,3,h))==8 for h in (8,9,10))
  assert t<j9 and t>mj9
  assert table930(8)["result"]=="危七" and table930(9)["result"]=="危十"
  node=pos(t,swe.TRUE_NODE,swe.FLG_EQUATORIAL)
  apogee=pos(t,swe.MEAN_APOG,swe.FLG_EQUATORIAL)
  p4071=star(t,"Dabih")+3
  ancient={"T1308_true_Jie8_Wei7":star(t,"Sadalmelik")+7,
   "T1308_mean_Jie9_Wei10":star(t,"Sadalmelik")+10,
   "P4071_natal_Niu3":p4071}
  comp={k:{"ra":round(v%360,6),"minus_P4071":round(arc(v,p4071),6),
       "minus_mean_apogee":round(arc(v,apogee),6),
       "minus_true_ascending_node":round(arc(v,node),6)}
       for k,v in ancient.items()}
  assert abs(comp["T1308_true_Jie8_Wei7"]["minus_P4071"]-31.567875)<1e-5
  assert abs(comp["T1308_mean_Jie9_Wei10"]["minus_P4071"]-34.567875)<1e-5
  assert abs(comp["T1308_true_Jie8_Wei7"]["minus_mean_apogee"]-7.153258)<1e-5
  assert abs(comp["P4071_natal_Niu3"]["minus_true_ascending_node"]-6.091582)<1e-5
  lichun=event(315,jd(930,1,20),jd(930,2,12))
  movement={}
  for name,obj in (("true_ascending_node",swe.TRUE_NODE),("mean_lunar_apogee",swe.MEAN_APOG)):
   a=pos(lichun,obj,swe.FLG_EQUATORIAL)
   b=pos(t,obj,swe.FLG_EQUATORIAL)
   movement[name]={"Lichun_RA":round(a,6),"Oct3_RA":round(b,6),
       "change":round(arc(b,a),6)}
  assert movement["true_ascending_node"]["change"]<-13
  assert movement["mean_lunar_apogee"]["change"]>26
  return {"status":"LOCAL_E1_PASS","version":swe.version,"julian_birth_UT":"930-10-03 09:00",
   "birth_range_UT":"08:00-10:00","sun_lon_at_birth":round(pos(t,swe.SUN),7),
   "true_Bailu_165":date(j8),"true_Hanlu_195":date(j9),
   "hours_to_true_Hanlu":round((j9-t)*24,6),
   "929_true_winter_solstice_270":date(winter),
   "mean_Hanlu_model":date(mj9),"days_after_mean_Hanlu":round(t-mj9,6),
   "table_year_930_with_2cycle_col_shift":{"true_month8":table930(8),
       "mean_model_month9":table930(9)},
   "old_mansion_RA_comparison":comp,"modern_orbital_motion_in_930":movement,
   "limits":["P4071 has only a natal Ketu position, no observed yearly motion",
     "historical mean jie and mansion epoch not confirmed",
     "E3 Shimoura original 午五/牛五 and E4/E5 transmission OPEN",
     "remote GitHub CI not run"]}
if __name__=="__main__":print(json.dumps(report(),ensure_ascii=False,indent=2))
