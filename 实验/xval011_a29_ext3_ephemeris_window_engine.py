#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A29-EXT-3 event-boundary engine. Inputs to calc_ut are UT1 JD."""
from __future__ import annotations
from datetime import date,datetime,timedelta,timezone
import json,math
try:
 import swisseph as swe
except ImportError as exc:
 raise RuntimeError("Install pyswisseph==2.10.03") from exc
EPHE_FLAGS=swe.FLG_MOSEPH|swe.FLG_SPEED
SIDEREAL_MODE=swe.SIDM_LAHIRI
NAKSHATRAS=("Ashwini","Bharani","Krittika","Rohini","Mrigashira","Ardra","Punarvasu","Pushya","Ashlesha","Magha","Purva Phalguni","Uttara Phalguni","Hasta","Chitra","Swati","Vishakha","Anuradha","Jyeshtha","Mula","Purva Ashadha","Uttara Ashadha","Shravana","Dhanishtha","Shatabhisha","Purva Bhadrapada","Uttara Bhadrapada","Revati")
TITHI_EXCLUDED_TRAVEL=frozenset((1,4,6,8,9,12,14,15,30))
TRAVEL_NAKSHATRAS=frozenset(("Ashwini","Punarvasu","Anuradha","Mrigashira","Pushya","Revati","Hasta","Shravana","Dhanishtha"))
MOON_SIGN_QUALITY={0:"BEST",4:"BEST",8:"BEST",1:"MIDDLE",2:"MIDDLE",5:"MIDDLE",6:"MIDDLE",9:"MIDDLE",10:"MIDDLE",3:"LONG",7:"LONG",11:"LONG"}
JIANCHU=("建","除","满","平","定","执","破","危","成","收","开","闭")
JIANCHU_POS=frozenset(("建","开")); JIANCHU_NEG=frozenset(("平","收","闭","破"))
def wrap360(x): return x%360.0
def signed_angle_delta(x,r): return (x-r+180)%360-180
def jd_to_datetime_utc(jd):
 y,m,d,h=swe.revjul(jd,swe.GREG_CAL); return datetime(y,m,d,tzinfo=timezone.utc)+timedelta(seconds=round(h*3600))
def local_midnight_jd(day,tz=0.0): return swe.julday(day.year,day.month,day.day,0.0,swe.GREG_CAL)-tz/24
def calc_body(jd,body):
 v,flag=swe.calc_ut(jd,body,EPHE_FLAGS); return {"longitude":v[0],"latitude":v[1],"speed_longitude":v[3],"retflag":flag}
def ayanamsa_lahiri(jd):
 swe.set_sid_mode(SIDEREAL_MODE,0,0); return swe.get_ayanamsa_ut(jd)
def state_at(jd,lat=None,lon=None):
 sun,moon=calc_body(jd,swe.SUN),calc_body(jd,swe.MOON); A=ayanamsa_lahiri(jd)
 ss,ms=wrap360(sun["longitude"]-A),wrap360(moon["longitude"]-A)
 D=wrap360(moon["longitude"]-sun["longitude"]); U=wrap360(ss+ms); ni=int(ms/(360/27))
 out={"jd_ut1":jd,"ephemeris":"Moshier","return_flags":{"sun":sun["retflag"],"moon":moon["retflag"]},"sun":sun,"moon":moon,"ayanamsa_lahiri":A,"sun_sidereal":ss,"moon_sidereal":ms,"elongation":D,"tithi":int(D//12)+1,"karana_half_tithi_slot":int(D//6),"nakshatra27_index0":ni,"nakshatra27":NAKSHATRAS[ni],"yoga27_index0":int(U/(360/27)),"picatrix_equal_q28_index0":int(wrap360(moon["longitude"])/(360/28)),"moon_tropical_sign0":int(moon["longitude"]//30),"moon_sidereal_sign0":int(ms//30),"waxing_half":D<180}
 if lat is not None and lon is not None:
  _,ascmc=swe.houses(jd,lat,lon,b"W"); asc=ascmc[0]; asi=int(asc//30)
  out.update({"ascendant_tropical":asc,"ascendant_whole_sign0":asi,"moon_whole_sign_house":((int(moon["longitude"]//30)-asi)%12)+1})
 return out
def find_periodic_crossings(fn,start,end,width,offset=0.0,step_days=0.25,name="ANGLE",tol_seconds=0.5):
 if end<=start or width<=0 or step_days<=0: raise ValueError("invalid interval/width/step")
 n=max(1,math.ceil((end-start)/step_days)); ts=[start+(end-start)*i/n for i in range(n+1)]
 raw=[wrap360(fn(t)) for t in ts]; u=[raw[0]]
 for i in range(1,len(raw)): u.append(u[-1]+signed_angle_delta(raw[i],raw[i-1]))
 roots=[]; tol=tol_seconds/86400
 for i in range(n):
  a,b=u[i],u[i+1]
  if abs(b-a)<1e-12: continue
  ks=range(math.floor((a-offset)/width)+1,math.floor((b-offset+1e-10)/width)+1) if b>a else range(math.ceil((a-offset)/width)-1,math.ceil((b-offset-1e-10)/width)-1,-1)
  for k in ks:
   target=offset+k*width
   if not min(a,b)-1e-10<=target<=max(a,b)+1e-10: continue
   lo,hi=ts[i],ts[i+1]; ar,au=raw[i],a; inc=b>a
   for _ in range(80):
    if hi-lo<=tol: break
    mid=(lo+hi)/2; mu=au+signed_angle_delta(wrap360(fn(mid)),ar)
    if (mu<target)==inc: lo=mid
    else: hi=mid
   roots.append({"name":name,"jd_ut1":(lo+hi)/2,"boundary_index":k,"boundary_deg":wrap360(target),"width_deg":width,"tolerance_seconds":tol_seconds})
 return roots
def find_station_roots(body,start,end,step_days=0.25,tol_seconds=1):
 n=max(1,math.ceil((end-start)/step_days)); ts=[start+(end-start)*i/n for i in range(n+1)]
 vs=[calc_body(t,body)["speed_longitude"] for t in ts]; out=[]
 for i in range(n):
  a,b=vs[i],vs[i+1]
  if a==0 or a*b<0:
   lo,hi=ts[i],ts[i+1]
   for _ in range(80):
    if hi-lo<=tol_seconds/86400: break
    mid=(lo+hi)/2; v=calc_body(mid,body)["speed_longitude"]
    if (v<0)==(a<0): lo=mid
    else: hi=mid
   out.append({"name":f"STATION_{body}","jd_ut1":(lo+hi)/2})
 return out
def sunrise_for_local_date(day,lat,lon,tz):
 midnight=local_midnight_jd(day,tz); gp=(lon,lat,0.0)
 ret,t=swe.rise_trans(midnight-.25,swe.SUN,swe.CALC_RISE,gp,0,15,swe.FLG_MOSEPH); sr=t[0]
 if ret<0 or not midnight-1e-7<=sr<midnight+1-1e-7:
  ret,t=swe.rise_trans(midnight+.1,swe.SUN,swe.CALC_RISE,gp,0,15,swe.FLG_MOSEPH); sr=t[0]
 return sr if ret>=0 and midnight-1e-7<=sr<midnight+1-1e-7 else None
def local_day_boundary_roots(start,end,lat,lon,local_tz,beijing_tz=8):
 out=[]
 d0=(jd_to_datetime_utc(start)+timedelta(hours=beijing_tz)).date()-timedelta(days=1)
 d1=(jd_to_datetime_utc(end)+timedelta(hours=beijing_tz)).date()+timedelta(days=1)
 d=d0
 while d<=d1:
  x=local_midnight_jd(d,beijing_tz)
  if start<x<end: out.append({"name":"CHINESE_BEIJING_MIDNIGHT","jd_ut1":x,"beijing_date":d.isoformat()})
  d+=timedelta(days=1)
 d0=(jd_to_datetime_utc(start)+timedelta(hours=local_tz)).date()-timedelta(days=1)
 d1=(jd_to_datetime_utc(end)+timedelta(hours=local_tz)).date()+timedelta(days=1); d=d0
 while d<=d1:
  x=local_midnight_jd(d,local_tz)
  if start<x<end: out.append({"name":"LOCAL_CIVIL_MIDNIGHT","jd_ut1":x,"local_date":d.isoformat()})
  sr=sunrise_for_local_date(d,lat,lon,local_tz)
  if sr is not None and start<sr<end: out.append({"name":"LOCAL_SUNRISE","jd_ut1":sr,"local_date":d.isoformat()})
  d+=timedelta(days=1)
 return out
def panchanga_day(jd,lat,lon,tz):
 d=(jd_to_datetime_utc(jd)+timedelta(hours=tz)).date(); sr=sunrise_for_local_date(d,lat,lon,tz)
 if sr is None: return None
 if jd<sr: d-=timedelta(days=1); sr=sunrise_for_local_date(d,lat,lon,tz)
 return None if sr is None else {"local_date":d.isoformat(),"sunrise_jd_ut1":sr,"weekday_sunday0":(d.weekday()+1)%7}
def chinese_day_state(jd,beijing_tz=8):
 d=(jd_to_datetime_utc(jd)+timedelta(hours=beijing_tz)).date()
 # GB/T 33661-2017 §6.3.2: Beijing 1949-10-01 is 甲子.
 jdn=math.floor(local_midnight_jd(d,beijing_tz)+1); gz=(jdn+49)%60; db=gz%12
 sun=calc_body(jd,swe.SUN)["longitude"]; sector=math.floor(wrap360(sun-315)/30); mb=(sector+2)%12
 ji=(db-mb)%12; jn=JIANCHU[ji]; veto=[]
 if jn in JIANCHU_NEG: veto.append("建除:"+jn)
 if db==5: veto.append("日支:巳")
 pos=["建除:"+jn] if jn in JIANCHU_POS else []
 unresolved=["天德","月德","天德合","月德合","天赦","天愿","月恩","四相","时德","王日","驿马","天马","吉期","天喜","劫煞","灾煞","月煞","月刑","月厌","大时","天吏","天贼","四废","五墓","往亡"]
 return {"local_date":d.isoformat(),"jdn":jdn,"sexagenary_day_index0":gz,"day_branch_index0":db,"month_general_branch_index0":mb,"jianchu_index0":ji,"jianchu":jn,"known_positive_markers":pos,"known_vetoes":veto,"unresolved_markers":unresolved,"status":"KNOWN_VETO" if veto else ("PARTIAL_POSITIVE" if pos else "UNRESOLVED")}
def indian_disha_shula(direction,weekday,nak):
 rules={"east":("Jyeshtha",{1,6}),"south":("Purva Bhadrapada",{4}),"west":("Rohini",{0,5}),"north":("Uttara Phalguni",{2,3})}
 n,w=rules[direction.lower()]; return nak==n or weekday in w
def indian_tithi_direction(t):
 if t==30: return "northeast"
 p=(t-1)%15+1
 return {1:"east",9:"east",3:"southeast",11:"southeast",5:"south",13:"south",4:"southwest",12:"southwest",6:"west",14:"west",7:"northwest",15:"northwest",2:"north",10:"north",8:"northeast"}[p]
def indian_tithi_direction_conflict(t,direction):
 compass=("north","northeast","east","southeast","south","southwest","west","northwest"); d=direction.lower()
 if d not in compass: raise ValueError("use one of eight compass directions")
 return indian_tithi_direction(t) in {d,compass[(compass.index(d)-2)%8]}
def indian_v54_daypart_allowed(direction,daypart):
 barred={"east":"dawn","west":"twilight","north":"midnight","south":"abhijit"}; d=direction.lower()
 if d not in barred: raise ValueError("direction must be east/south/west/north")
 return daypart.lower()!=barred[d]
def indian_v24_residues(t,nak,weekday):
 n=t+nak+1+weekday+1; return {"sum_1based":n,"mod7":n%7,"mod8":n%8,"mod3":n%3}
def indian_v25_sun_moon_star_residue(sun_nak,moon_nak): return ((moon_nak-sun_nak)%27+1)%7
def indian_v26_himvara_remainder(sun_nak,moon_nak,tithi,weekday):
 return ((moon_nak-sun_nak)%27+1+(tithi-1)%15+1+weekday+1)%9
def indian_travel_state(jd,lat,lon,tz,direction=None):
 s=state_at(jd); day=panchanga_day(jd,lat,lon,tz); t=s["tithi"]; nak=s["nakshatra27"]
 out={"tithi":t,"tithi_allowed_by_v11_9":t not in TITHI_EXCLUDED_TRAVEL,"nakshatra":nak,"nakshatra_allowed_by_v11_9":nak in TRAVEL_NAKSHATRAS,"v11_9_base_candidate":t not in TITHI_EXCLUDED_TRAVEL and nak in TRAVEL_NAKSHATRAS,"moon_sidereal_sign0":s["moon_sidereal_sign0"],"moon_sign_quality_v11_8":MOON_SIGN_QUALITY[s["moon_sidereal_sign0"]],"panchanga_day":day}
 if day and direction: out.update({"direction":direction,"disha_shula_v11_10":indian_disha_shula(direction,day["weekday_sunday0"],nak)})
 return out
def greek_travel_partial_state(jd,lat,lon):
 s=state_at(jd,lat,lon)
 return {"ascendant_whole_sign0":s["ascendant_whole_sign0"],"moon_whole_sign_house":s["moon_whole_sign_house"],"moon_increasing":s["waxing_half"],"unambiguous_v21_checks":{"moon_not_6th_or_12th":s["moon_whole_sign_house"] not in (6,12),"moon_increasing":s["waxing_half"]},"unresolved":["Mercury under Sun rays threshold","malefic/benefic aspect orb contract","meaning of falling","traditional ruler/sect/destination-house details"]}
def build_event_boundaries(start,end,lat,lon,tz):
 body=lambda jd,b:calc_body(jd,b)["longitude"]
 phase=lambda jd:wrap360(body(jd,swe.MOON)-body(jd,swe.SUN))
 ms=lambda jd:wrap360(body(jd,swe.MOON)-ayanamsa_lahiri(jd))
 ss=lambda jd:wrap360(body(jd,swe.SUN)-ayanamsa_lahiri(jd))
 yoga=lambda jd:wrap360(body(jd,swe.SUN)+body(jd,swe.MOON)-2*ayanamsa_lahiri(jd))
 asc=lambda jd:swe.houses(jd,lat,lon,b"W")[1][0]
 r=[]
 r+=find_periodic_crossings(phase,start,end,12,name="TITHI_12")
 r+=find_periodic_crossings(phase,start,end,6,name="KARANA_6")
 r+=find_periodic_crossings(ms,start,end,360/27,name="NAKSHATRA_27")
 r+=find_periodic_crossings(ss,start,end,360/27,name="SUN_NAKSHATRA_27")
 r+=find_periodic_crossings(yoga,start,end,360/27,name="YOGA_27")
 r+=find_periodic_crossings(ms,start,end,30,name="MOON_SIDEREAL_SIGN")
 r+=find_periodic_crossings(ss,start,end,30,name="SUN_SIDEREAL_SIGN")
 r+=find_periodic_crossings(lambda jd:body(jd,swe.MOON),start,end,360/28,name="PICATRIX_EQUAL_Q28")
 r+=find_periodic_crossings(lambda jd:body(jd,swe.MOON),start,end,30,name="MOON_TROPICAL_SIGN")
 r+=find_periodic_crossings(lambda jd:body(jd,swe.SUN),start,end,30,name="SUN_TROPICAL_SIGN")
 r+=find_periodic_crossings(lambda jd:body(jd,swe.SUN),start,end,30,offset=315,name="CHINESE_SOLAR_MONTH_BOUNDARY")
 r+=find_periodic_crossings(asc,start,end,30,step_days=.01,name="ASC_WHOLE_SIGN")
 for b,label in ((swe.MERCURY,"MERCURY"),(swe.MARS,"MARS"),(swe.SATURN,"SATURN")):
  rel=lambda jd,body_id=b:wrap360(body(jd,swe.MOON)-body(jd,body_id))
  r+=find_periodic_crossings(rel,start,end,90,name="MOON_ASPECT_"+label)
  for st in find_station_roots(b,start,end): st["name"]="STATION_"+label; r.append(st)
 r+=local_day_boundary_roots(start,end,lat,lon,tz,8)
 return sorted(r,key=lambda x:x["jd_ut1"])
def partition_interval(start,end,roots,lat,lon,tz):
 raw=[start]+sorted(x["jd_ut1"] for x in roots if start<x["jd_ut1"]<end)+[end]; cuts=[]
 for x in raw:
  if not cuts or (x-cuts[-1])*86400>.5: cuts.append(x)
 out=[]
 for a,b in zip(cuts,cuts[1:]):
  m=(a+b)/2
  out.append({"start_jd_ut1":a,"end_jd_ut1":b,"duration_minutes":(b-a)*1440,"midpoint_state":state_at(m,lat,lon),"indian_travel_partial":indian_travel_state(m,lat,lon,tz),"greek_travel_partial":greek_travel_partial_state(m,lat,lon),"chinese_travel_partial":chinese_day_state(m,8)})
 return out
def audit_window(start,hours,lat,lon,tz):
 end=start+hours/24; roots=build_event_boundaries(start,end,lat,lon,tz); seg=partition_interval(start,end,roots,lat,lon,tz)
 return {"engine":"XVAL-011-A29-EXT-3","time_scale_input":"UT1","ephemeris":"Swiss Ephemeris Moshier (FLG_MOSEPH|FLG_SPEED)","ayanamsa":"Lahiri","location":{"latitude":lat,"longitude":lon,"local_fixed_utc_offset_hours":tz},"calendar_time_contracts":{"Indian":"local sunrise + supplied fixed offset","Chinese":"Beijing UTC+8","Greek":"geographic coordinates + UT1"},"start_utc":jd_to_datetime_utc(start).isoformat(),"end_utc":jd_to_datetime_utc(end).isoformat(),"root_count":len(roots),"segment_count":len(seg),"root_tolerance_seconds":.5,"roots":roots,"segments":seg,"limitations":["Moshier is not a JPL-file ephemeris run","0.5s is numerical tolerance, not model accuracy","UTC without DUT1 is not silently converted","fixed offsets do not support DST","Lahiri is not universal","Q28 is not actual unequal Manazil","Chinese day-god formulas incomplete","Greek combustion/aspect/falling unresolved","Arabic Or5591 travel rows not transcribed"]}
if __name__=="__main__":
 start=swe.julday(2026,12,16,0,swe.GREG_CAL); print(json.dumps(audit_window(start,48,39.9042,116.4074,8),ensure_ascii=False,indent=2))
