#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J94 Yano 1986 two independent historical Japanese horoscopes:
Tenei 1113 and Bunei 1268; zero-phase double-epoch apogee vs node test.
pip install pyswisseph==2.10.3.2. Dates all Julian; 12:00UT is a common
numerical comparison, NOT an exact translation of original Japanese birth hours.
Old longitude values are Yano's 1986 E2 reconstructions, not E3 manuscript autopsy.
"""
import json
import swisseph as swe
F=swe.FLG_MOSEPH
def jd(y,m,d,h=12):return swe.julday(y,m,d,h,swe.JUL_CAL)
def p(j,body):
  vals,flags=swe.calc_ut(j,body,F)
  assert flags&F
  return vals[0]%360
def adiff(a,b):return (a-b+180)%360-180
def drift(a,b):return (b-a)%360
RECORDS=[
  {"name":"Tenei_1113","date":(1113,1,15),"local_birth":"01-03 AM",
   "Yano_old_Rahu_deg":0.97,"Yano_old_Ketu_deg":181.16,
   "Yano_JDN":2127596,"old_Ketu_mansion":"軫9.44","old_Rahu_mansion":"奎1.14"},
  {"name":"Bunei_1268","date":(1268,8,6),"local_birth":"09-11 PM",
   "Yano_old_Rahu_deg":232.3,"Yano_old_Ketu_deg":30.3,
   "Yano_JDN":2184413,"old_Ketu_mansion":"婁10","old_Rahu_mansion":"房1"}
]
def report():
  rows=[]
  for r in RECORDS:
    j=jd(*r["date"])
    assert int(j)==r["Yano_JDN"]
    ma=p(j,swe.MEAN_APOG)
    mn=p(j,swe.MEAN_NODE)
    tn=p(j,swe.TRUE_NODE)
    o=r["Yano_old_Ketu_deg"];h=r["Yano_old_Rahu_deg"]
    rows.append({"name":r["name"],"julian_noon_JDN":int(j),
      "original_birth_clock":r["local_birth"],
      "old_Ketu_deg":o,"old_Rahu_deg":h,
      "Swiss_mean_apogee_deg":round(ma,9),
      "Swiss_mean_node_deg":round(mn,9),
      "Swiss_true_node_deg":round(tn,9),
      "Ketu_minus_mean_apogee_deg":round(adiff(o,ma),9),
      "Ketu_minus_mean_descending_node_deg":round(adiff(o,(mn+180)%360),9),
      "Rahu_minus_mean_ascending_node_deg":round(adiff(h,mn),9),
      "Ketu_minus_Rahu_mod360":round(drift(h,o),9)})
  assert abs(rows[0]["Ketu_minus_mean_apogee_deg"]-7.642761273)<1e-7
  assert abs(rows[1]["Ketu_minus_mean_apogee_deg"]-6.839458662)<1e-7
  assert abs(rows[0]["Ketu_minus_mean_descending_node_deg"]-1.634592399)<1e-7
  assert abs(rows[1]["Ketu_minus_mean_descending_node_deg"]+20.503711926)<1e-7
  assert abs(rows[0]["Ketu_minus_Rahu_mod360"]-180.19)<1e-7
  assert abs(rows[1]["Ketu_minus_Rahu_mod360"]-158.0)<1e-7
  j1,j2=[jd(*r["date"]) for r in RECORDS]
  ancient=drift(rows[0]["old_Ketu_deg"],rows[1]["old_Ketu_deg"])
  ap=drift(p(j1,swe.MEAN_APOG),p(j2,swe.MEAN_APOG))
  node=drift(p(j1,swe.MEAN_NODE),p(j2,swe.MEAN_NODE))
  assert abs(adiff(ancient,ap)+0.803302611)<1e-7
  assert abs(adiff(ancient,node)+22.138304325)<1e-7
  days=int(j2-j1)
  assert days==56817 and days%60==57 and days%7==5
  j806=jd(806,2,15)
  a806=p(j806,swe.MEAN_APOG)
  approx806=291.7
  return {"local_status":"PASS","Swiss_version":swe.version,
    "source":"Yano1986 Centaurus29:28-35, p32 Tables3a3b screenshot verified",
    "recorded_births_not_text_composition":rows,
    "two_epoch_zero_fitted_phase":{
      "elapsed_julian_days":days,
      "ancient_Ketu_delta_mod360":round(ancient,9),
      "modern_mean_apogee_delta_mod360":round(ap,9),
      "modern_mean_node_delta_mod360":round(node,9),
      "ancient_minus_apogee_delta_deg":round(adiff(ancient,ap),9),
      "ancient_minus_node_delta_deg":round(adiff(ancient,node),9),
      "full_revolutions_between_epochs":"UNIDENTIFIED_from_two_positions"},
    "806_old_Niu5_Yano_about291p7_mean_apogee":{
      "date":"806-02-15 Julian 12UT; Yano reference date not a checked official civil month",
      "approx_old_modern_longitude":approx806,
      "Swiss_mean_apogee":round(a806,9),
      "approx_offset":round(adiff(approx806,a806),9),
      "not_independent_original_witness":True},
    "unresolved_one_day_in_project":{
      "Yano_print_Julian_day_difference":days,
      "mod60_from_Julian_days":days%60,
      "historical_sexagenary_day_difference_from_J14_unverified":58,
      "resolution":"OPEN_requires_original_Japanese_dates_and_day_boundaries"},
    "provenance_levels":["E1 modern Swiss independent numerical re-computation",
      "E2 Yano printed old mansion transcriptions & reconstructed longitudes",
      "E3 neither original Japanese horoscope autopsied",
      "E4/E5 direct historical relationship to P4071 not demonstrated",
      "remote GitHub CI not run"]}
if __name__=="__main__":
  print(json.dumps(report(),ensure_ascii=False,indent=2))
