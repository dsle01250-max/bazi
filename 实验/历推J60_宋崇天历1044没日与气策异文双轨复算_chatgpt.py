#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J60: Song Chongtian-li 1044 calendar constants audit and mo-ri negative control.
Sources: Song shi, Juan 71, 24 qi and mo-ri; Wujing Zongyao, Houji 20.
All epochs, arithmetic units and textual-variant branches are explicit.
NO independent 1044 astronomic almanac or physical tropical solar longitude is tested.
Run: python3 实验/历推J60_宋崇天历1044没日与气策异文双轨复算_chatgpt.py
"""
import json
from fractions import Fraction

F=10590              # 崇天枢法
YEAR=3867940         # 岁周, source
SUI_YU=55540         # 岁余, source
EPOCH_1024=97556340  # 距天圣二年甲子岁积
MINUTE_QI=15*F+5314+Fraction(6,36)   # uncorrected printed 15d+5314+6/36 units
DERIVED_QI=Fraction(YEAR,24)           # internally self-consistent 15d+2314+6/36 units
DELAY=[1,3,5,5,6,3,4,8,10,8,4,1]
NAMES=["雨水","春分","谷雨","小满","夏至","大暑","处暑","秋分","霜降","小雪","冬至","大寒"]
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"

def julian_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def ganzhi(day_index):
    return STEMS[day_index%10]+BRANCHES[day_index%12]

def climate_term(year,term, qi_units=DERIVED_QI):
    """Start winter solstice of year-1 as term index0; index6=year's spring equinox."""
    elapsed=EPOCH_1024+(year-1024)
    remainder=(elapsed*YEAR)%(60*F)
    absolute=Fraction(remainder,1)+term*qi_units
    day=int(absolute//F)%60
    small=absolute%F
    # Historical rule applies only when the term actually HAS a mo-day:
    hypothetical=Fraction(YEAR-360*small, SUI_YU)
    return {"day_index":day,"ganzhi":ganzhi(day),
            "qi_small_units":small,
            "fraction_of_day":small/F,
            "mo_offset":hypothetical,
            "mo_candidate_in_15day_term":0<hypothetical<=15}

def is_mo_in_window(result, days):
    return result["mo_candidate_in_15day_term"] and result["mo_offset"]<=days

def run():
    assert 60*F==635400
    assert YEAR-360*F==SUI_YU
    assert YEAR/F>365 and YEAR/F<366
    assert DERIVED_QI==15*F+2314+Fraction(6,36)
    assert 24*MINUTE_QI-YEAR==72000 # textual incompatibility
    assert MINUTE_QI-DERIVED_QI==3000
    assert abs(float(YEAR/F)-365.2445703493862)<1e-12

    selfconsistent=climate_term(1044,6)
    printed=climate_term(1044,6,MINUTE_QI)
    assert (selfconsistent["day_index"],selfconsistent["qi_small_units"])==(44,3825)
    assert (printed["day_index"],printed["qi_small_units"])==(46,645)
    assert (julian_jdn(1044,3,17)+49)%60==44
    assert (julian_jdn(1044,3,19)+49)%60==46
    assert not is_mo_in_window(selfconsistent,3)
    assert not is_mo_in_window(printed,3)
    assert not selfconsistent["mo_candidate_in_15day_term"]
    assert not printed["mo_candidate_in_15day_term"]

    terms=[]
    for name,k,delay in zip(NAMES,range(4,28,2),DELAY):
        entry=climate_term(1044,k)
        terms.append({"name":name,"winter_solstice_term_index":k,"entry_delay_civil_days":delay,
         "qi_small_units":float(entry["qi_small_units"]),
         "mo_hypothetical_offset":round(float(entry["mo_offset"]),6),
         "has_mo_in_this_15day_term":entry["mo_candidate_in_15day_term"],
         "mo_falls_inside_this_entry_delay":is_mo_in_window(entry,delay)})
    assert [x["name"] for x in terms if x["mo_falls_inside_this_entry_delay"]]==["秋分"]
    assert [x["name"] for x in terms if x["has_mo_in_this_15day_term"]]==[
        "雨水","谷雨","秋分","小雪"]
    # 1034 vs 1044 non-uniform same-mansion solar positions:
    # unit=0.01 old-degree for each, no conversion to modern 360-degree zodiac
    deltas={"春分_奎":204-250,"冬至_斗":584-626,"夏至_井":840-913,"秋分_轸":493-601}
    assert deltas=={"春分_奎":-46,"冬至_斗":-42,"夏至_井":-73,"秋分_轸":-108}
    assert len(set(deltas.values()))==4

    def summary(result):
        return {"ganzhi":result["ganzhi"],"day_index_0jiazi":result["day_index"],
                "small_units":str(result["qi_small_units"]),
                "mo_offset_as_fraction":str(result["mo_offset"]),
                "mo_offset_as_decimal":round(float(result["mo_offset"]),6),
                "mo_within_3_civil_days":is_mo_in_window(result,3)}
    print(json.dumps({
      "status":"E1_CALENDAR_CONSTANT_AUDIT_NOT_HISTORICAL_E3_EPHEMERIS",
      "units":{"day_fac":F,"solar_year_units":YEAR,"solar_year_days":YEAR/F,
               "solar_year_excess_vs_360_units":SUI_YU,"epoch_1024_year_count":EPOCH_1024,
               "year_1044_year_count":EPOCH_1024+20},
      "qice_selfconsistent_day_units":str(DERIVED_QI),
      "qice_1024_record_printed_units":str(MINUTE_QI),
      "printed_24qi_minus_recorded_solar_year_units":72000,
      "spring_1044_selfconsistent_A":summary(selfconsistent),
      "spring_1044_raw_text_B_inconsistent_year":summary(printed),
      "conditional_Julian_date_spring_A":"1044-03-17",
      "conditional_Julian_date_spring_B":"1044-03-19",
      "twelve_midseason_terms_model_A":terms,
      "mo_inside_named_entry_delay_count":sum(x["mo_falls_inside_this_entry_delay"] for x in terms),
      "same_name_solar_mansion_1034_to_1044_old_degree_deltas":
         {n:Fraction(v,100).__str__() for n,v in deltas.items()},
      "limitations":["Textual qice 5314 vs arithmetical 2314 is an unverified scribal-variant problem.",
        "1044 spring date is conditional on Gregorian/Julian and sexagenary epoch conventions.",
        "Mo offset must be integer-mapped with historical '算外' before claiming an exact red ink date.",
        "No actual historical physical Sun/mansion cusp measured.",
        "Song '四杀没时' is NOT Song '求没日'.",
        "The Japanese Shenmyo calendar and Song Chongtian calendar must not be mixed.",
        "The 1034 vs 1044 angular differences are not automatically true 10-year precession."]
    },ensure_ascii=False,indent=2,default=str))
if __name__=="__main__":
    run()
