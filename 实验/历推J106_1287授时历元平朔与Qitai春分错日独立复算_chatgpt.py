#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J106: independent Yuan Shoushi mean solar-term/new-moon arithmetic.
Historical constants and formula: Yuanshi juan54, bu qi shuo.
No 1272 Persian Qitai parameters are used in the official model.
Independent Yuan 1287 month starts come from a modern reconstructed
historical almanac; mean new moons are NOT true new moons.
All computations use fractions and proleptic JULIAN civil dates.
"""
from fractions import Fraction as Q
from math import floor
import json

YEAR=Q(3652425,10000)        # 授时岁实 日
SYNODIC=Q(29530593,1000000)  # 授时朔策 日
QIYING=Q(550600,10000)      # 1281气应
RUNYING=Q(201850,10000)     # 1281闰应
FROM_1281=6                 # 1287年春节气用1286冬至
MODERN_ANCHOR=2451545       # Gregorian 2000-01-01 戊午

def jdn_julian(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def julian_from_jdn(j):
    c=j+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    return (d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)

def ganzhi_ordinal(j):
    return ((j-MODERN_ANCHOR+54)%60)+1

def main():
    epoch_winter=QIYING+FROM_1281*YEAR
    assert epoch_winter==Q(2246515,1000)
    assert epoch_winter%60==Q(26515,1000)
    yu_winter_jdn=jdn_julian(1286,12,14)
    assert ganzhi_ordinal(yu_winter_jdn)==27
    origin=yu_winter_jdn-floor(epoch_winter)
    assert julian_from_jdn(origin+floor(epoch_winter))==(1286,12,14)

    def label(t):
        return julian_from_jdn(origin+floor(t))
    terms={name:label(epoch_winter+k*YEAR/24)
           for name,k in (("rainwater",4),("spring_equinox",6),("grain_rain",8))}
    assert terms=={"rainwater":(1287,2,13),
                   "spring_equinox":(1287,3,15),
                   "grain_rain":(1287,4,15)}
    yuan_equ=epoch_winter+6*YEAR/24
    assert yuan_equ%60==Q(57825625,1000000)
    assert ganzhi_ordinal(jdn_julian(1287,3,15))==58
    assert jdn_julian(1287,3,15)==2191208

    # The independent Yuan mean-conjunction formula in 元史卷54:
    leap_remainder=(FROM_1281*YEAR+RUNYING)%SYNODIC
    assert leap_remainder==Q(26376118,1000000)
    mean_winter_newmoon=epoch_winter-leap_remainder
    assert mean_winter_newmoon==Q(2220138882,1000000)
    mean_events=[mean_winter_newmoon+k*SYNODIC for k in range(2,6)]
    mean_days=[label(t) for t in mean_events]
    mean_fractions=[t%1 for t in mean_events]
    assert mean_days==[(1287,1,16),(1287,2,14),(1287,3,16),(1287,4,14)]
    assert mean_fractions==[
        Q(200068,1000000),Q(730661,1000000),
        Q(261254,1000000),Q(791847,1000000)]

    # Independent reconstructed official Chinese months, NOT calculated
    # by the *mean* Yuan model above. Yuan true-lunar corrections OPEN.
    official_month_starts=[(1287,1,15),(1287,2,14),
                           (1287,3,16),(1287,4,14)]
    official_jdn=[jdn_julian(*x) for x in official_month_starts]
    assert official_jdn==[2191149,2191179,2191209,2191238]
    assert ganzhi_ordinal(official_jdn[0])==59 # 壬戌
    assert ganzhi_ordinal(official_jdn[1])==29 # 壬辰
    assert ganzhi_ordinal(official_jdn[2])==59 # 壬戌
    term_jdn={key:jdn_julian(*val) for key,val in terms.items()}
    assert official_jdn[0]<=term_jdn["rainwater"]<official_jdn[1]
    assert official_jdn[1]<=term_jdn["spring_equinox"]<official_jdn[2]
    assert official_jdn[3]<=term_jdn["grain_rain"]
    assert not any(official_jdn[2]<=term_jdn[k]<official_jdn[3]
                   for k in terms)

    # Independent Persian Qitai *previously frozen* values from J105.
    # Input values here do NOT enter Yuan calculations.
    qitai_equ=Q(5802425,100000) # Qitai spring at ordinal Mar16
    yuan_equ_on_qitai_relative_axis=Q(57)+(yuan_equ%1)
    delta=qitai_equ-yuan_equ_on_qitai_relative_axis
    assert yuan_equ_on_qitai_relative_axis==Q(57825625,1000000)
    assert delta==Q(1589,8000) # 0.198625day=4h46m01.2s
    assert float(delta*86400)==17161.2

    # Source classification; old Qitai direct-instant case has same
    # intercalary month index 2, but is NOT proven to be Yuan's method.
    return {
       "E1_math":"PASS",
       "Yuan_1281_calendar_epoch_uses_1280_winter_solstice":True,
       "Yuan_winter_1286_12_14":str(epoch_winter),
       "Yuan_terms_1287_julian":terms,
       "Yuan_mean_lunar_month_starts":mean_days,
       "Yuan_mean_conjunction_day_fractions":[float(f) for f in mean_fractions],
       "historical_official_true_month_starts_reference":official_month_starts,
       "Jan_first_official_minus_mean_days":-1,
       "yuan_mean_spring_relative_common_axis":float(yuan_equ_on_qitai_relative_axis),
       "Qitai_frozen_spring_relative_common_axis":float(qitai_equ),
       "Qitai_spring_minus_Yuan_spring_days":float(delta),
       "Qitai_spring_minus_Yuan_spring_hours":float(delta*24),
       "Yuan_official_Feb14_month_contains_spring_Mar15":True,
       "Yuan_official_Mar16_leap_month_has_no_middle_term":True,
       "Yuan_intercalary_after_month":2,
       "Qitai_B_intercalary_after_month_J105":1,
       "Yuanshi_juan53_explicitly_abolished_3quarter_progressive_newmoon":True,
       "Yuanshi_juan14_direct_primary_text_attests_leap_second_month":True,
       "Yuanshi_full_true_conjunction_corrections_not_independently_done":True,
       "primary_mongol_period_manuscript_paleography_not_done":True,
       "remote_CI_not_run":True
    }
if __name__=="__main__":
    print(json.dumps(main(),ensure_ascii=False,indent=2))
