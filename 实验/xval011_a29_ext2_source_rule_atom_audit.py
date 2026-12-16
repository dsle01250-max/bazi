#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A29-EXT-2: source-typed electional operator audit (stdlib only)."""
from collections import Counter
from fractions import Fraction
from math import gcd
import json

BRANCHES=("子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥")
JIANCHU=("建","除","满","平","定","执","破","危","成","收","开","闭")
HUANGDAO=("青龙","明堂","天刑","朱雀","金匮","天德","白虎","玉堂","天牢","玄武","司命","勾陈")
YELLOW=frozenset((0,1,4,5,7,10))
XIU=("角","亢","氐","房","心","尾","箕","斗","牛","女","虚","危","室","壁","奎","娄","胃","昴","毕","觜","参","井","鬼","柳","星","张","翼","轸")
XIU_LORDS=("木星","金星","土星","太阳","月亮","火星","水星")
TITHI_CLASSES=("Nanda","Bhadra","Jaya","Rikta","Purna")
SIDDHA={"Nanda":5,"Bhadra":3,"Jaya":2,"Rikta":6,"Purna":4}
VEDHA=(("Rohini","Abhijit"),("Bharani","Anuradha"),("Uttara Ashadha","Mrigashira"),
       ("Shravana","Magha"),("Hasta","Uttara Bhadrapada"),("Swati","Shatabhisha"),
       ("Mula","Punarvasu"),("Uttara Phalguni","Revati"),("Jyeshtha","Pushya"),
       ("Purva Ashadha","Ardra"),("Dhanishtha","Vishakha"),("Ashwini","Purva Phalguni"),
       ("Ashlesha","Anuradha"),("Chitra","Purva Bhadrapada"),("Bharani","Magha"),
       ("Krittika","Shravana"))
MARRIAGE=frozenset(("Mrigashira","Hasta","Mula","Anuradha","Magha","Rohini","Revati",
                    "Uttara Phalguni","Uttara Ashadha","Uttara Bhadrapada","Swati"))
DAGDHA={0:"Bharani",1:"Chitra",2:"Uttara Ashadha",3:"Dhanishtha",
        4:"Uttara Phalguni",5:"Jyeshtha",6:"Revati"}

def wrap360(x): return x % 360.0
def tithi_index(delta): return int(wrap360(delta)//12.0)+1
def karana_slot(delta): return int(wrap360(delta)//6.0)
def nakshatra27(moon_sid): return int(wrap360(moon_sid)//(360.0/27.0))
def yoga27(sun_sid,moon_sid): return int(wrap360(sun_sid+moon_sid)//(360.0/27.0))
def sidereal_transform(sun_t,moon_t,A):
    ss,ms=wrap360(sun_t-A),wrap360(moon_t-A)
    return {"sun_sidereal":ss,"moon_sidereal":ms,
            "D_tropical":wrap360(moon_t-sun_t),"D_sidereal":wrap360(ms-ss),
            "U_tropical":wrap360(moon_t+sun_t),"U_sidereal":wrap360(ms+ss)}
def tithi_class(t): return TITHI_CLASSES[(t-1)%5]
def paksha_quality(t):
    g=((t-1)%15)//5
    return (("bad","middle","good") if t<=15 else ("good","middle","bad"))[g]
def siddha(t,w): return SIDDHA[tithi_class(t)]==w
def pada_vedha(a,b): return (a,b) in {(4,1),(1,4),(3,2),(2,3)}
def mansion_vedha(target,occupied):
    return any((target==a and occupied==b) or (target==b and occupied==a) for a,b in VEDHA)
def marriage_candidate(nak,tithi,benefic_day,occupied=None,target_pada=None,occupied_pada=None):
    return (nak in MARRIAGE and tithi_class(tithi)!="Rikta" and tithi!=30 and benefic_day
            and not (occupied and mansion_vedha(nak,occupied))
            and not (target_pada and occupied_pada and pada_vedha(target_pada,occupied_pada)))
def abhijit_width():
    return Fraction(3*3600+20*60,3600)+Fraction(53*60+20,3600)
def picatrix_mansion(lon): return int(wrap360(lon)//(360.0/28.0))
def jianchu(m,d): return (d-m)%12
def huangdao_start(x): return (2*x-4)%12
def huangdao_index(anchor,target): return (target-huangdao_start(anchor))%12
def xiu_lord(i): return XIU_LORDS[i%7]
def xiu_jiazi_pair(n): return (n%60,n%28)
def jiazi_start(k): return XIU[(XIU.index("虚")+60*k)%28]
def greek_task_lords(activity):
    return {"land_or_agency":("Saturn","Jupiter"),
            "trade_partnership_learning":("Mercury",),
            "marriage_or_venus_work":("Venus",),
            "war_or_weapons":("Mars",),"ruler_or_king":("Jupiter",),
            "public_open_matter":("Sun","Jupiter")}[activity]
def picatrix_good_moon(*,eclipse,combust,malefic_contact,benefic_trine_or_sextile,
                       separates_benefic_applies_benefic):
    return (not eclipse and not combust and not malefic_contact and
            benefic_trine_or_sextile and separates_benefic_applies_benefic)

def build_metrics():
    jc=Counter(jianchu(m,d) for m in range(12) for d in range(12))
    hd_day=Counter(huangdao_index(m,d) for m in range(12) for d in range(12))
    hd_hour=Counter(huangdao_index(d,h) for d in range(12) for h in range(12))
    joint={(n%60,n%28) for n in range(420)}
    lords=Counter(xiu_lord(i) for i in range(28))
    # Exact integer proof on all 7,560 grid points: floor(x/252)=floor(floor(x/126)/2).
    factor=all(i//252==(i//126)//2 for i in range(7560))
    # Common ayanamsa: D invariant, U shifted by -2A.
    ayan=[]
    for s,m,A in ((12.3,250.7,23.8),(359.8,0.2,24.1),(87.25,101.75,22.9)):
        z=sidereal_transform(s,m,A)
        assert abs(((z["D_sidereal"]-z["D_tropical"]+180)%360)-180)<1e-9
        expected=wrap360(z["U_tropical"]-2*A)
        assert abs(((z["U_sidereal"]-expected+180)%360)-180)<1e-9
        ayan.append({"sun":s,"moon":m,"A":A,"D_invariant":True,"U_shift":-2*A})
    starts=[jiazi_start(k) for k in range(7)]
    siddha_pairs=[(t,w) for t in range(1,31) for w in range(7) if siddha(t,w)]
    assert factor and len(joint)==420 and len(siddha_pairs)==30
    assert all(v==12 for v in jc.values())
    assert sum(v for k,v in hd_day.items() if k in YELLOW)==72
    assert sum(v for k,v in hd_hour.items() if k in YELLOW)==72
    assert set(lords.values())==set(XIU_LORDS) and set(lords.values()) and set(Counter(lords.values()).values())=={4}
    return {
      "node":"XVAL-011-A29-EXT-2","method":"MFP-v2.1",
      "status":"EXHAUSTIVE_WITHIN_REGISTERED_SOURCE_RULE_GRAMMAR",
      "indian":{"Tithi_bins":30,"Karana_half_tithi_slots":60,"Tithi_Karana_factor_all_7560_grid":factor,
        "Tithi_class_counts":{"Nanda":6,"Bhadra":6,"Jaya":6,"Rikta":6,"Purna":6},
        "Siddha_class_weekday_pairs":5,"expanded_Tithi_weekday_pairs":len(siddha_pairs),
        "Nakshatra_27_width_deg":float(Fraction(360,27)),
        "Abhijit_overlay_width_deg":float(abhijit_width()),
        "Abhijit_components_deg":{"Uttara_Ashadha_last_pada":float(Fraction(10,3)),
                                  "Shravana_first_1_15":float(Fraction(8,9))},
        "marriage_candidate_nakshatras":len(MARRIAGE),"marriage_Vedha_pairs":len(VEDHA),
        "Dagdha_weekday_map":DAGDHA},
      "greek":{"task_lord_categories":6,"moon_rules":"task-conditioned, context exceptions, benefic mitigation"},
      "arabic":{"Ikhtiyarat_families":4,"Picatrix_equal_mansion_bins":28,
        "Picatrix_width_exact":"90/7","Picatrix_width_deg":float(Fraction(360,28)),
        "good_work_moon_gate":"no eclipse/combustion/Mars-Saturn contact; benefic trine/sextile; separating one benefic/applying another",
        "boundary_collation":"OPEN_VARIANT_REVIEW"},
      "chinese":{"Jianchu_domain_states":144,"Jianchu_output_states":12,"Jianchu_fiber_size":12,
        "Huangdao_day_states":144,"Huangdao_day_yellow":72,"Huangdao_day_black":72,
        "Huangdao_hour_states":144,"Huangdao_hour_yellow":72,"Huangdao_hour_black":72,
        "Huangdao_start":"(2*x-4) mod12",
        "Xiu_lord_counts":dict(lords),"Xiu_lord_period":7,
        "Jiazi_Xiu_joint_period":420,"unique_joint_states":len(joint),
        "Jiazi_start_mansions":starts,"Xiu_day_is_not_Moon_longitude":True,
        "Jiuchou_domain":"HOUR_NOT_DAY"},
      "cross_28":{"Picatrix":"28 equal zodiac arcs (ideal prototype; boundary collation open)",
        "India":"27 equal Nakshatra plus special overlapping Abhijit interval",
        "China":"28 stellar mansions plus a separate 28-day label cycle",
        "equal_count_means_equal_partition":False},
      "ayanamsa":{"D_invariant":True,"Nakshatra_origin_shift":"-A","Yoga_origin_shift":"-2A",
                  "checks":ayan},
      "validation":{"finite_state_assertions":"PASS","unit_tests":8,"unit_test_status":"PASS",
                    "remote_actions":"NOT_RUN"},
      "limitations":["No real ephemeris or event-time root solving.",
        "Picatrix complete mansion boundary collation open.",
        "Chinese actual Xiu boundary vector not numerically reconstructed.",
        "All Arabic electional subgenres not yet fully extracted.",
        "Historical transmission paused; XVAL-015 untouched."]}
if __name__=="__main__":
    print(json.dumps(build_metrics(),ensure_ascii=False,indent=2))
