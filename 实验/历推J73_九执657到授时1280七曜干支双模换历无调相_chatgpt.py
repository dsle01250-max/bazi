#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J73: Jiuzhili 657-03-20 JULIAN = 657-03-23 proleptic GREGORIAN.
No fitted 7-day phase; seven-name order is transcribed from Kaiyuan Zhanjing 104.
Midnight-to-midnight civil dates only: sunrise-based Indian vara remains separate.
Python3 stdlib, no external astro dependency, original old print unverified.
"""
from datetime import date, timedelta
import json

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
WEEK="月火水木金土日"
SOLSTICES={
    1276:"戊戌",1277:"癸卯",1278:"戊申",1279:"癸丑",1280:"己未"}
def jdn(y,m,d,calendar):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    base=d+(153*mm+2)//5+365*yy+yy//4
    if calendar=="gregorian":
        return base-yy//100+yy//400-32045
    if calendar=="julian":
        return base-32083
    raise ValueError(calendar)
def gz(index):
    return STEMS[index%10]+BRANCHES[index%12]
def table_row(dt, epoch):
    delta=(dt-epoch).days
    return {"date_Gregorian":str(dt),"delta_civil_days":delta,
     "N_mod60":delta%60,"N_mod7":delta%7,
     "Jiuzhili_ganzhi":gz((55+delta)%60),"Jiuzhili_7day":WEEK[delta%7],
     "modern_greg_weekday":dt.strftime("%A"),
     "Gregorian_weekday_Mon0":dt.weekday()}
def main():
    epoch=date(657,3,23)
    target=date(1280,12,21)
    jj=jdn(657,3,20,"julian")
    gg=jdn(657,3,23,"gregorian")
    tt=jdn(1280,12,21,"gregorian")
    assert jj==gg==1961106 and tt==2188926
    assert date(657,3,23).weekday()==0
    assert date(1280,12,21).weekday()==5
    assert WEEK=="月火水木金土日"
    assert jdn(2000,1,1,"gregorian")%7==date(2000,1,1).weekday()==5
    assert gg%7==date(657,3,23).weekday()
    assert gz(55)=="己未" and gz(56)=="庚申"
    # source 104 count convention: n=1 => 庚申 and 火; n=0 => 己未 and 月
    assert [(gz((55+n)%60),WEEK[n%7]) for n in range(7)]==[
        ("己未","月"),("庚申","火"),("辛酉","水"),
        ("壬戌","木"),("癸亥","金"),("甲子","土"),("乙丑","日")]
    delta=(target-epoch).days
    assert delta==227820 and delta%60==0 and delta%7==5
    assert delta%420==180
    assert (gz((55+delta)%60),WEEK[delta%7])==("己未","土")
    rows=[table_row(date(y,12,21),epoch) for y in SOLSTICES]
    for row in rows:
        y=int(row["date_Gregorian"][:4])
        assert row["Jiuzhili_ganzhi"]==SOLSTICES[y]
        assert row["N_mod7"]==row["Gregorian_weekday_Mon0"]
    # historical Gregorian/Julian notation error: same text "657-03-20"
    # interpreted as Gregorian shifts 3 days; no phase may be silently re-tuned.
    bad_epoch=date(657,3,20)
    bad=table_row(target,bad_epoch)
    assert bad["delta_civil_days"]==227823
    assert bad["N_mod60"]==3 and bad["N_mod7"]==1
    assert (bad["Jiuzhili_ganzhi"],bad["Jiuzhili_7day"])==("壬戌","火")
    print(json.dumps({
     "epoch":"显庆/明庆二年丁巳二月初一 己未 (old text E2)",
     "Julian_657_03_20_JDN":jj,"Gregorian_657_03_23_JDN":gg,
     "winter1280_JDN":tt,"day_gap":delta,
     "day_gap_mod60":delta%60,"day_gap_mod7":delta%7,
     "day_gap_mod420":delta%420,
     "seven_day_start_N0_to6":[
       {"N":n,"Ganzhi":gz((55+n)%60),"day_lord":WEEK[n%7]}
       for n in range(7)],
     "five_winter_day_tests":rows,
     "wrong_mixed_calendar_epoch_negative_control":bad,
     "evidence":"E1 finite arithmetic on E2 historical seven-ganzhi origin plus independently converted civil dates",
     "limitations":[
       "A matching civil-week cycle confirms phase-consistent conversion, not 7th–13th century historical transmission continuity.",
       "Check the historical 657 Chinese leap-first-month 2/1 mapping in an independent original old-calendar witness.",
       "Indian vara often changes at sunrise, Chinese civil day commonly at midnight; no full 24h equivalence proved.",
       "Chinese 657 epoch calendar day may not equal Indian original reference meridian/day start.",
       "Do not confuse astronomical days/tithi/lunar phases with seven named civil weekdays.",
       "No original 1370 Yuan printed glyphs, no ancient independent 1280 weekday label, no remote CI pass claimed."
     ]},ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
