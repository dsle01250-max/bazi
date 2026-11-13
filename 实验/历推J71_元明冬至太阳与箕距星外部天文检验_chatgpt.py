#!/usr/bin/env python3
"""J71 historic modulo and independent solar/gamma2 Sgr; optional pyswisseph."""
from fractions import Fraction as F
from math import cos,sin,asin,atan2,radians,degrees
import json
def arithmetic():
 a=F("116147.0196")+F("315.1075");v={}
 for label,T in [("Yuan",F("365.2575")),("Ming",F("365.2578"))]:
  q=a//T;v[label]=float(a-q*T-F("305.1075"));assert q==318
 assert v=={"Yuan":5.1346,"Ming":5.0392}
 assert F("5.1346")-F("5.0392")==318*F("0.0003")==F("0.0954")
 assert F(10)-F("5.0392")==318*F("0.0156")==F("4.9608")
 return {"accumulator":float(a),"variants":v,"Datong":5.23}
def star(jd,pm=True):
 ra=(18+5/60+48.4880988/3600)*15;dec=-(30+25/60+26.723458/3600)
 yr=(jd-2451545)/365.25
 if pm:
  ra+=-48.839*yr/3600000/cos(radians(dec));dec+=-204.860*yr/3600000
 t=(jd-2451545)/36525
 zeta=(2306.2181*t+.30188*t*t+.017998*t**3)/3600
 z=(2306.2181*t+1.09468*t*t+.018203*t**3)/3600
 theta=radians((2004.3109*t-.42665*t*t-.041833*t**3)/3600)
 a=radians(ra+zeta);d=radians(dec)
 return (degrees(atan2(cos(d)*sin(a),cos(theta)*cos(d)*cos(a)-sin(theta)*sin(d)))+z)%360
def astronomy():
 try:import swisseph as sw
 except ImportError:return {"status":"SKIPPED: pip install pyswisseph"}
 rows=[]
 for year,T,record in [(1280,365.2575,10.0),(1598,365.2578,5.0392)]:
  def gap(jd):return (sw.calc_ut(jd,sw.SUN,sw.FLG_MOSEPH)[0][0]-270+180)%360-180
  lo=sw.julday(year,12,17,0,sw.GREG_CAL);hi=sw.julday(year,12,26,0,sw.GREG_CAL)
  assert gap(lo)<0<gap(hi)
  for _ in range(54):
   m=(lo+hi)/2
   if gap(m)<0:lo=m
   else:hi=m
  jd=(lo+hi)/2;ra=star(jd);value=(270-ra)%360*T/360
  rows.append({"year_before":year+1,"Gregorian_UT":sw.revjul(jd,sw.GREG_CAL),
    "Julian_UT":sw.revjul(jd,sw.JUL_CAL),"gamma2_RA":ra,
    "solar_Ji_olddeg":value,"transcript":record,"error_olddeg":record-value,
    "without_proper_motion":(270-star(jd,False))%360*T/360})
 assert abs(rows[0]["solar_Ji_olddeg"]-10.20802883394)<.00002
 assert abs(rows[1]["solar_Ji_olddeg"]-5.05526271863)<.00002
 drift=rows[0]["solar_Ji_olddeg"]-rows[1]["solar_Ji_olddeg"]
 return {"status":"RUN","Swiss_version":sw.version,"rows":rows,"physical_drift":drift,
         "historical_drift":4.9608,"difference":drift-4.9608,
         "caveat":"Mean vs apparent frame, DeltaT, PM extrapolation; E3 ancient folios unread"}
if __name__=="__main__":
 print(json.dumps({"historical":arithmetic(),"modern":astronomy()},ensure_ascii=False,indent=2))
