#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J89: fixed-year lunar node/apsis period test + P4071 four-marker assignment.
pip install pyswisseph==2.10.3.2
Dates are JULIAN and UT, not the Chinese first month of 806.
The numeric comparison uses E2 scholarly zodiac bounds not an ancient image.
"""
import itertools,json
import swisseph as swe
FM=swe.FLG_MOSEPH
def jd(y,m,d,h=12): return swe.julday(y,m,d,h,swe.JUL_CAL)
def lng(t,p):
    v,f=swe.calc_ut(t,p,FM)
    assert f&FM
    return v[0]%360
def arc(a,b): return abs((a-b+180)%360-180)
def rem(a,b):return (b-a)%360
def region_distance(x,left,right):
    if left<=x<=right:return 0.0
    return min(arc(x,left),arc(x,right))
def report():
    rr=19+1/3
    assert abs((360-18*rr)-12)<1e-9
    assert abs((360-18*rr)-(11+2/3)-1/3)<1e-9
    assert abs(5*360-93*rr-2)<1e-9
    assert abs(9*40.7-360-6.3)<1e-9
    assert abs(62*40.7-7*360-3.4)<1e-9
    j=jd(806,1,1)
    rahu={}
    for n in (18,93):
        actual=rem(lng(j,swe.MEAN_NODE),lng(jd(806+n,1,1),swe.MEAN_NODE))
        predicted=(-n*rr)%360
        rahu[n]={"old_mod360":round(predicted,8),
            "mean_node_mod360":round(actual,8),
            "difference":round(arc(predicted,actual),8)}
    ketu={}
    for n in (9,62,124):
        actual=rem(lng(j,swe.MEAN_APOG),lng(jd(806+n,1,1),swe.MEAN_APOG))
        predicted=(n*40.7)%360
        ketu[n]={"old_mod360":round(predicted,8),
            "mean_apogee_mod360":round(actual,8),
            "difference":round(arc(predicted,actual),8)}
    assert rahu[18]["difference"]<0.13 and rahu[93]["difference"]<0.78
    assert max(v["difference"] for v in ketu.values())<0.93
    t=jd(930,10,3,9)
    asc=lng(t,swe.TRUE_NODE)
    apo=lng(t,swe.MEAN_APOG)
    bodies={"ASC":asc,"DESC":(asc+180)%360,
            "APOG":apo,"PERI":(apo+180)%360}
    ancient={"Rahu":(78.56,109.03),"Ketu":(289.29,289.29),
             "Yuebo":(316.67,336.82),"Ziqi":(130.63,139.64)}
    all_pairs=[]
    for perm in itertools.permutations(bodies):
        residuals={key:region_distance(bodies[assigned],*bounds)
                   for (key,bounds),assigned in zip(ancient.items(),perm)}
        all_pairs.append({"sum_degrees":sum(residuals.values()),
          "mapping":dict(zip(ancient,perm)),"residuals":residuals})
    best=sorted(all_pairs,key=lambda v:v["sum_degrees"])
    assert best[0]["mapping"]=={"Rahu":"DESC","Ketu":"ASC",
                               "Yuebo":"APOG","Ziqi":"PERI"}
    assert abs(best[0]["sum_degrees"]-4.57231162)<0.00001
    assert abs(best[1]["sum_degrees"]-56.33553657)<0.00001
    epoch_sensitivity={}
    for y,m,d in [(806,1,1),(806,2,1),(806,3,1)]:
        j0=jd(y,m,d)
        epoch_sensitivity[f"{y}-{m:02d}-{d:02d}"]={
            "mean_node_deg":round(lng(j0,swe.MEAN_NODE),5),
            "mean_apogee_deg":round(lng(j0,swe.MEAN_APOG),5)}
    return {"status":"E1_CHECKS_PASS","Swiss_version":swe.version,
        "Rahu_93yr_5_node_cycles":rahu,"Ketu_62yr_7_apse_cycles":ketu,
        "ancient_18year_internal_mismatch_degrees":round(1/3,9),
        "ancient_93year_return_phase_degrees":2,
        "P4071_modern_four_physical_functions":bodies,
        "four_marker_assignment":{"possible_permutations":len(best),
             "top3":best[:3]},
        "806_Julian_month_sensitivity_not_historical_new_year":epoch_sensitivity,
        "historical_textual_blockers":{
          "Ketu_origin_comment":"午五","Ketu_first_row":"牛五",
          "after_cycle":"改前牛五為二月; 正月女初; 每終差一月",
          "direct_987_row58_month7_reuse":"NOT_AUTHORIZED"},
        "limits":["2012/2017 scholars already identify Rahu/Ketu functions",
          "four markers belong to two antipodal pairs, not independent observations",
          "historic 806 first-month actual date/28-lodge stellar epoch unverified",
          "E3 early manuscript and E4/E5 diffusion chain unresolved",
          "remote GitHub CI not run"]}
if __name__=="__main__":
    print(json.dumps(report(),ensure_ascii=False,indent=2))
