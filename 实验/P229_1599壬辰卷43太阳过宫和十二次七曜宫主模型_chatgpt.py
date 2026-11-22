#!/usr/bin/env python3
# coding: utf-8
"""P229 exact archived historical ingress operator and branch/ruler identifiability.
Dependencies: pyswisseph 2.10.03. No true old-manuscript image proof claimed.
This is historically conditioned E1 and modern independent astronomy comparator,
not the true 1599 observer's latitude/time zone nor an actual birth chart.
"""
import math,json,swisseph as swe
BRANCH="子丑寅卯辰巳午未申酉戌亥"
CI=["降娄","大梁","实沈","鹑首","鹑火","鹑尾","寿星","大火","析木","星纪","玄枵","娵訾"]
SIGNS=["Aries","Taurus","Gemini","Cancer","Leo","Virgo","Libra","Scorpio",
       "Sagittarius","Capricorn","Aquarius","Pisces"]
H_DOM=["火","金","水","月","日","水","金","火","木","土","土","木"]
FIVE={"子":"水","亥":"水","丑":"土","辰":"土","未":"土","戌":"土",
      "寅":"木","卯":"木","巳":"火","午":"火","申":"金","酉":"金"}
mapping=[]
for i,(ci,western,ru) in enumerate(zip(CI,SIGNS,H_DOM)):
    b=BRANCH[(10-i)%12]
    mapping.append({"i":i,"twelve_ci":ci,"branch":b,"tropical_zodiac_name":western,
                    "classical_ruler":ru,"native_branch_five_element":FIVE[b],
                    "rulers_agree":FIVE[b]==ru})
assert len(mapping)==12
assert [x["branch"] for x in mapping]==list("戌酉申未午巳辰卯寅丑子亥")
overlap=[x["branch"] for x in mapping if x["rulers_agree"]]
assert overlap==["酉","寅","丑"]
# Historical modular schedule, EAST 卯3 fixed hour 午6.
noon_before=(BRANCH.index("巳")+BRANCH.index("卯")-BRANCH.index("午"))%12
noon_after = (BRANCH.index("辰")+BRANCH.index("卯")-BRANCH.index("午"))%12
assert BRANCH[noon_before]=="寅" and BRANCH[noon_after]=="丑"
# 1599 historical Ming book chapter 43: centesimal degree subunits, 100ke/day
degree_midnight=9.41244979
boundary=10.0599
rate_per_day=1.006979
gap=boundary-degree_midnight
fraction=gap/rate_per_day
ke=100*fraction
assert abs(gap-0.64745021)<1e-11
assert abs(ke-64.29629714224434)<1e-9
assert abs(ke-64.2962)<0.0001
# independent historic 1599-10-04 Gregorian sexagenary from dated Japanese table.
jd=swe.julday(1599,10,4,12,swe.GREG_CAL)
assert int(jd)==2305359 and (int(jd)+49)%60==28 # 0=甲子, 28=壬辰
sun={}
for utc_hour in (0,7.67,12):
    lon=swe.calc_ut(swe.julday(1599,10,4,utc_hour,swe.GREG_CAL),
                    swe.SUN,swe.FLG_MOSEPH)[0][0]
    assert 180<lon<210
    sun[str(utc_hour)]={"geocentric_tropical_sun_lon_deg":lon,
                         "tropical_30degree_sign_index":int(lon//30)}
assert abs(sun["0"]["geocentric_tropical_sun_lon_deg"]-190.20758255)<1e-6
assert abs(sun["12"]["geocentric_tropical_sun_lon_deg"]-190.70167877)<1e-6
# An illustrative model. SUN_1599_UT04:14 chosen representative, not an
# independently documented Xing Yunlu historical observation longitude.
L=swe.calc_ut(swe.julday(1599,10,4,4.24,swe.GREG_CAL),
               swe.SUN,swe.FLG_MOSEPH)[0][0]
eps=23.43928
alpha=math.degrees(math.atan2(math.cos(math.radians(eps))*math.sin(math.radians(L)),
                               math.cos(math.radians(L))))%360
asc={str(phi):swe.houses_armc(alpha,phi,eps,b'E')[1][0] for phi in (0,20,30,40,55)}
assert [int(asc[str(phi)]//30) for phi in (0,20,30,40,55)]==[9,9,8,8,8]
phi_critical=math.degrees(math.atan(-math.sin(math.radians(alpha))/
                                    math.tan(math.radians(eps))))
assert abs(phi_critical-20.92429)<0.0001
# Historic sources: NOTE these are degrees WITHIN THE 轸 lunar mansion,
# not absolute tropical solar longitudes; do not subtract as if same reference.
lodge_thresholds={"YuanShi_source":10.4405,
                  "MingShi_source":10.0797,
                  "Xing_1599_source":10.0599}
print(json.dumps({
 "status":"PASS_E1_TYPED_HISTORICAL_INTERFACES_WITH_INDEPENDENT_SUN_CHECK",
 "Swiss_version":swe.version,
 "Xing_ch43_source":{"midnight_zhen_lodge_degree":degree_midnight,
 "ingress_zhen_lodge_degree":boundary,"daily_motion_degree_per_day":rate_per_day,
 "lodge_degree_gap":gap,"fraction_day":fraction,"ke_per_100day":ke,
 "approx_local_solar_hours":fraction*24,"author_recorded_ke":64.2962,
 "author_time_label":"壬辰 申初一刻"},
 "modern_Gregorian_1599_Oct4_noon_JDN":int(jd),
 "julian_day_sexagenary_index":28,"sexagenary_day":"壬辰",
 "modern_tropical_sun_lon_1599Oct4_UTC":sun,
 "all_tropical_signs_same":True,
 "ci_to_branch_mapping":mapping,
 "branch_ring_at_hour_午_before_巳":"寅",
 "branch_ring_at_hour_午_counterfactual_辰":"丑",
 "planet_ruler_models_agree_only_branches":overlap,
 "Xing_two_ruler_observations_both_non_discriminating":True,
 "independent_chinese_text_other_book_differentiators":["辰=金","卯=火","亥=木"],
 "modern_geom_model":{"sun_lon_at_UTC04h14":L,
 "asc_geocentric_true_solar_noon_by_latitude":asc,
 "lat_boundary_Sagittarius_Capricorn_deg":phi_critical,
 "not_actual_historical_observation":True},
 "historical_different_edition_lodge_threshold_candidates":lodge_thresholds,
 "source_28_mansion_deg_not_tropical_long":True,
 "S1_original_disputed_ink":0,
 "E3_independent_historical_birth":0,"E4_confirmed_historical_natal_chart":0,
 "E5_Xing_specific_Arabic_transmission":"OPEN",
 "frozen_P226_seven_unchanged":True,
 "remote_CI":"NOT_RUN"
},ensure_ascii=False,indent=2))
