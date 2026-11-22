#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P221: Independent historical-date Julian/Gregorian, node-label and mixed-epoch controls.
Requires pyswisseph, runs Moshier analytic ephemeris (no local .se1 files).
Scholarly preselected date != ancient independent birth evidence.
"""
import json, math
import swisseph as swe

INNER = {"Saturn":180, "Jupiter":150, "Mars":269, "Sun":355,
         "Venus":315, "Mercury":340, "Moon":151, "Rahu":105, "Ketu":285}
REFERENCE_YANO_1245 = {"Saturn":182+48/60, "Jupiter":154+45/60,
         "Mars":270+3/60, "Sun":359+11/60, "Venus":313+10/60,
         "Mercury":339+19/60, "Moon":150+25/60}
BODIES={"Saturn":swe.SATURN, "Jupiter":swe.JUPITER,"Mars":swe.MARS,
         "Sun":swe.SUN,"Venus":swe.VENUS,"Mercury":swe.MERCURY,
         "Moon":swe.MOON}
FLAGS=swe.FLG_MOSEPH
def diff(a,b): return (a-b+180)%360-180
def rms(xs): return math.sqrt(sum(z*z for z in xs)/len(xs))
swe.set_topo(115.4,39.9,0.0)
results=[]
for cal,name in ((swe.JUL_CAL,"julian"),(swe.GREG_CAL,"gregorian")):
    for year in (1245,1247):
        jd=swe.julday(year,3,12,12.0,cal)
        planetary={k:swe.calc_ut(jd,v,FLAGS)[0][0] for k,v in BODIES.items()}
        mean=swe.calc_ut(jd,swe.MEAN_NODE,FLAGS)[0][0]
        true=swe.calc_ut(jd,swe.TRUE_NODE,FLAGS)[0][0]
        moon_topo=swe.calc_ut(jd,swe.MOON,FLAGS|swe.FLG_TOPOCTR)[0][0]
        d={"calendar":name,"year":year,"JD_UT":jd,
           "planetary_rms_to_inner":rms([diff(planetary[k],INNER[k]) for k in BODIES]),
           "planetary_rms_to_Yano_modern":rms([diff(planetary[k],REFERENCE_YANO_1245[k]) for k in BODIES]),
           "planets":planetary,"lunar_topocentric":moon_topo,
           "mean_ascending":mean,"true_ascending":true,
           "swapped_chart_residual_to_mean":diff(INNER["Ketu"],mean),
           "swapped_chart_residual_to_true":diff(INNER["Ketu"],true)}
        results.append(d)
by={(x["calendar"],x["year"]):x for x in results}
j45=by[("julian",1245)]; j47=by[("julian",1247)]
assert abs(j45["planetary_rms_to_inner"]-2.806109)<0.002
assert abs(j47["planetary_rms_to_inner"]-50.962336)<0.002
assert abs(j47["swapped_chart_residual_to_mean"]-0.196760)<0.002
assert abs(j47["swapped_chart_residual_to_true"]+0.221354)<0.002
assert by[("gregorian",1245)]["planetary_rms_to_inner"]>30
assert abs(j45["lunar_topocentric"]-(150+25/60))<0.03
# Never count ascending and descending nodes as independent constraints:
assert abs(diff((j47["mean_ascending"]+180)%360,j47["mean_ascending"])-(-180))<1e-6
print(json.dumps({"status":"PASS_E1_CONDITIONAL","swe_version":swe.version,
"input_year_selected_by_Yano_not_blind":True,
"no_independent_E3_E4":True,"runs":results},ensure_ascii=False,indent=2))
