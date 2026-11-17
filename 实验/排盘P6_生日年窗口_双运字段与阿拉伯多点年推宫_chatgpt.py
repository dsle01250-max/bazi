#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P6: birthday-bounded annual charts and distinct fortune registers.
Traditional year labels in 930 P.Ch.4071 and quoted transits from Ge 2025
are NOT astronomical validation by themselves. The lunar-date interval check
is ordinal (month/day), not an invented 10th-century Gregorian conversion.
"""
from dataclasses import dataclass
import json
import swisseph as swe

SIGNS = "白羊 金牛 双子 巨蟹 狮子 室女 天秤 天蝎 人马 摩羯 宝瓶 双鱼".split()
RULERS = "火 金 水 月 日 水 金 火 木 土 土 木".split()
BIRTH_YEAR, BIRTH_MONTH, BIRTH_DAY = 930, 9, 9

@dataclass(frozen=True)
class LunarDate:
    year: int
    month: int
    day: int
    def key(self):
        # Not for comparing leap months; none of the three robust cases
        # requires an adjacent leap-month comparison.
        return self.year, self.month, self.day

def annual(age, start="天蝎"):
    assert age >= 1 and start in SIGNS
    return SIGNS[(SIGNS.index(start)+age-1)%12]

def life_year_window(age):
    """N-th year of life: ninth lunar month birthday -> next year's ninth."""
    return (LunarDate(BIRTH_YEAR+age-1,BIRTH_MONTH,BIRTH_DAY),
            LunarDate(BIRTH_YEAR+age,BIRTH_MONTH,BIRTH_DAY))

def within_window(age, lunar_event):
    start, end = life_year_window(age)
    return start.key() <= lunar_event.key() < end.key()

def modern_longitude(body, year, month, day=15):
    jd = swe.julday(year, month, day, 12, swe.JUL_CAL)
    return swe.calc_ut(jd, body, swe.FLG_MOSEPH)[0][0]%360.

def old_calendar_year(age):
    return BIRTH_YEAR+age-1

def profect(degree, years_completed):
    return (degree+30*years_completed)%360

def run():
    assert [annual(a) for a in (1,2,40,49,50,54,57,60)] == [
        "天蝎","人马","宝瓶","天蝎","人马","白羊","巨蟹","天秤"]
    # 2016 Niu ch16 printed pp550-552: distinct registries.
    fixed_branch = "卯"
    cases = {
        40: {"text":"运至卯上…为命宫", "yearly":annual(40),
             "separate_branch":fixed_branch, "type":"NOT PROVEN"},
        50: {"text":"天运行年至人马；大运在卯；小运亦在卯",
             "yearly":annual(50),"major":"卯","minor":"卯"},
        54: {"text":"天运行年白羊；大运至辰",
             "yearly":annual(54),"major":"辰"},
        57: {"text":"天运行年巨蟹；另‘运至戌上’",
             "yearly":annual(57),"other":"戌"},
    }
    assert cases[50]["yearly"]!="天蝎" and cases[50]["major"]==cases[50]["minor"]=="卯"
    # Ge 2025 Table 2: 5 cases labeled next year "ephemeris mistakes".
    # Only 3 have verified NEXT-year Chinese lunar months clearly
    # *before* the ninth-month birthday, no exact ephemeris or ancient
    # calendar date conversion necessary for this ordinal conclusion.
    events = [
      {"age":40,"book_year":969,"computed_year":970,
       "month":None,"body":"Mars","description":"Mars wealth-house aspect"},
      {"age":50,"book_year":979,"computed_year":980,
       "month":None,"body":"Jupiter","description":"Jupiter Taurus"},
      {"age":53,"book_year":982,"computed_year":983,
       "month":3,"body":"Venus","description":"Venus Pisces (lunar 3)"},
      {"age":55,"book_year":984,"computed_year":985,
       "month":4,"body":"Mars","description":"Mars Taurus-house label (lunar 4)"},
      {"age":58,"book_year":987,"computed_year":988,
       "month":7,"body":"Mars","description":"Mars Fang lodge (lunar 7)"},
    ]
    for e in events:
        assert e["book_year"]==old_calendar_year(e["age"])
        assert e["computed_year"]==e["book_year"]+1
        st,en = life_year_window(e["age"])
        e["window_start"]=st.key()
        e["window_end_exclusive"]=en.key()
        if e["month"] is not None:
            e["in_natal_birthday_year"]=within_window(
                e["age"],LunarDate(e["computed_year"],e["month"],1))
            assert e["in_natal_birthday_year"] is True
        else:
            e["in_natal_birthday_year"]="UNDETERMINED: next-year month unspecified"
    assert sum(e["in_natal_birthday_year"] is True for e in events)==3
    # A secondary modern-physical control is deliberately narrow:
    # 980 Jupiter tropical Taurus, 983 Venus tropical Pisces by local
    # Julian April. It DOES NOT verify the Ge/Chinese historical lodge
    # assignments for 985 Mars or 988 Mars.
    jupiter_980=modern_longitude(swe.JUPITER,980,5,15)
    venus_983=modern_longitude(swe.VENUS,983,4,6)
    assert 30<jupiter_980<60
    assert 330<venus_983<360
    # Arab al-Qabisi IV.8 example: degree +90, preserve within-sign degree,
    # from Asc Capricorn 17, Sun Pisces 15, Moon Libra 15,
    # MC Scorpio 8, Fortune Leo 17, after 3 completed solar years.
    anchors={
      "Asc":(9,17,0,17),"Sun":(11,15,2,15),
      "Moon":(6,15,9,15),"MC":(7,8,10,8),"Fortune":(4,17,7,17)}
    predicted={}
    for k,(born_sign,born_deg,expected_sign,expected_deg) in anchors.items():
        moved=profect(born_sign*30+born_deg,3)
        assert int(moved//30)==expected_sign
        assert round(moved%30)==expected_deg
        predicted[k]={"birth":SIGNS[born_sign]+" "+str(born_deg),
                      "after_3_years":SIGNS[expected_sign]+" "+str(expected_deg)}
    assert RULERS[0]=="火"
    result={
      "scope":"P6 conditional operator reconstruction: historical year windows",
      "age_registers":cases,
      "primary_chinese_birthday_rule":"灵台经·行年灾福第十二: 直须过生日后方可移宫",
      "events_reported_by_Ge2025_table2":events,
      "reclassified_date_status":"3/5 are inside anniversary interval by MONTH ORDER",
      "two_unlocated_dates":"not counted as rescued without next-year month",
      "physical_position_status":"UNTESTED for 985/988, no sweeping astronomical accuracy claim",
      "narrow_modern_control":{"Jupiter_980_05_15_deg":round(jupiter_980,4),
                               "Venus_983_04_06_deg":round(venus_983,4)},
      "alQabisi_IV_8_three_solar_years_example":predicted,
      "non_equivalences":["Chinese lunar birthday vs Arabic completed SOLAR years",
                         "Chinese annual house sign vs Arabic preserves exact degree",
                         "Chinese distinct big/small fate vs Arabic annual lord-of-year",
                         "930 actual birthday turnover hour & 10th-c lunar months unverified",
                         "all five transits' actual physical positions require separate check"],
      "evidence":"E1 arithmetic+Swiss two-controls, E2 source reading, NOT E3/E5"
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":
    run()
