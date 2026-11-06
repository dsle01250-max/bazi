#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推42：周期民日模7恢复、库什雅尔28×19复活节二维表和印度积日校验。
E1数学回归测试；源典见同题备忘，禁止解读为各文明独立发明或真实天象532年精确复现。
"""
from math import gcd, lcm

def recurrence_years(year_block, total_days):
    """给定完整年置闰模式P年及P年的整数民日L，返回整表星期重现的最短年数。"""
    assert year_block>=1 and total_days>=1
    return year_block * (7//gcd(7,total_days))

def romaka_days(y, c, with_chinese_phase=False):
    """每年12普通月、19年7闰的形式历：并非给出实际真朔或地方日界。"""
    m=12*y
    intercalations=(7*m+(132 if with_chinese_phase else 0))//228
    tithis=30*(m+intercalations)
    omitted=(11*tithis+c)//703
    return dict(years=y, months=m, leap_months=intercalations,
                tithis=tithis, omitted=omitted, civil=tithis-omitted,
                weekday_shift=(tithis-omitted)%7)

def paschal_index(seleucid_year):
    """Kūshyār《Jāmiʿ Zīj》大斋节表：行y mod28、列(y+5) mod19。"""
    return seleucid_year%28, (seleucid_year+5)%19

def independent_weekday_check(candidate_day, true_weekday, weekday_epoch_phase):
    """只在独立已知星期且候选误差≤1日的前提下应用；0..6曜日编码不作历史绑定。"""
    observed=(candidate_day+weekday_epoch_phase)%7
    if observed==true_weekday:
        return 0
    if (observed+1)%7==true_weekday:
        return 1
    if (observed-1)%7==true_weekday:
        return -1
    return None

def main():
    examples=[
      ("Julian/Byzantine",4,1461,28,10227),
      ("Persian365",1,365,7,2555),
      ("Arabic tabular 30y",30,10631,210,74417),
      ("Gregorian",400,146097,400,146097)
    ]
    for name,year_block,days,expected_years,expected_days in examples:
        P=recurrence_years(year_block,days)
        assert (P,days*P//year_block)==(expected_years,expected_days)
        assert expected_days%7==0
        if year_block==400:
            assert 400%7!=0  # 强负控：完整周期年数不必含7因子。
        else:
            assert P%7==0

    # 所有“三个传统年周期”共同倍数为420个*本历法各自的年*，
    # 这些日数全%7==0但非同一物理时间跨度。
    assert lcm(28,7,210)==420
    days420={
        "Julian":420*365+420//4,
        "Persian":420*365,
        "Islamic":14*(30*354+11)
    }
    assert days420=={"Julian":153405,"Persian":153300,"Islamic":148834}
    assert len(set(days420.values()))==3
    assert all(x%7==0 for x in days420.values())
    assert lcm(28,19)==532
    assert 532*365+(532//4)==194313
    assert 194313%7==0
    y=311
    assert paschal_index(y)==(3,12)
    assert paschal_index(y+28)[0]==paschal_index(y)[0]
    assert paschal_index(y+28)[1]!=paschal_index(y)[1]
    assert paschal_index(y+19)[1]==paschal_index(y)[1]
    assert paschal_index(y+19)[0]!=paschal_index(y)[0]
    assert all(paschal_index(y+i)!=paschal_index(y) for i in range(1,532))
    assert paschal_index(y+532)==paschal_index(y)

    # 19年7闰数不等于“七曜日也恢复”；133年同样不能恢复。
    r19=romaka_days(19,514)
    c19=romaka_days(19,169,True)
    r133=romaka_days(133,514)
    c133=romaka_days(133,169,True)
    assert (r19["leap_months"],r19["tithis"],r19["omitted"],
            r19["civil"],r19["weekday_shift"])==(7,7050,111,6939,2)
    assert (c19["leap_months"],c19["tithis"],c19["omitted"],
            c19["civil"],c19["weekday_shift"])==(7,7050,110,6940,3)
    assert (r133["leap_months"],r133["civil"],r133["weekday_shift"])==(49,48578,5)
    assert (c133["leap_months"],c133["civil"],c133["weekday_shift"])==(49,48578,5)

    # 印度Ahargana÷7用于+/-1校验的机制测试。设有*独立*曜日锚。
    for day in (0,1,57,514,1905588,2097685):
        epoch_phase=4
        true_weekday=(day+epoch_phase)%7
        assert independent_weekday_check(day,true_weekday,epoch_phase)==0
        assert independent_weekday_check(day-1,true_weekday,epoch_phase)==1
        assert independent_weekday_check(day+1,true_weekday,epoch_phase)==-1
    # weekday alone can never distinguish +7-day offset from correct day.
    for day in (123,456,789):
        true_weekday=(day+4)%7
        assert independent_weekday_check(day+7,true_weekday,4)==0
    print("PASS 4 cycles: Julian28/Persian7/Islamic210, Gregorian400 without factor7")
    print("PASS year-period lcm420 years != 420 days and periods differ by calendar")
    print("PASS 532=28*19: real Kūshyār two-input residues; no shorter joint period")
    print("PASS Romaka/Jiuzhi 19-year and 133-year cycles do NOT reset weekday")
    print("PASS independent weekday can correct ±1 ahargana day only with external anchor")
    print("HOLD 532-year church mean moon ≠ exact real lunations; specific transmission unproved")
    print("HOLD ancient text facsimiles, sunrise/noon/calendar epoch, weekday-zero and E3 blind records")

if __name__=="__main__":
    main()
