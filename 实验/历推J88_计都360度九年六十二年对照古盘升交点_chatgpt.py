#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J88 Ketu period fingerprint, modern lunar apsis/node, P4071 counterexample.
pip install pyswisseph==2.10.3.2. Ancient lunar-new-year dates not assumed.
"""
import json
import swisseph as swe
def jd(y,m,d,h=12): return swe.julday(y,m,d,h,swe.JUL_CAL)
def xyz(t,body):
    v,f=swe.calc_ut(t,body,swe.FLG_MOSEPH)
    assert f&swe.FLG_MOSEPH
    return v[0]
def delta(a,b): return (b-a)%360
def dist(a,b): return abs((a-b+180)%360-180)
def row(y): return (y-806)%62+1
def report():
    rate=40.7
    assert round(9*rate-360,5)==6.3
    assert round(62*rate-7*360,5)==3.4
    assert round(9*rate-365.25,5)==1.05
    assert round(62*rate-7*365.25,5)==-33.35
    start=jd(806,1,1)
    drift={}
    for gap,expect in ((9,6.3),(62,3.4),(124,6.8)):
        end=jd(806+gap,1,1)
        m=delta(xyz(start,swe.MEAN_APOG),xyz(end,swe.MEAN_APOG))
        n=delta(xyz(start,swe.MEAN_NODE),xyz(end,swe.MEAN_NODE))
        drift[gap]={"old_residual":expect,"modern_mean_apogee":m,
                    "modern_mean_node":n,"apogee_error_deg":dist(m,expect)}
    assert drift[9]["apogee_error_deg"]<0.1
    assert drift[62]["apogee_error_deg"]<0.7
    assert drift[124]["apogee_error_deg"]<1.0
    date=jd(930,10,3,9)
    p={"P4071_historic_Ketu_interpreted":289.29,
       "modern_ascending_true_node":xyz(date,swe.TRUE_NODE),
       "modern_mean_lunar_apogee":xyz(date,swe.MEAN_APOG),
       "modern_osculating_apogee":xyz(date,swe.OSCU_APOG)}
    p["historic_to_node"]=dist(289.29,p["modern_ascending_true_node"])
    p["historic_to_mean_apogee"]=dist(289.29,p["modern_mean_lunar_apogee"])
    assert p["historic_to_node"]<4<p["historic_to_mean_apogee"]
    rows={str(y):{"age":y-930+1,"table_row":row(y),
                   "completed_62yr_cycles":(y-806)//62,
                   "cycle_residue_deg":(y-806)//62*3.4}
           for y in (930,984,987,988,989)}
    assert row(987)==58 and (930-806)==2*62
    return {"status":"LOCAL_E1_PASS","version":swe.version,
       "old_360_model":{"9yr_excess_deg":6.3,"62yr_excess_deg":3.4,
           "124yr_excess_deg":6.8,"cycles_year":360/rate},
       "365p25_negative_control":{"9yr":1.05,"62yr":-33.35},
       "Swiss_mean_apse_vs_node_drift":drift,
       "P4071_930JulianOct3UT09":p,
       "raw_Ketu_table_index_without_claiming_use_in_P4071":rows,
       "cautions":["old 9/62 periods derive from a shared rate",
                   "same modular row is one arithmetic identity, not evidence replication",
                   "historic 806 Chinese month first day is not Jan1",
                   "original Ketu table glyph E3 and historical linkage E4/E5 OPEN"]}
if __name__=="__main__":print(json.dumps(report(),ensure_ascii=False,indent=2))
