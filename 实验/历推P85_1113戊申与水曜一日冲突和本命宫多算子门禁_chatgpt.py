#!/usr/bin/env python3
"""P85: historical natal-house competing rules and 1113 one-day date split.

Sources: NAOJ official JDN+49 mod60; Kotyk 2018 (1113/1268);
SAT T2536 (Raiyu, late 13th century); Gozaaru converter (tentative).
No true lunar-ephemeris or rising-sign solver; no manuscript autopsy.

Tests fail closed if the two incompatible date anchors are merged.
Run: python3 P85.py  (standard library only)
"""
from dataclasses import dataclass

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
WEEKDAYS=("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")
MODES=("ASC_RISING","MOON_AT_BIRTH","BIRTH_MONTH_LABEL","DAY_LODGE")

def jdn_julian(year,month,day):
    """Integer JDN of *Julian calendar*, NOT proleptic Gregorian."""
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def sexagenary_day_from_jdn(jdn):
    """NAOJ official formula: n=(JDN+49)%60; n=0 is 甲子."""
    n=(jdn+49)%60
    return STEMS[n%10]+BRANCHES[n%12],n

def sexagenary_year_from_nominal_civil_year(year):
    """For matching *labelled* year; do not substitute January 1 for lunar year start."""
    n=(year-1984)%60
    return STEMS[n%10]+BRANCHES[n%12]

@dataclass(frozen=True)
class DateHypothesis:
    key:str
    julian_date:tuple
    recorded_day_ganzhi:str="戊申"
    recorded_natal_weekday:str="Wednesday"

    def compute(self):
        j=jdn_julian(*self.julian_date)
        gz,idx=sexagenary_day_from_jdn(j)
        wd=WEEKDAYS[j%7]
        return {"jdn":j,"ganzhi":gz,"gz_index":idx,"weekday":wd,
                "day_matches":gz==self.recorded_day_ganzhi,
                "weekday_matches":wd==self.recorded_natal_weekday}

def select_natal_house(mode,*,asc_sign=None,moon_sign=None,
                       birth_month_sign=None,day_lodge_sign=None):
    if mode not in MODES:
        raise ValueError("UNSUPPORTED_HISTORICAL_SELECTOR")
    x={"ASC_RISING":asc_sign,"MOON_AT_BIRTH":moon_sign,
       "BIRTH_MONTH_LABEL":birth_month_sign,"DAY_LODGE":day_lodge_sign}[mode]
    if x is None:
        raise ValueError("SOURCE_INPUT_NOT_INDEPENDENTLY_RECONSTRUCTED")
    return x

def main():
    h14=DateHypothesis("GOZAARU_CONVERSION",(1113,1,14)).compute()
    h15=DateHypothesis("YANO_KOTYK_CONVERSION",(1113,1,15)).compute()
    assert (h14["jdn"],h14["ganzhi"],h14["weekday"])==(2127595,"戊申","Tuesday")
    assert (h15["jdn"],h15["ganzhi"],h15["weekday"])==(2127596,"己酉","Wednesday")
    assert h14["day_matches"] and not h14["weekday_matches"]
    assert h15["weekday_matches"] and not h15["day_matches"]
    assert not any(p["day_matches"] and p["weekday_matches"] for p in (h14,h15))
    # Japanese 天永三年 is 1112 in the Japanese calendrical era, although
    # its lunar month twelve day 25 falls in early January 1113.
    assert sexagenary_year_from_nominal_civil_year(1112)=="壬辰"
    assert sexagenary_year_from_nominal_civil_year(1113)=="癸巳"
    # Scholarly interpretations of original fields are not computed ASC proof.
    assert select_natal_house("ASC_RISING",asc_sign="蝎虫")=="蝎虫"
    assert select_natal_house("MOON_AT_BIRTH",moon_sign="人馬")=="人馬"
    assert select_natal_house("BIRTH_MONTH_LABEL",birth_month_sign="NOT_RESOLVED")=="NOT_RESOLVED"
    assert select_natal_house("DAY_LODGE",day_lodge_sign="蝎虫")=="蝎虫"
    try:
        select_natal_house("ASC_RISING",moon_sign="人馬")
    except ValueError:pass
    else:raise AssertionError("Moon substituted for missing Asc")
    try:
        select_natal_house("BIRTH_MONTH_LABEL",moon_sign="人馬")
    except ValueError:pass
    else:raise AssertionError("Moon substituted for unknown birth-month rule")
    print("1113_JULIAN_14",h14)
    print("1113_JULIAN_15",h15)
    print("SOURCE_CONFLICT: 戊申 and 水曜 split across two adjacent Julian days")
    print("UNDECIDED: lunar date alignment vs weekday meaning vs day boundary")
    print("T2536: disputed definitions documented, no single universal natal selector")
    print("ALL_P85_ASSERTIONS_PASS")
if __name__=="__main__":main()
