#!/usr/bin/env python3
"""J52: source-class-aware Liao/Song dates and qi-proxy leakage guard.

Do NOT treat proleptic Gregorian conversion from a MODERN reconstructed
lunisolar calendar table as an original Liao 1044 ephemeris.
Do NOT treat Zuchongzhi's Damingli parameters transcribed in Yuan Liaoshi 42
as attested numerical entries of Jia Jun's lost Liao Damingli.
Do NOT count real epigraph citations as directly inspected physical rubbings.
"""
from datetime import date,timedelta
from fractions import Fraction as F
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
def sexagenary(start,elapsed):
    n=next(i for i in range(60)
           if STEMS[i%10]+BRANCHES[i%12]==start)
    i=(n+elapsed)%60
    return STEMS[i%10]+BRANCHES[i%12]

# Source Y.T.Liu historical calendar comparison: modern reconstructed month
# starts; blanks on Liao row mean same as Song month start.
LUNAR_MONTH_SOURCES={
  (1044,4): {"song":(date(1044,4,30),"壬辰"),
             "liao":(date(1044,4,30),"壬辰")},
  (1044,11):{"song":(date(1044,11,22),"戊午"),
             "liao":(date(1044,11,23),"己未")},
  (1045,3): {"song":(date(1045,3,21),"丁巳"),
             "liao":(date(1045,3,22),"戊午")},
  (1045,10):{"song":(date(1045,11,12),"癸丑"),
             "liao":(date(1045,11,12),"癸丑")}
}
EPIGRAPHS=[
 {"year":1044,"lunar_month":4,"lunar_day":8,"original_shuo":"壬辰",
  "favorable_hour_code":"丙","expected_gregorian":date(1044,5,7),
  "computed_day":"己亥","epigraph":"罗汉院八大灵塔记"},
 {"year":1045,"lunar_month":10,"lunar_day":1,"original_shuo":"癸丑",
  "favorable_hour_code":"丁","expected_gregorian":date(1045,11,12),
  "computed_day":"癸丑","epigraph":"卓望山舍利石椁"},
]

def provenance_gate(data_class, interpretation):
    # A virtual input interface that prevents treating models as Liao primary.
    assert data_class in {"modern_lunar_reconstruction",
                          "historically_attested_solar_qi",
                          "proxy_model_solar_qi"}
    if interpretation=="E3_independent_Liao_solar_qi":
        assert data_class=="historically_attested_solar_qi", (
          "DO NOT promote reconstructed or patched solar-qi dates to historical Liao primary record")
    return True

def bazi_hourstem(daystem,hourbranch):
    # Counterfactual semantic negative control only: later 子平五鼠遁
    # is NOT equivalent to epigraphic auspicious-hour name.
    start={"甲":"甲","己":"甲","乙":"丙","庚":"丙",
           "丙":"戊","辛":"戊","丁":"庚","壬":"庚",
           "戊":"壬","癸":"壬"}[daystem]
    h=BRANCHES.index(hourbranch)
    z=STEMS.index(start)
    return STEMS[(z+h)%10]
def test():
    for (y,m),pair in LUNAR_MONTH_SOURCES.items():
        diff=(pair["liao"][0]-pair["song"][0]).days
        assert diff in (0,1)
        # Exact day relation in the modern reconstruction, not primary author.
        assert sexagenary(pair["song"][1],diff)==pair["liao"][1]
        print("MODERN_CALENDAR_MONTH_START",y,m,
              "Song",pair["song"],"Liao",pair["liao"],"delta_days",diff)
    assert (LUNAR_MONTH_SOURCES[(1044,4)]["liao"][0]-
            LUNAR_MONTH_SOURCES[(1044,4)]["song"][0]).days==0
    assert (LUNAR_MONTH_SOURCES[(1045,10)]["liao"][0]-
            LUNAR_MONTH_SOURCES[(1045,10)]["song"][0]).days==0
    for r in EPIGRAPHS:
        dt,first=LUNAR_MONTH_SOURCES[r["year"],r["lunar_month"]]["liao"]
        assert r["original_shuo"]==first
        event=dt+timedelta(days=r["lunar_day"]-1)
        computed=sexagenary(first,r["lunar_day"]-1)
        assert event==r["expected_gregorian"] and computed==r["computed_day"]
        print("STONE_RELATIONALLY_DATED_MODERN",r["epigraph"],r["year"],
              r["lunar_month"],r["lunar_day"],event,computed,
              "AUSPICIOUS_HOUR_CATEGORY",r["favorable_hour_code"],
              "RUBBING_NOT_PERSONALLY_CHECKED")
    # Double-register labels: 1044 day=己亥, BaZi 丙 hour stem would at 寅,
    # while the older Four Auspicious Hours label 丙时 is 巳后午前.
    assert bazi_hourstem("己","寅")=="丙"
    assert bazi_hourstem("己","巳")=="己"
    print("HOUR_SEMANTIC_NEGATIVE_CONTROL_BAZI_己日丙寅_vs_四时纂要_丙时巳后午前",
          "NOT_SAME_RULE")
    # Liaoshi vol 42 quotes Zuchongzhi's calendrical constants, not an
    # authenticated 1044 working Liao calendar with an epoch.
    old_y=F(365)+F(9589,39491)
    qi=F(15)+F(8626,39491)+F(5,6*39491)
    assert qi*24==old_y
    print("LIAOSHI_QUOTED_ZUCHONGZHI_FRACTIONS",
          "year",float(old_y),"qi",float(qi),"24qi==year",qi*24==old_y)
    # This *conditional* 50y drift isolates average year constant only,
    # while historical epoch/phase/calendar adoption remain UNKNOWN.
    drift=(float(old_y)-365.24219)*50
    assert abs(drift*1440-44.98693677)<1e-5
    print("CONDITIONAL_50y_YEAR_LENGTH_DRIFT_minutes",round(drift*1440,6),
          "NOT_A_MEASURED_1044_LIAO_QI_ERROR")
    for bad in ("modern_lunar_reconstruction","proxy_model_solar_qi"):
        try: provenance_gate(bad,"E3_independent_Liao_solar_qi")
        except AssertionError: print("EXPECTED_REJECTION","E3 Liao qi using",bad)
        else: raise AssertionError("provenance leak: "+bad)
    provenance_gate("historically_attested_solar_qi","E3_independent_Liao_solar_qi")
    print("UNRESOLVED: early Liao authentic solar qi at 1044/1045 and 2 rubbings; "
          "no ancient source confirms 2017 classifications independently.")
if __name__=="__main__":
    test()
