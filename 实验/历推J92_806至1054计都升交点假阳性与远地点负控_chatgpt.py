#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J92 cross-century false-positive: T1308 Ketu matches true lunar node
in 930 alone yet fails all other cycles. Requires pyswisseph==2.10.3.2.
Julian calendar UT; model solar longitude 315deg Lichun as month anchor.
992/1054 are EXTRAPOLATIONS of the old 62-year table, not ancient observations.
"""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import swisseph as swe
S="\n".join([
"Dabih ,beCap,ICRS,20,21,00.67326,-14,46,52.9791,44.92,7.38,-19,9.98,3.08,-15,5629",
"Albali ,epAqr,ICRS,20,47,40.55260,-09,29,44.7877,33.98,-34.77,-15.3,15.7,3.77,-10,5506"])+"\n"
F=swe.FLG_MOSEPH
def jul(y,m,d,h=0):return swe.julday(y,m,d,h,swe.JUL_CAL)
def planet(t,which,flags=0):
 v,f=swe.calc_ut(t,which,F|flags)
 assert f&F
 return v[0]%360
def star(t,which):
 v,_,f=swe.fixstar2_ut(which,t,F|swe.FLG_EQUATORIAL)
 assert f&F
 return v[0]%360
def ang(a,b):return (a-b+180)%360-180
def lichun(y):
 a,b=jul(y,1,25),jul(y,2,8)
 for _ in range(55):
  mid=(a+b)/2
  if planet(mid,swe.SUN)<315:a=mid
  else:b=mid
 return (a+b)/2
def report():
 with TemporaryDirectory(prefix="j92-stars-") as d:
  Path(d,"sefstars.txt").write_text(S,encoding="utf-8")
  swe.set_ephe_path(d)
  tab={806:("Dabih",5,"牛五"),868:("Albali",0,"女初"),
       930:("Albali",4,"女四"),992:("Albali",8,"女八"),
       1054:("Albali",11,"女十一")}
  rows={}
  for y,(name,degree,literal) in tab.items():
   t=lichun(y); ancient=star(t,name)+degree
   targets={n:planet(t,obj,swe.FLG_EQUATORIAL) for n,obj in
       (("TRUE_NODE",swe.TRUE_NODE),("MEAN_NODE",swe.MEAN_NODE),
        ("MEAN_APOG",swe.MEAN_APOG),("OSCU_APOG",swe.OSCU_APOG))}
   residuals={n:round(ang(ancient,val),6) for n,val in targets.items()}
   ranges={str(days):round(ang(star(t+days,name)+degree,
                    planet(t+days,swe.TRUE_NODE,swe.FLG_EQUATORIAL)),6)
            for days in (-30,-10,0,10,30)}
   rows[y]={"ancient":literal,"status":"ANCIENT_TEXT" if y<=930 else "MODEL_EXTRAPOLATION",
       "ancient_RA":round(ancient,6),
       "modern_RA":{k:round(v,6) for k,v in targets.items()},
       "ancient_minus_modern_RA":residuals,
       "node_30day_time_sensitivity":ranges}
  assert abs(rows[930]["ancient_minus_modern_RA"]["TRUE_NODE"]-0.057679)<1e-5
  assert all(abs(rows[y]["ancient_minus_modern_RA"]["TRUE_NODE"])>100
             for y in (806,868,992,1054))
  assert all(8<rows[y]["ancient_minus_modern_RA"]["MEAN_APOG"]<15 for y in tab)
  assert abs(rows[868]["ancient_minus_modern_RA"]["OSCU_APOG"])<2
  assert abs(rows[806]["ancient_minus_modern_RA"]["OSCU_APOG"])>17
  assert abs(rows[930]["ancient_minus_modern_RA"]["OSCU_APOG"])>15
  t0,t1=lichun(930),jul(930,10,3,9)
  within={}
  for n,obj in (("TRUE_NODE",swe.TRUE_NODE),("MEAN_APOG",swe.MEAN_APOG)):
   a=planet(t0,obj,swe.FLG_EQUATORIAL)
   b=planet(t1,obj,swe.FLG_EQUATORIAL)
   within[n]={"Jan_RA":round(a,6),"Oct_RA":round(b,6),
              "signed_change":round(ang(b,a),6)}
  assert within["TRUE_NODE"]["signed_change"]<-13
  assert within["MEAN_APOG"]["signed_change"]>26
  first=rows[806]["ancient_minus_modern_RA"]["MEAN_APOG"]
  heldout={str(y):round(rows[y]["ancient_minus_modern_RA"]["MEAN_APOG"]-first,6)
          for y in (868,930,992,1054)}
  return {"status":"LOCAL_E1_PASS","swe_version":swe.version,
       "history":"CBETA T21n1308; 806/868/930 ancient rows; 992/1054 synthetic extrapolations",
       "model_anchor":"Julian calendar modern true Lichun, not official Tang year",
       "rows":rows,"single_free_offset_trained_806":first,
       "heldout_residuals_after_one_free_offset":heldout,
       "within_930_Jan_to_Oct_directions":within,
       "manuscript_E3":"Shimoura 13-471 BID100228807 original page NOT READ",
       "cautions":["same period model predicts extrapolations not independent antique witnesses",
         "astrological physical label depends on movement over time, not single fit",
         "Tang mansion star selection and Chinese mean jie unverified",
         "E4/E5 historical transmission and remote CI OPEN"]}
if __name__=="__main__":print(json.dumps(report(),ensure_ascii=False,indent=2))
