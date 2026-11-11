#!/usr/bin/env python3
"""J49: the historical *1636* three-qi divergence as conditional Liuren models.
Sources:
  Li Tianjing memorial in Xinfa Suanshu (Siku) v5 (1636 solar terms).
  Liuren Zhinan v1 month generals at yushui/chunfen/qiufen and yuejiang-jia-shi.
  NASA five millennium catalog lunar eclipse 08754 (1636-02-20 22:34:50 TD).
  Chongzhen Lishu v163 'Huntianyi shuo' same eclipse 1st/7th house.
No historical 1636 actual Liuren *in disputed windows* has yet been read.
Exact event dates in the source are LUNISOLAR month/day, NOT Gregorian.
The date-only tests intentionally do not depend on 'ke' interpretation.
"""
from datetime import datetime,timedelta
from fractions import Fraction as F
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
STEMS="甲乙丙丁戊己庚辛壬癸"

def cyc60(i):
    return STEMS[i%10]+BRANCHES[i%12]

# (name, lunar_month, new_day, old_day, safely_in_between_day,
#  before_midqi_general, after_midqi_general, frozen_bazi_month_branch)
CASES=[
 ("雨水",1,13,15,14,"子","亥","寅"),
 ("春分",2,14,16,15,"亥","戌","卯"),
 ("秋分",8,25,23,24,"巳","辰","酉"),
]

def observed_general(sample_day,boundary_day,before,after):
    # Sample date strictly between the alternative boundary *dates*;
    # no risk from time-of-day boundary semantics.
    return after if sample_day>boundary_day else before

def sky_at_earth_zi(month_general,zhan_hour="卯"):
    return BRANCHES[(BRANCHES.index(month_general)
                     -BRANCHES.index(zhan_hour))%12]

def ke_minutes(hour,full_ke,smaller_minutes):
    # Optional conditional clock: each ke=14.4 modern minutes; each ke has
    # 100 small parts. This does NOT prove exact historical civil clock mapping.
    return F(60*hour)+F(72,5)*full_ke+F(18,125)*smaller_minutes

def main():
    assert [cyc60(i) for i in (55,56,57)]==["己未","庚申","辛酉"]
    actual=[]
    for name,month,new,old,test,before,after,bazi in CASES:
        assert min(new,old)<test<max(new,old)
        g_old=observed_general(test,old,before,after)
        g_new=observed_general(test,new,before,after)
        assert g_old!=g_new
        actual.append((g_old,g_new))
        print(name,f"丙子{month}月{test}日卯时",
              "old_general",g_old,"new_general",g_new,
              "sky_at_earth_Zi_old/new",
              sky_at_earth_zi(g_old),sky_at_earth_zi(g_new),
              "Bazi_month_branch_unchanged",bazi)
    assert actual==[("子","亥"),("亥","戌"),("辰","巳")]
    deltas=[new-old for _,month,new,old,test,b,a,z in CASES]
    assert deltas==[-2,-2,2]
    assert len(set(1 if x>0 else -1 for x in deltas))==2
    print("MODERN_TRUE_MINUS_MEAN_CALENDAR_DAY_OFFSETS",deltas,
          "single_uniform_sign_cannot_explain_all_three")
    # An approximate OPTIONAL old-style clock conversion; primary conclusion
    # is date-level and survives a scribal one-ke disagreement.
    rain_old_minus_new=F(2*1440)+ke_minutes(0,2,0)-ke_minutes(5,2,8)
    spring_old_minus_new=F(2*1440)+ke_minutes(10,4,0)-ke_minutes(6,2,5)
    autumn_new_minus_old=F(2*1440)+ke_minutes(1,0,10)-ke_minutes(1,3,0)
    for name,d in [("rain_old_minus_new",rain_old_minus_new),
                   ("spring_old_minus_new",spring_old_minus_new),
                   ("autumn_new_minus_old",autumn_new_minus_old)]:
        print("OPTIONAL_CONDITIONAL_HOURS",name,round(float(d/60),6))
    assert abs(float(rain_old_minus_new/60)-42.9808)<1e-9
    assert abs(float(spring_old_minus_new/60)-52.468)<1e-9
    assert abs(float(autumn_new_minus_old/60)-47.304)<1e-9
    # NOTE: NASA date/time is dynamical time (TD), NOT UT.
    td=datetime(1636,2,20,22,34,50)
    ut=td-timedelta(seconds=70)
    beijing_lmt=ut+timedelta(hours=116.4/15)
    assert str(beijing_lmt)=="1636-02-21 06:19:16"
    print("NASA_08754_TD",td,"DeltaT70s_UT",ut,
          "assumed_116.4E_Beijing_LMT",beijing_lmt,
          "astronomical_date_anchor_NOT_a_Liuren_chart")
    # First/7th westernized horizon-house cusps from the historical eclipse
    # exemplar, opposite each other in the twelve ci names.
    ci="星纪 玄枵 娵訾 降娄 大梁 实沈 鹑首 鹑火 鹑尾 寿星 大火 析木".split()
    assert (ci.index("鹑火")-ci.index("玄枵"))%12==6
    print("HUNTIANYI_HISTORICAL_EXEMPLAR east_first_house=玄枵13",
          "west_seventh_house=鹑火13","first=命宫","NOT_Ziwei_MingGong")
    print("EVIDENCE_LIMIT: 3 reconstructed conditional divinations; ZERO independent actual Liuren observations inside those disputed dates.")
    print("1636_GuoYuqing_case is in lunar third month, outside the 3 windows.")
if __name__=="__main__":
    main()
