#!/usr/bin/env python3
# coding: utf-8
"""P228 east-horizon ecliptic ascendant: independent vector geometry vs Swiss.
IMPORTANT: The fixed +90deg/+15deg per true solar hour is only a TEST PROXY,
not a confirmed historical Xing Yunlu function. No historical chart dated.
Python3 with pyswisseph==2.10.03.
"""
import math,json,swisseph as swe
EPS=23.43928
sin=lambda a:math.sin(math.radians(a))
cos=lambda a:math.cos(math.radians(a))
def cdiff(a,b):return (a-b+180)%360-180
def solar_ra(l):return math.degrees(math.atan2(cos(EPS)*sin(l),cos(l)))%360
def geometric_asc(armc,latitude,eps=EPS):
  th,ph,ob=map(math.radians,(armc,latitude,eps))
  A=math.cos(ph)*math.cos(th)
  B=math.cos(ph)*math.sin(th)*math.cos(ob)+math.sin(ph)*math.sin(ob)
  u=math.atan2(-A,B)
  east=lambda x:-math.sin(th)*math.cos(x)+math.cos(th)*math.sin(x)*math.cos(ob)
  if east(u)<0:u+=math.pi
  return math.degrees(u)%360
def swiss(armc,latitude):return swe.houses_armc(armc,latitude,EPS,b'E')[1][0]
def approx(l,h):return (l+90+15*h)%360
def zodiac_sector(l):return int((l%360)//30)
rows=[]
for l in (0,45,90,135,180,225,270,315):
  for h in (-6,-3,0,3,6):
    armc=(solar_ra(l)+15*h)%360
    for ph in (0,20,40,55):
      true=geometric_asc(armc,ph); reference=swiss(armc,ph)
      fixed=approx(l,h)
      assert abs(cdiff(true,reference))<1e-9
      rows.append(dict(sun_longitude=l,solar_hour_offset=h,latitude=ph,asc=true,
                       proxy=fixed,delta=cdiff(true,fixed),
                       differs_in_30deg_sign=zodiac_sector(true)!=zodiac_sector(fixed)))
assert len(rows)==160
def get(l,h,phi):
  return next(r for r in rows if r["sun_longitude"]==l and
   r["solar_hour_offset"]==h and r["latitude"]==phi)
noon={str(l):{str(phi):round(get(l,0,phi)["asc"],6) for phi in(0,20,40,55)}
      for l in(0,90,180,270)}
assert abs(get(0,0,40)["asc"]-108.457696)<1e-6
assert abs(get(180,0,40)["asc"]-251.542304)<1e-6
assert abs(get(0,0,55)["asc"]-119.600231)<1e-6
sign_stat={str(phi):{"mismatch_n":sum(r["differs_in_30deg_sign"] for r in rows if r["latitude"]==phi),
    "n":40,"max_abs_error_deg":round(max(abs(r["delta"]) for r in rows if r["latitude"]==phi),6)}
    for phi in(0,20,40,55)}
assert [sign_stat[str(p)]["mismatch_n"] for p in(0,20,40,55)]==[4,7,17,22]
# Same 午时 (11-13 true-solar hours) can cross a physical zodiac boundary.
midday=[round(geometric_asc((solar_ra(0)+15*h)%360,40),6) for h in(-1,0,1)]
assert zodiac_sector(midday[0])==3 and zodiac_sector(midday[2])==4
# 12-branch ring: east 卯=3, hour 午=6, month general 巳=5 / 辰=4
branch_res={"巳加午取卯":(5+3-6)%12,"辰加午取卯":(4+3-6)%12}
assert branch_res=={"巳加午取卯":2,"辰加午取卯":1}
# Yano 1997 Chinese textual III.6 two oblique ascensions inverse latitudes.
def inverse_oblique_lat(lon,asc_deg,eps=23+50/60):
  er=math.radians(eps); l=math.radians(lon)
  alpha=math.degrees(math.atan2(math.cos(er)*math.sin(l),math.cos(l)))%360
  delta=math.degrees(math.asin(math.sin(er)*math.sin(l)))
  return math.degrees(math.atan(math.sin(math.radians(alpha-asc_deg))/
                               math.tan(math.radians(delta))))
phA=inverse_oblique_lat(42,23+54/60)
phB=inverse_oblique_lat(72,54+37/60)
assert abs(phA-43.71412)<0.0001 and abs(phB-33.23366)<0.0001
# Ideal sunrise: center Sun at zero geometric altitude, no atmosphere/refraction.
def daylength_hours(phi,delta):
  q=-math.tan(math.radians(phi))*math.tan(math.radians(delta))
  if q< -1:return "POLAR_DAY"
  if q> 1:return "POLAR_NIGHT"
  return 2*math.degrees(math.acos(q))/15
sunrise40_summer=12-daylength_hours(40,EPS)/2
sunrise40_winter=12-daylength_hours(40,-EPS)/2
assert abs(sunrise40_summer-4.5778)<0.0001
assert abs(sunrise40_winter-7.4222)<0.0001
assert daylength_hours(70,EPS)=="POLAR_DAY"
assert daylength_hours(70,-EPS)=="POLAR_NIGHT"
print(json.dumps({
 "status":"PASS_MODERN_GEOMETRY_AND_HISTORICAL_INPUT_ALGEBRA_NOT_HISTORICAL_IDENTITY",
 "swe_version":swe.version,"eps_deg":EPS,"grid_cases":len(rows),
 "analytic_swiss_absdiff_tolerance_deg":1e-9,
 "solar_equinox_solstice_noon_longitudes":noon,"proxy_sign_test":sign_stat,
 "same_MAO_hour_11_12_13_sun0_phi40":midday,
 "branch_outputs":branch_res,"Yano_oblique_inverse_phi1_deg":phA,
 "Yano_oblique_inverse_phi2_deg":phB,"difference_phi_deg":phA-phB,
 "ideal_phi40_summer_sunrise":sunrise40_summer,
 "ideal_phi40_winter_sunrise":sunrise40_winter,
 "ideal_phi70_summer":daylength_hours(70,EPS),
 "ideal_phi70_winter":daylength_hours(70,-EPS),
 "frozen_P226_seven_changed":False,"S1_raw_chinese_Arabic_original":0,
 "E3_historical_independent_birth":0,"E4_actual_birth_chart":0,
 "E5_1383_to_1599_specific_mathematical_transmission":"OPEN",
 "remote_CI":"NOT_RUN"
 },ensure_ascii=False,indent=2))
