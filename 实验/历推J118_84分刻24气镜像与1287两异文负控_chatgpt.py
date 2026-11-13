#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J118 Goryeosa Xuanming 84-part ke, solar-term symmetry and 1287
threshold. E1 Fraction only; mean-qi interpolation NOT full ancient daily Dinglou.
"""
import json
from fractions import Fraction as F

TERMS=["冬至","小寒","大寒","立春","雨水","驚蟄","春分","清明","穀雨",
       "立夏","小滿","芒種","夏至","小暑","大暑","立秋","處暑",
       "白露","秋分","寒露","霜降","立冬","小雪","大雪"]
RAW=[(27,40),(21,29),(27,74),(26,10),(25,9),(23,74),
     (22,42),(21,10),(90,75),(18,74),(18,10),(17,55),
     (17,44),(17,55),(18,10),(18,74),(19,75),(21,10),
     (22,42),(23,74),(25,9),(26,10),(26,74),(27,29)]

def ke(whole,part):
    assert 0 <= part < 84
    return F(whole)+F(part,84)

def jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def run():
    assert len(TERMS)==len(RAW)==24
    pairs=[(i,24-i) for i in range(1,12)]
    bad=[(TERMS[i],TERMS[j]) for i,j in pairs if RAW[i]!=RAW[j]]
    assert bad==[("小寒","大雪"),("大寒","小雪"),("穀雨","處暑")]
    assert len(pairs)-len(bad)==8
    fix={"小寒":(27,29),"大寒":(26,74),"穀雨":(19,75)}
    corrected=list(RAW)
    for term,digits in fix.items():
        corrected[TERMS.index(term)]=digits
    assert all(corrected[i]==corrected[j] for i,j in pairs)
    assert 2*ke(*RAW[8])+5>100
    assert 2*ke(*corrected[6])+5==50
    # Replay J114 frozen mean-qi location, not true/ding-qi computation.
    T=F(8400);Y=F(3068055,8400)
    N0=7070138+(1287-822)
    W0=F(jdn(1286,12,15))+(F((N0*44055)%(60*T),T)%1)
    f=F(".7312585764828643")
    apr=F(jdn(1287,4,14))+f
    qi7=W0+Y*7/24;qi8=W0+Y*8/24
    u=(apr-qi7)/(qi8-qi7)
    assert F(8,10)<u<1
    spring=ke(22,42);grain=ke(19,75)
    scenarios={}
    for label,qing in [("Goryeosa_21_10",ke(21,10)),("Gujin_22_10",ke(22,10))]:
        leak=qing+(grain-qing)*u
        D=(spring-leak)/100
        th=F(3,4)-D/3
        gap=(th-f)*1440
        assert F(14)<gap<F(16) and D>0
        scenarios[label]={"qingming_ke":float(qing),"interpolated_ke":float(leak),
                          "D_proxy_days":float(D),"threshold":float(th),
                          "gap_minutes":float(gap)}
    Dmax=(spring-grain)/100
    min_gap=(F(3,4)-Dmax/3-f)*1440
    assert min_gap>14
    old_D=F(".02432614132353352")
    old_gap=(F(3,4)-old_D/3-f)*1440
    assert F("15.3")<old_gap<F("15.4")
    return {"check":"J118_BASE84_SYMMETRY_1287_PASS",
        "paired_matches":8,"total_pairs":11,"discordant_pairs":bad,
        "raw_Grain_Rain_night_ke":float(2*ke(*RAW[8])+5),
        "corrected_Grain_Rain_ke":float(grain),
        "equinox_night_ke":50,"Qingming_Guyu_mean_qi_u":float(u),
        "frozen_new_moon_fraction":float(f),
        "old_decimal_proxy_gap_min":float(old_gap),
        "E2_textual_variants":scenarios,
        "conditional_monotone_max_D_days":float(Dmax),
        "conditional_monotone_min_gap_min":float(min_gap),
        "daily_Dinglou":"NOT_IMPLEMENTED",
        "E3_original_fascimile":"OPEN","remote_CI":"NOT_RUN"}

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
