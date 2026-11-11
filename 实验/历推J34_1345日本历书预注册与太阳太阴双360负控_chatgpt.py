#!/usr/bin/env python3
"""J34 E1 tests: Japan 1345-47 carriers, two unrelated 360 counters,
and preregistered 27-vs-28 mansion predictions (NO unverified original hit).
Uses only Python standard library; ancient dates explicitly JULIAN.
Primary bibliography in J34 evidence ledger. 
"""
from fractions import Fraction
from dataclasses import dataclass

L28=tuple("角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split())
L27=tuple(x for x in L28 if x!="牛")
MONTH_START_27=dict(enumerate("室 奎 胃 毕 参 鬼 张 角 氐 心 斗 虚".split(),1))
WEEKDAY=tuple("月 火 水 木 金 土 日".split())

def julian_jdn(year,month,day):
    a=(14-month)//12
    y=year+4800-a; m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def lodge27(month,day):
    start=MONTH_START_27[month]
    return L27[(L27.index(start)+day-1)%27]

def lodge28(jdn):
    base=julian_jdn(930,10,3)
    return L28[(L28.index("房")+jdn-base)%28]

# The article gives ALMANAC-CARRIER features but does NOT reproduce
# the precise natal-element inscription checked here.
YEAR_COUNTS={1345:355,1346:383,1347:354}
NAYIN_UPPER_COLUMN={1345:True,1346:False,1347:False}
# None = not eye-verified; never score an observation as a success.
@dataclass(frozen=True)
class PendingOriginal:
    year:int
    lunar_month:int
    lunar_day:int
    jdn:int
    proposed_27:str
    proposed_weekday:str
    competing_28:str
    observed_original_lodge:object=None
    observed_original_weekday:object=None

def prospective_rows():
    # NAOJ article: 1345 lunar 8/16 = Julian 1345-09-12
    # 1346 lunar 2/1 = Julian 1346-02-22.
    day_1345_8_1=julian_jdn(1345,9,12)-15
    assert day_1345_8_1==julian_jdn(1345,8,28)
    dates=((1345,8,1,day_1345_8_1),
           (1346,2,1,julian_jdn(1346,2,22)))
    return tuple(PendingOriginal(y,m,d,j,lodge27(m,d),WEEKDAY[j%7],lodge28(j))
                 for y,m,d,j in dates)

def test():
    assert (len(L27),len(L28))==(27,28)
    assert list(YEAR_COUNTS.values())==[355,383,354]
    assert sum(YEAR_COUNTS.values())==1092
    assert [NAYIN_UPPER_COLUMN[y] for y in YEAR_COUNTS]==[True,False,False]
    # Historical Xuanming-li rational constants from NAOJ Wiki (not modern means)
    solar_year=Fraction(3068055,8400)
    synodic_month=Fraction(248057,8400)
    solar_omitted=solar_year-360
    lunar_ideal_surplus=360-12*synodic_month
    assert solar_omitted==Fraction(2937,560)
    assert lunar_ideal_surplus==Fraction(3943,700)
    assert float(solar_omitted)>5.24
    assert float(lunar_ideal_surplus)>5.63
    assert solar_omitted!=lunar_ideal_surplus
    # The solar-year module discards solar days from a 360-count
    # while Buddhist 360 tithi slots over twelve lunations is a
    # separate angular phase count; never map either directly to JDN.
    # Synthetic NOT historic: crossing a single specified "motsu" day.
    solar_count=[0]
    for physical_step in range(1,4):
        solar_count.append(solar_count[-1]+(0 if physical_step==2 else 1))
    assert solar_count==[0,1,1,2]
    assert [n%7 for n in range(4)]==[0,1,2,3]
    assert [n%7 for n in solar_count]==[0,1,1,2]
    assert [n%60 for n in range(4)]==[0,1,2,3]
    assert [n%28 for n in range(4)]==[0,1,2,3]

    rows=prospective_rows()
    assert [x.jdn for x in rows]==[2212559,2212737]
    assert [(x.proposed_27,x.proposed_weekday) for x in rows]==[
        ("角","日"),("奎","水")]
    assert [x.competing_28 for x in rows]==["虚","参"]
    assert all(x.proposed_27!=x.competing_28 for x in rows)
    assert all(x.observed_original_lodge is None
               and x.observed_original_weekday is None for x in rows)
    # August lunar day 16 (Sep 12 Julian) is NOT a sighted red mansion
    # in the paper: this value is only a derived, unscored prediction.
    assert lodge27(8,16)=="胃"
    assert WEEKDAY[julian_jdn(1345,9,12)%7]=="月"
    print("PASS J34 year-day counts=355/383/354, 1346 leap; carriers include NAYIN only in printed 1345")
    print("PASS J34 Xuanming solar omitted fraction=",solar_omitted,
          "(",float(solar_omitted),"d)")
    print("PASS J34 lunar 360 tithi surplus fraction=",lunar_ideal_surplus,
          "(",float(lunar_ideal_surplus),"d)")
    print("PASS J34 synthetic motsu boundary: physical day+1 while solar counted day+0")
    for x in rows:
        print("PREREGISTERED/UNSCORED",x.year,"lun",x.lunar_month,x.lunar_day,
              "JDN",x.jdn,"27",x.proposed_27,"weekday",x.proposed_weekday,
              "28-control",x.competing_28)
    print("UNREAD: 998 red annotation; both 1345/1346 mansion original rows; printed NAYIN wording")
if __name__=="__main__":
    test()
