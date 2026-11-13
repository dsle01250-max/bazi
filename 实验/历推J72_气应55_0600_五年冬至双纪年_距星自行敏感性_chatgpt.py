#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J72: Yuan winter double-year labels, local 100-ke, and two fixed stars.
Requires pyswisseph. HIP88635 Gamma2 Sgr and Phi Sgr modern SIMBAD catalog
positions/proper motions; IAU1976 mean precession, historical E3 not autopsied.
"""
from datetime import date
from math import cos,sin,atan2,radians,degrees
from fractions import Fraction
import json
import swisseph as swe
LON_DADU=116.4
# source's labels for winter preceding named year; final entry is 1280 winter
RECORDS=(
(1276,"丁丑年標記","戊戌",8.5,"元史164"),
(1277,"戊寅年標記","癸卯",33.0,"元史164"),
(1278,"己卯年標記","戊申",57.5,"元史164"),
(1279,"庚辰年標記","癸丑",81.5,"元史164"),
(1280,"庚辰歲內 / 辛巳歲前","己未",6.0,"元史52 / 新元史34"))
STARS={
"gamma2_Sgr_Ji":(18+5/60+48.4880988/3600,
                  -(30+25/60+26.723458/3600),-48.839,-204.860),
"phi_Sgr_Dou":(18+45/60+39.3895425891/3600,
               -(26+59/60+26.817522401/3600),49.919,-0.090)}
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
REFERENCE=date(2000,1,1) # 戊午 reference has index54 with 甲子 index0
def ganzhi(d):
 i=(54+(d-REFERENCE).days)%60
 return STEMS[i%10]+BRANCHES[i%12],i
def winter(year):
 def distance(jd):
  return (swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]-270+180)%360-180
 a=swe.julday(year,12,17,0,swe.GREG_CAL)
 b=swe.julday(year,12,26,0,swe.GREG_CAL)
 assert distance(a)<0<distance(b)
 for _ in range(55):
  m=(a+b)/2
  if distance(m)<0:a=m
  else:b=m
 jd=(a+b)/2
 assert abs(distance(jd))<2e-7
 return jd
def star_ra(jd,name,motion=True):
 ra_hours,dec,mu_ra_cos,mu_dec=STARS[name]
 ra=ra_hours*15
 if motion:
  yrs=(jd-2451545)/365.25
  ra+=mu_ra_cos*yrs/3600000/cos(radians(dec))
  dec+=mu_dec*yrs/3600000
 t=(jd-2451545)/36525
 zeta=(2306.2181*t+.30188*t*t+.017998*t**3)/3600
 z=(2306.2181*t+1.09468*t*t+.018203*t**3)/3600
 th=radians((2004.3109*t-.42665*t*t-.041833*t**3)/3600)
 a=radians(ra+zeta);d=radians(dec)
 return (degrees(atan2(cos(d)*sin(a),
           cos(th)*cos(d)*cos(a)-sin(th)*sin(d)))+z)%360
def historical_solstices():
 rows=[]
 for year,label,ancient_day,ancient_ke,source in RECORDS:
  jd=winter(year)
  gy,gm,gd,h=swe.revjul(jd+LON_DADU/360,swe.GREG_CAL)
  day,idx=ganzhi(date(gy,gm,gd))
  assert ancient_day==day
  model_ke=h*100/24
  rows.append({"year":year,"historic_year_label":label,
   "historic_day":ancient_day,"historic_ke":ancient_ke,"source":source,
   "model_day":day,"cycle_index":idx,
   "LMT_Gregorian":f"{gy:04d}-{gm:02d}-{gd:02d}",
   "LMT_hour":h,"model_ke":model_ke,
   "model_minus_historic_minutes":(model_ke-ancient_ke)*14.4,
   "DeltaT_nominal_sec":swe.deltat(jd)*86400})
 assert [r["cycle_index"] for r in rows]==[34,39,44,49,55]
 assert abs(rows[-1]["model_ke"]-6.9880095310509205)<1e-6
 assert Fraction("55.0600")==55+Fraction(6,100)
 return rows
def fixedstars():
 rows=[]
 for year,old_circle,text in [(1280,365.2575,10.0),
                              (1598,365.2578,5.0392)]:
  jd=winter(year)
  ji=star_ra(jd,"gamma2_Sgr_Ji")
  dou=star_ra(jd,"phi_Sgr_Dou")
  solar_ji=((270-ji)%360)*old_circle/360
  solar_ji_nomotion=((270-star_ra(jd,"gamma2_Sgr_Ji",False))%360)*old_circle/360
  ji_dou=((dou-ji)%360)*old_circle/360
  ji_dou_nomotion=((star_ra(jd,"phi_Sgr_Dou",False)
                   -star_ra(jd,"gamma2_Sgr_Ji",False))%360)*old_circle/360
  sun_app=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][0]
  sun_nonut=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL|swe.FLG_NONUT)[0][0]
  rows.append({"year":year,"Gamma2_RA_deg":ji,"Phi_RA_deg":dou,
    "solar_to_Ji_olddeg":solar_ji,"solar_to_Ji_noPM_olddeg":solar_ji_nomotion,
    "Ji_to_Dou_RA_olddeg":ji_dou,"Ji_to_Dou_noPM_olddeg":ji_dou_nomotion,
    "historic_solar_Ji_olddeg":text,
    "historic_Yuan_red_Ji_width":10.4 if year==1280 else None,
    "solar_RA_apparent":sun_app,"solar_RA_nonutation":sun_nonut})
 assert abs(rows[0]["solar_to_Ji_olddeg"]-10.208028833936867)<1e-7
 assert abs(rows[1]["solar_to_Ji_olddeg"]-5.055262718630519)<1e-7
 assert abs(rows[0]["Ji_to_Dou_RA_olddeg"]-10.369281598547614)<1e-7
 return rows
def main():
 a=historical_solstices();b=fixedstars()
 print(json.dumps({
 "ancient_epoch":"气应55.0600日 = 己未index55 + 6/100 day = 6刻",
 "one_ke_minutes":14.4,
 "calendar":"Proleptic Gregorian; longitude 116.4E local mean solar time",
 "five_winters":a,"two_stars":b,
 "Yuan_1280_red_Ji_ancient_minus_modern":10.4-b[0]["Ji_to_Dou_RA_olddeg"],
 "Yuan_1280_red_Ji_noPM_bias":b[0]["Ji_to_Dou_noPM_olddeg"]-b[0]["Ji_to_Dou_RA_olddeg"],
 "caveats":["Year labels of Yuanshi164 predate named annual year; Yuanshi52 庚辰歲內 1280 is different from 卷164 庚辰 label 1279",
 "All historical times derive from shared Shoushi observation/model; not five independent observations",
 "Xuange red Ji width=10.4 old degrees; yellow Ji=9.59 is NOT comparable to equatorial RA separation",
 "Gamma/Phi stellar J2000 PM, IAU1976 mean precession, historical DeltaT and apparent frame remain systematic errors",
 "No ancient original printed folios examined; no remote Actions CI success claimed"
 ]},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
