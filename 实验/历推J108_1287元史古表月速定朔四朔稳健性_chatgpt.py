#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J108: fixed Yuan 1287 mean new moons, source-table piecewise interpolation.
E1 arithmetic / E2 digitally transcribed Yuan Shi vol 54, NOT E3 historical
manuscript or exact premodern line-by-line rounding.
Reuses J107 solar equation but REPLACES lunar polynomial and derivative
with monthly source-table anomalistic correction/rate.
"""
from fractions import Fraction as F
import json

Y = F(3652425, 10000)
M = F(29530593, 1000000)
MID = 6 * Y
WINTER = MID + F(550600, 10000)
EXCESS = (MID + F(201850, 10000)) % M
MEAN0 = WINTER - EXCESS
PERIOD = F(275546,10000)
LUNAR_MEAN = F(1336875,100000)
LIMITS_PER_DAY = F(122,10)
FACTOR = F(820,10000)
# Yuan Shi 54, Chi-ji zhuan-ding ji ji-du.
# key = integer 'ru-zhuan' day; value: correction (old degrees),
# lunar daily true rate (old degrees per day). Original table is rounded.
TABLE = {
    5: (F(49938,10000), F(137271,10000)),  # ji 4.9938; 13.7271
    7: (F(54281,10000), F(132353,10000)),  # ji 5.4281; 13.2353
    9: (F(48735,10000), F(126948,10000)),  # ji 4.8735; 12.6948
   11: (F(33086,10000), F(122960,10000)),  # ji 3.3086; 12.2960
}
REFERENCE_J107 = [
    F(-274204345,10**9), F(-244809983,10**9),
    F(-177509695,10**9), F(-66213856,10**9)
]
def solar_eq(t):
    age = (t-WINTER)%Y
    assert 0 <= age <= Y/2  # all four fixed test dates, solar excess
    x = min(age, Y/2-age)
    return x*(5133200-x*(24600+31*x))/100000000

def calc(k, index):
    mean = MEAN0+k*M
    phase=(MID+F(131904,10000)-EXCESS+k*M)%PERIOD
    day=phase.numerator//phase.denominator
    assert day == (5,7,9,11)[index]
    assert phase < PERIOD/2
    frac=phase-day
    correction, daily_rate = TABLE[day]
    # Historical table-rate linear interpolation within a day.
    # The quoted alternative Yuan-Shi method's exact loss/gain parts
    # and rounding still require E3 verification.
    moon_eq=correction+frac*(daily_rate-LUNAR_MEAN)
    sun_eq=solar_eq(mean)
    limit_speed=daily_rate/LIMITS_PER_DAY
    delta=(sun_eq-moon_eq)*FACTOR/limit_speed
    true=mean+delta
    no_moon=mean+sun_eq*FACTOR/limit_speed
    assert (true.numerator//true.denominator)==(2278,2308,2338,2367)[index]
    for p in (F(98,100),F(102,100)):
        shifted=mean+(sun_eq-moon_eq)*FACTOR/(limit_speed*p)
        assert shifted//1 == true//1
    if k==2:
        assert no_moon//1 == 2279
        assert (mean+(sun_eq-moon_eq)*FACTOR/daily_rate)//1 == 2279
    return {
        "k": k, "phase":float(phase), "table_day":day,
        "table_moon_eq":float(moon_eq), "solar_eq":float(sun_eq),
        "table_rate_per_day":float(daily_rate),
        "corrected_days":float(delta), "mean_day_index":float(mean),
        "true_day_index":float(true), "civil_index":int(true),
        "J107_delta_difference_minutes":
            float((delta-REFERENCE_J107[index])*1440)
    }

if __name__=="__main__":
    assert WINTER == F(22465150,10000)
    assert EXCESS == F(26376118,1000000)
    assert MEAN0 == F(2220138882,1000000)
    results=[calc(k,i) for i,k in enumerate(range(2,6))]
    assert [x["civil_index"] for x in results]==[2278,2308,2338,2367]
    print(json.dumps({"experiment":"J108_E1_SOURCE_TABLE_INTERPOLATION_PASS",
     "sources":["Yuan Shi juan 54 transcribed table","J107 frozen solar model"],
     "source_grade":"E2 table transcription; E3 facsimile pending",
     "method":"source daily rate divided by 12.2 limits/day; source correction plus fractional-day rate difference",
     "remote_CI":"NOT_RUN", "rows":results},ensure_ascii=False,indent=2))
