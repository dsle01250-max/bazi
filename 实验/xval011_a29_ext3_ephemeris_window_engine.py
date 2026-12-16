#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A29-EXT-3 event-boundary engine. Inputs to calc_ut are UT1 JD."""
from __future__ import annotations
from datetime import date,datetime,timedelta,timezone
from collections import Counter
import json,math
try:
 import swisseph as swe
except ImportError as exc:
 raise RuntimeError("Install pyswisseph==2.10.3.2") from exc
EPHE_FLAGS=swe.FLG_MOSEPH|swe.FLG_SPEED
SIDEREAL_MODE=swe.SIDM_LAHIRI
NAKSHATRAS=("Ashwini","Bharani","Krittika","Rohini","Mrigashira","Ardra","Punarvasu","Pushya","Ashlesha","Magha","Purva Phalguni","Uttara Phalguni","Hasta","Chitra","Swati","Vishakha","Anuradha","Jyeshtha","Mula","Purva Ashadha","Uttara Ashadha","Shravana","Dhanishtha","Shatabhisha","Purva Bhadrapada","Uttara Bhadrapada","Revati")
TITHI_EXCLUDED_TRAVEL=frozenset((1,4,6,8,9,12,14,15,19,21,23,24,27,29,30))
TRAVEL_NAKSHATRAS=frozenset(("Ashwini","Punarvasu","Anuradha","Mrigashira","Pushya","Revati","Hasta","Shravana","Dhanishtha"))
MOON_SIGN_QUALITY={0:"BEST",4:"BEST",8:"BEST",1:"MIDDLE",2:"MIDDLE",5:"MIDDLE",6:"MIDDLE",9:"MIDDLE",10:"MIDDLE",3:"LONG",7:"LONG",11:"LONG"}
# Muhurta Cintamani 11.11 classes; membership cross-checked against ch.2.2-8.
NAKSHATRA_GROUPS={
 "DHRUVA":frozenset(("Rohini","Uttara Phalguni","Uttara Ashadha","Uttara Bhadrapada")),
 "MISHRA":frozenset(("Krittika","Vishakha")),
 "TIKSHNA":frozenset(("Ardra","Ashlesha","Jyeshtha","Mula")),
 "LAGHU":frozenset(("Ashwini","Pushya","Hasta")),
 "MITRA":frozenset(("Mrigashira","Chitra","Anuradha","Revati")), # Mridu/Maitra class
 "UGRA":frozenset(("Bharani","Magha","Purva Phalguni","Purva Ashadha","Purva Bhadrapada")),
 "CHARA":frozenset(("Punarvasu","Swati","Shravana","Dhanishtha","Shatabhisha"))}
YATRA_DAYPART_BANS={"forenoon":frozenset(("DHRUVA","MISHRA")),"midday":frozenset(("TIKSHNA",)),
 "afternoon":frozenset(("LAGHU",)),"first_night":frozenset(("MITRA",)),
 "midnight":frozenset(("UGRA",)),"end_night":frozenset(("CHARA",))}
YATRA_ALL_TIME_GOOD=frozenset(("Shravana","Hasta","Pushya","Mrigashira"))
NADI_FORBIDDEN_COUNTS={"Purva Phalguni":16,"Purva Ashadha":16,"Purva Bhadrapada":16,
 "Krittika":21,"Magha":11,"Bharani":7,"Swati":14,"Vishakha":14,"Jyeshtha":14,"Ashlesha":14}
PADA_FORBIDDEN_MAIN={"Krittika":frozenset((1,2)),"Magha":frozenset((1,2)),"Swati":frozenset((1,2)),
 "Chitra":frozenset((3,4)),"Ashlesha":frozenset((3,4)),"Bharani":frozenset((3,4))}
PADA_FORBIDDEN_USANAS=frozenset(("Swati","Magha"))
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
 if not 1<=t<=30 or not 0<=nak<27 or not 0<=weekday<7: raise ValueError("V24 expects Tithi 1..30, Nakshatra index 0..26, weekday index 0..6")
 n=t+(nak+1)+(weekday+1); r7,r8,r3=n%7,n%8,n%3
 return {"sum_1based":n,"mod7":r7,"mod8":r8,"mod3":r3,"great_grief":r7==0,"wealth_loss":r8==0,"death":r3==0,"all_three_nonzero":r7!=0 and r8!=0 and r3!=0}
def indian_v25_sun_moon_star_residue(sun_nak,moon_nak):
 if not 0<=sun_nak<27 or not 0<=moon_nak<27: raise ValueError("Nakshatra indices must be 0..26")
 count=(moon_nak-sun_nak)%27+1
 return (count-1)%7+1 # source labels 1..7; exact multiples are labelled 7
def indian_v25_classify(sun_nak,moon_nak):
 r=indian_v25_sun_moon_star_residue(sun_nak,moon_nak)
 return {"remainder_1_to_7":r,"class":"MAHADALA_UNFAVOURABLE" if r in (2,7) else "WANDERING" if r in (3,6) else "NOT_FLAGGED_BY_VERSE"}
def indian_v26_himvara_remainder(sun_nak,moon_nak,tithi,weekday):
 if not 0<=sun_nak<27 or not 0<=moon_nak<27 or not 1<=tithi<=15 or not 0<=weekday<7: raise ValueError("V26 expects Nakshatra indices 0..26, Paksha Tithi 1..15 and weekday index 0..6")
 return ((moon_nak-sun_nak)%27+1+tithi+weekday+1)%9
def indian_v26_himvara_remainder_one_based(sun_nak,moon_nak,tithi,weekday):
 return (indian_v26_himvara_remainder(sun_nak,moon_nak,tithi,weekday)-1)%9+1
def indian_v26_classify(sun_nak,moon_nak,tithi,weekday,variant="euclidean_0_to_8"):
 r=indian_v26_himvara_remainder(sun_nak,moon_nak,tithi,weekday)
 if variant=="one_based_1_to_9": r=(r-1)%9+1
 elif variant!="euclidean_0_to_8": raise ValueError("unknown V26 remainder convention")
 return {"remainder":r,"variant":variant,"himvara_very_favourable":r==7}
def indian_birth_tara(birth_nak_index0,current_nak_index0):
 if not 0<=birth_nak_index0<27 or not 0<=current_nak_index0<27: raise ValueError("Nakshatra indices must be 0..26")
 distance=(current_nak_index0-birth_nak_index0)%27+1; tara=((distance-1)%9)+1
 return {"inclusive_distance":distance,"tara_position":tara,"allowed_by_v11_8":tara not in (1,3,5,7)}
def indian_nakshatra_group(nak):
 for group,stars in NAKSHATRA_GROUPS.items():
  if nak in stars:return group
 raise ValueError("Nakshatra is not in the source-typed 27-star group table: "+str(nak))
def indian_yatra_daypart_allowed(nak,daypart):
 d=daypart.lower().replace(" ","_")
 if d not in YATRA_DAYPART_BANS: raise ValueError("unknown daypart: "+str(daypart))
 if nak in YATRA_ALL_TIME_GOOD:return True
 return indian_nakshatra_group(nak) not in YATRA_DAYPART_BANS[d]
def indian_yatra_pada_allowed(nak,pada,authority="main"):
 if not 1<=pada<=4: raise ValueError("Pada must be 1..4")
 a=authority.lower()
 if a not in ("main","ushanas"): raise ValueError("authority must be main or ushanas")
 if a=="ushanas" and nak in PADA_FORBIDDEN_USANAS:return False
 return pada not in PADA_FORBIDDEN_MAIN.get(nak,frozenset())
def audit_yatra_discrete_rules():
 daypart_rows={d:sum(not indian_yatra_daypart_allowed(n,d) for n in NAKSHATRAS) for d in YATRA_DAYPART_BANS}
 birth_counts=Counter(); birth_candidate_counts=Counter()
 for b in range(27):
  for c in range(27): birth_counts[indian_birth_tara(b,c)["allowed_by_v11_8"]]+=1
  birth_candidate_counts[sum(indian_birth_tara(b,NAKSHATRAS.index(n))["allowed_by_v11_8"] for n in TRAVEL_NAKSHATRAS)]+=1
 v24=Counter()
 for t in range(1,31):
  for n in range(27):
   for w in range(7):
    r=indian_v24_residues(t,n,w); v24[(r["great_grief"],r["wealth_loss"],r["death"])]+=1
 v25=Counter()
 for s in range(27):
  for m in range(27):v25[indian_v25_sun_moon_star_residue(s,m)]+=1
 v26_zero=Counter(); v26_one=Counter(); v26_target_intersection=0
 for s in range(27):
  for m in range(27):
   for t in range(1,16):
    for w in range(7):
     r=indian_v26_himvara_remainder(s,m,t,w); r1=(r-1)%9+1
     v26_zero[r]+=1; v26_one[r1]+=1
     if r==7 and r1==7:v26_target_intersection+=1
 main_pada=sum(not indian_yatra_pada_allowed(n,p,"main") for n in NAKSHATRAS for p in range(1,5))
 ushanas_pada=sum(not indian_yatra_pada_allowed(n,p,"ushanas") for n in NAKSHATRAS for p in range(1,5))
 return {
  "v11_9_tithi_filter":{"domain":30,"excluded":sorted(TITHI_EXCLUDED_TRAVEL),"excluded_count":len(TITHI_EXCLUDED_TRAVEL),"allowed_count":30-len(TITHI_EXCLUDED_TRAVEL),"dark_pratipada_16_allowed":16 not in TITHI_EXCLUDED_TRAVEL},
  "v11_8_birth_tara":{"domain_states":729,"allowed_states":birth_counts[True],"forbidden_states":birth_counts[False],"bad_tara_positions":[1,3,5,7],"travel_candidate_stars_per_birth_chart":{str(k):v for k,v in sorted(birth_candidate_counts.items())},"candidate_pair_states":27*len(TRAVEL_NAKSHATRAS),"candidate_pairs_allowed":sum(k*v for k,v in birth_candidate_counts.items())},
  "v11_11_daypart":{"domain_states":27*len(YATRA_DAYPART_BANS),"forbidden_states":sum(daypart_rows.values()),"allowed_states":27*len(YATRA_DAYPART_BANS)-sum(daypart_rows.values()),"forbidden_by_daypart":daypart_rows,"all_time_good_exceptions":sorted(YATRA_ALL_TIME_GOOD)},
  "v11_12_nadi":{"source_count_by_nakshatra":NADI_FORBIDDEN_COUNTS,"covered_nakshatras":len(NADI_FORBIDDEN_COUNTS),"sum_of_listed_nadi_counts":sum(NADI_FORBIDDEN_COUNTS.values()),"status":"INTERVAL_ORIGIN_AND_NADI_CLOCK_CONTRACT_OPEN"},
  "v11_13_pada":{"domain_states":27*4,"main_authority_forbidden":main_pada,"ushanas_authority_forbidden":ushanas_pada,"main_forbidden_map":{k:sorted(v) for k,v in PADA_FORBIDDEN_MAIN.items()},"ushanas_full_star_veto":sorted(PADA_FORBIDDEN_USANAS)},
  "v11_24_residue":{"domain_states":30*27*7,"pattern_counts":{"all_nonzero":v24[(False,False,False)],"mod7_only":v24[(True,False,False)],"mod8_only":v24[(False,True,False)],"mod3_only":v24[(False,False,True)],"mod7_and_mod8":v24[(True,True,False)],"mod7_and_mod3":v24[(True,False,True)],"mod8_and_mod3":v24[(False,True,True)],"all_three_zero":v24[(True,True,True)]}},
  "v11_25_mod7":{"domain_states":27*27,"remainder_counts_1_to_7":{str(k):v25[k] for k in range(1,8)},"mahādala_unfavourable":v25[2]+v25[7],"wandering":v25[3]+v25[6],"not_flagged_by_verse":v25[1]+v25[4]+v25[5]},
  "v11_26_himvara_mod9":{"domain_states":27*27*15*7,"remainder_counts_euclidean_0_to_8":{str(k):v26_zero[k] for k in range(9)},"remainder_counts_one_based_1_to_9":{str(k):v26_one[k] for k in range(1,10)},"euclidean_remainder_7_favourable":v26_zero[7],"one_based_remainder_7_favourable":v26_one[7],"remainder_7_hit_intersection":v26_target_intersection,"remainder_7_mask_invariant":v26_zero[7]==v26_one[7]==v26_target_intersection,"status":"FULL_LABEL_ORIGIN_OPEN; TARGET_7_MASK_INVARIANT"}
 }

def indian_travel_state(jd,lat,lon,tz,direction=None,birth_nakshatra=None,daypart=None):
 s=state_at(jd); day=panchanga_day(jd,lat,lon,tz); t=s["tithi"]; nak=s["nakshatra27"]
 out={"tithi":t,"tithi_allowed_by_v11_9":t not in TITHI_EXCLUDED_TRAVEL,"nakshatra":nak,"nakshatra_allowed_by_v11_9":nak in TRAVEL_NAKSHATRAS,"v11_9_base_candidate":t not in TITHI_EXCLUDED_TRAVEL and nak in TRAVEL_NAKSHATRAS,"moon_sidereal_sign0":s["moon_sidereal_sign0"],"moon_sign_quality_v11_8":MOON_SIGN_QUALITY[s["moon_sidereal_sign0"]],"panchanga_day":day}
 if day and direction: out.update({"direction":direction,"disha_shula_v11_10":indian_disha_shula(direction,day["weekday_sunday0"],nak)})
 if birth_nakshatra is not None:
  b=NAKSHATRAS.index(birth_nakshatra); bt=indian_birth_tara(b,s["nakshatra27_index0"])
  out.update({"birth_nakshatra":birth_nakshatra,"birth_tara_v11_8":bt,
              "nakshatra_allowed_by_v11_8_9":out["nakshatra_allowed_by_v11_9"] and bt["allowed_by_v11_8"]})
 if daypart is not None:
  out.update({"daypart":daypart,"daypart_allowed_by_v11_11":indian_yatra_daypart_allowed(nak,daypart)})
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

# --- Additional source-grounded Yatra operators (Muhurta Chintamani ch.11) ---
GHATA_MOON_HOUSE_BY_BIRTH_RASHI=(1,5,9,2,6,10,3,7,4,8,11,12)
GHATA_NAKSHATRA_BY_BIRTH_RASHI=("Krittika","Chitra","Shatabhisha","Magha","Dhanishtha","Ardra","Mula","Rohini","Purva Bhadrapada","Magha","Mula","Purva Bhadrapada")
GHATA_PADA_BY_BIRTH_RASHI=(1,2,3,3,1,3,2,4,3,4,4,3)
GHATA_TITHI_CLASS_BY_BIRTH_RASHI=("Nanda","Purna","Bhadra","Bhadra","Jaya","Purna","Rikta","Nanda","Jaya","Rikta","Jaya","Purna")
GHATA_WEEKDAY_BY_BIRTH_RASHI=(0,6,1,3,6,6,4,5,5,2,4,5)
GHATA_LAGNA_BY_BIRTH_RASHI=(0,1,3,6,9,11,5,7,8,10,2,4)
GHATA_NAKSHATRA_ALT_BY_BIRTH_RASHI=("Magha","Hasta","Swati","Anuradha","Mula","Shravana","Shatabhisha","Revati","Bharani","Rohini","Ardra","Ashlesha")
YATRA_PATHS={
 "DHARMA":frozenset(("Ashwini","Pushya","Ashlesha","Dhanishtha","Shatabhisha","Vishakha","Anuradha")),
 "ARTHA":frozenset(("Bharani","Purva Bhadrapada","Jyeshtha","Shravana","Punarvasu","Magha","Swati")),
 "KAMA":frozenset(("Krittika","Ardra","Uttara Bhadrapada","Chitra","Mula","Abhijit","Purva Phalguni")),
 "MOKSHA":frozenset(("Rohini","Purva Ashadha","Mrigashira","Revati","Uttara Ashadha","Uttara Phalguni","Hasta"))}
YATRA_PATH_COMPATIBILITY={"DHARMA":frozenset(("ARTHA","MOKSHA")),"ARTHA":frozenset(("DHARMA","MOKSHA")),"KAMA":frozenset(("DHARMA","MOKSHA","ARTHA")),"MOKSHA":frozenset(("DHARMA",))}
AKULA_NAKSHATRAS=frozenset(("Swati","Bharani","Ashlesha","Dhanishtha","Revati","Hasta","Anuradha","Punarvasu","Rohini","Uttara Phalguni","Uttara Ashadha","Uttara Bhadrapada"))
KULA_NAKSHATRAS=frozenset(("Purva Phalguni","Purva Ashadha","Purva Bhadrapada","Ashwini","Pushya","Magha","Mrigashira","Shravana","Krittika","Vishakha","Jyeshtha","Chitra"))
KULAKULA_NAKSHATRAS=frozenset(("Mula","Shatabhisha","Ardra","Abhijit"))
AKULA_WEEKDAYS=frozenset((0,1,6,4)); KULA_WEEKDAYS=frozenset((5,2)); KULAKULA_WEEKDAYS=frozenset((3,))
KULAKULA_TITHIS=frozenset((10,6,2)); KULA_TITHIS=frozenset((12,8,14,4))
RAHU_REVERSED_OMEN_CONTEXTS=frozenset(("river_crossing","fear","entering_place","battle","search_lost"))
DIRECTION_VEHICLES={"east":"elephant","south":"chariot","west":"horse","north":"human_borne"}
MAX_STAY={"king":("days",10),"vassal":("nights",7),"other":("nights",5)}
RASHI_LORDS=(swe.MARS,swe.VENUS,swe.MERCURY,swe.MOON,swe.SUN,swe.MERCURY,swe.VENUS,swe.MARS,swe.JUPITER,swe.SATURN,swe.SATURN,swe.JUPITER)
WATERY_RASHIS=frozenset((3,7,11))
def ghata_profile(birth_rashi_index0):
 if not 0<=birth_rashi_index0<12: raise ValueError("birth Rashi index must be 0..11")
 i=birth_rashi_index0
 return {"ghata_moon_house_from_birth":GHATA_MOON_HOUSE_BY_BIRTH_RASHI[i],"ghata_nakshatra_primary":GHATA_NAKSHATRA_BY_BIRTH_RASHI[i],"ghata_nakshatra_alternative":GHATA_NAKSHATRA_ALT_BY_BIRTH_RASHI[i],"ghata_nakshatra_pada":GHATA_PADA_BY_BIRTH_RASHI[i],"ghata_tithi_class":GHATA_TITHI_CLASS_BY_BIRTH_RASHI[i],"ghata_weekday_sunday0":GHATA_WEEKDAY_BY_BIRTH_RASHI[i],"ghata_lagna_sign0":GHATA_LAGNA_BY_BIRTH_RASHI[i]}
def rahu_star_side(rahu_nak_index0,target_nak_index0):
 d=(target_nak_index0-rahu_nak_index0)%27
 if d==0:return "KARTARI"
 if d==14:return "GRASTA"
 if 1<=d<=13:return "LIVING"
 return "DEAD"
def rahu_sun_moon_outcome(rahu_nak_index0,sun_nak_index0,moon_nak_index0):
 ss=rahu_star_side(rahu_nak_index0,sun_nak_index0); ms=rahu_star_side(rahu_nak_index0,moon_nak_index0)
 if ss=="LIVING" and ms=="LIVING": result="FAVOURABLE_BOTH_LIVING"
 elif ss=="DEAD" and ms=="LIVING": result="FAVOURABLE_SUN_DEAD_MOON_LIVING"
 elif ss=="LIVING" and ms=="DEAD": result="UNFAVOURABLE_REVERSED"
 elif "KARTARI" in (ss,ms): result="SPECIAL_KARTARI_REVIEW"
 elif "GRASTA" in (ss,ms): result="SPECIAL_GRASTA_REVIEW"
 else: result="OTHER_DEAD_SIDE_CONFIGURATION"
 return {"sun_side":ss,"moon_side":ms,"outcome":result}
def nakshatra_path(nak):
 for path,stars in YATRA_PATHS.items():
  if nak in stars:return path
 raise ValueError(f"unknown path Nakshatra: {nak}")
def yatra_path_compatibility(sun_nak,moon_nak):
 sp,mp=nakshatra_path(sun_nak),nakshatra_path(moon_nak)
 return {"sun_path":sp,"moon_path":mp,"allowed":mp in YATRA_PATH_COMPATIBILITY[sp]}
def _category_for_value(value,akula,kula,kulakula):
 if value in akula:return "AKULA"
 if value in kula:return "KULA"
 if value in kulakula:return "KULAKULA"
 return None
def kula_akula_profile(nak,tithi,weekday_sunday0):
 p=(tithi-1)%15+1
 sc=_category_for_value(nak,AKULA_NAKSHATRAS,KULA_NAKSHATRAS,KULAKULA_NAKSHATRAS)
 tc="AKULA" if p%2 else ("KULA" if p in KULA_TITHIS else ("KULAKULA" if p in KULAKULA_TITHIS else None))
 wc="AKULA" if weekday_sunday0 in AKULA_WEEKDAYS else ("KULA" if weekday_sunday0 in KULA_WEEKDAYS else ("KULAKULA" if weekday_sunday0 in KULAKULA_WEEKDAYS else None))
 cs=[x for x in (sc,tc,wc) if x]
 resolved=cs[0] if cs and all(x==cs[0] for x in cs) else ("CONFLICT_UNRESOLVED" if cs else "UNCLASSIFIED")
 result={"AKULA":"ATTACKER_FAVOURED","KULA":"DEFENDER_FAVOURED","KULAKULA":"PEACE_OR_COMPACT","CONFLICT_UNRESOLVED":"DO_NOT_COLLAPSE","UNCLASSIFIED":"UNCLASSIFIED"}[resolved]
 return {"star_class":sc,"tithi_class":tc,"weekday_class":wc,"resolved_class":resolved,"battle_result":result}
def omen_effective_polarity(is_classically_bad,context):
 return not is_classically_bad if context in RAHU_REVERSED_OMEN_CONTEXTS else is_classically_bad
def omen_sequence_action(bad_omen_count):
 if bad_omen_count<=0:return {"action":"PROCEED","wait_breaths":0}
 if bad_omen_count==1:return {"action":"WAIT_THEN_PROCEED","wait_breaths":11}
 if bad_omen_count==2:return {"action":"WAIT_THEN_PROCEED","wait_breaths":16}
 return {"action":"ABORT_DEPARTURE","wait_breaths":None}
def yatra_trigger_contract(authority):
 return {"GARGA":{"trigger":"HOUSE_TO_HOUSE","distance_bow_lengths":None},"BHRIGU":{"trigger":"PROPERTY_BOUNDARY_TO_BOUNDARY","distance_bow_lengths":None},"BHARADVAJA":{"trigger":"BOWSHOT","distance_bow_lengths":1},"VASISTHA":{"trigger":"EXIT_CITY","distance_bow_lengths":None},"SHORT_DISTANCE_10":{"trigger":"DISTANCE_THRESHOLD","distance_bow_lengths":10},"MEDIUM_DISTANCE_200":{"trigger":"DISTANCE_THRESHOLD","distance_bow_lengths":200},"LONG_DISTANCE_500":{"trigger":"DISTANCE_THRESHOLD","distance_bow_lengths":500}}[authority.upper()]
def max_stay_contract(traveller_class):
 unit,limit=MAX_STAY[traveller_class.lower()]
 return {"unit":unit,"limit":limit,"after_limit":"resume journey on an auspicious day"}
def vehicle_by_direction(direction):return DIRECTION_VEHICLES[direction.lower()]
def navamsa_sign(longitude):
 sign=int((longitude%360)//30); nav=int((longitude%30)//(30/9))
 start=sign if sign%3==0 else ((sign+8)%12 if sign%3==1 else (sign+4)%12)
 return (start+nav)%12
def is_vargottama(longitude):return int((longitude%360)//30)==navamsa_sign(longitude)
def indian_voyage_partial_state(jd,lat,lon):
 s=state_at(jd,lat,lon); asc=s["ascendant_tropical"]; moon=s["moon"]["longitude"]
 asi=s["ascendant_whole_sign0"]; an=navamsa_sign(asc); mi=s["moon_tropical_sign0"]; mn=navamsa_sign(moon)
 water=asi in WATERY_RASHIS or an in WATERY_RASHIS
 return {"ascendant_sign0":asi,"ascendant_navamsa_sign0":an,"moon_sign0":mi,"moon_navamsa_sign0":mn,"ascendant_vargottama":is_vargottama(asc),"moon_vargottama":is_vargottama(moon),"watery_sign_or_navamsa_rising":water,"boat_rule_partial_candidate":water}
def indian_yatra_chart_v56(jd,lat,lon):
 _,ascmc=swe.houses(jd,lat,lon,b"W"); asc=ascmc[0]; asi=int(asc//30)
 bodies={"Sun":swe.SUN,"Moon":swe.MOON,"Mercury":swe.MERCURY,"Venus":swe.VENUS,"Mars":swe.MARS,"Jupiter":swe.JUPITER,"Saturn":swe.SATURN}
 pos={n:calc_body(jd,b)["longitude"] for n,b in bodies.items()}; houses={n:((int(x//30)-asi)%12)+1 for n,x in pos.items()}
 lord_body=RASHI_LORDS[asi]; lord=next(n for n,b in bodies.items() if b==lord_body)
 benefics=("Jupiter","Venus","Mercury")+(("Moon",) if state_at(jd)["waxing_half"] else ()); malefics=("Sun","Mars","Saturn")
 bgood={1,4,5,7,9,10}; mgood={3,6,10,11}; veto=[]
 if houses["Moon"] in {1,6,8,12}:veto.append("MOON_IN_1_6_8_12")
 if houses["Saturn"]==10:veto.append("SATURN_IN_10")
 if houses["Venus"]==7:veto.append("VENUS_IN_7")
 if houses[lord] in {7,12,6,8}:veto.append("ASC_LORD_IN_7_12_6_8")
 return {"ascendant_sign0":asi,"planet_houses":houses,"ascendant_lord":lord,"benefics_in_kendra_trikona":[p for p in benefics if houses[p] in bgood],"malefics_in_upachaya":[p for p in malefics if houses[p] in mgood],"known_vetoes":veto,"partial_pass":not veto,"unresolved":["sect-specific benefic status","source-specific chart calculation and aspect conditions"]}

if __name__=="__main__":
 start=swe.julday(2026,12,16,0,swe.GREG_CAL)
 print(json.dumps(audit_window(start,48,39.9042,116.4074,8),ensure_ascii=False,indent=2))
