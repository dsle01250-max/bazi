#!/usr/bin/env python3
"""J41 astronomical-calendar lineage tests, source-controlled.

Source A: Isahaya (2013), SCIAMVS 14 pp185-186,207-208,
https://www.sciamvs.org/files/SCIAMVS_14_149-258_Isahaya.pdf .
This is ONE Persian manuscript tradition, not 25 independent almanacs.
A row's k-flag is exactly the scholarly edited text's intercalary mark;
the meaning of intercalation requires separate historical proof.
Source B: NAOJ Japanese twelve-day-officer protocol:
https://eco.mtk.nao.ac.jp/koyomi/wiki/BDBDC6F3C4BE.html
Source C: NAOJ calendar 1240:
https://eco.mtk.nao.ac.jp/cgi-bin/koyomi/caldb_s.cgi?year=1240
10th lunar month 1 = 1240-10-17 JULIAN, day 14 = 1240-10-30
JULIAN historic 立冬, day 16 = 1240-11-01 JULIAN.
Source D: Takesako (2022) paper11 quoted original '危' on lunar 10/16.
The original day-officer values on 10/13–10/15 are UNREAD; all
results on those days are predictions, NOT historical manuscript hits.

Modern astronomy optional dependency: pip install pyswisseph==2.10.3.2
Force Moshier ephemeris to avoid downloads. Time of 1240 225° true
solar longitude = MODERN model, not the date of 1240 official calendar.
"""
from itertools import product

OFFICERS = tuple("建 除 满 平 定 执 破 危 成 收 开 闭".split())
PERSIAN = ("kin","chū","man","pin","tin","chih","pū","wī","chin","shīu","khā’ī","pī")
STEMS = tuple("甲 乙 丙 丁 戊 己 庚 辛 壬 癸".split())
BRANCHES = tuple("子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥".split())
# Each row is source Table p186: (first officer at Lichun, mark k).
# Years 633 through 657 in Yazdigird era. NOT Gregorian years.
PERSIAN_633_657 = (
 ("shīu",1), ("pin",0), ("chin",0), ("chū",0), ("pū",0),
 ("pī",1), ("chih",0), ("khā’ī",0), ("pin",0), ("chin",1),
 ("man",0), ("wī",0), ("kin",0), ("chih",1), ("pī",0),
 ("tin",0), ("shīu",0), ("man",1), ("chin",0), ("chū",0),
 ("pū",0), ("pī",1), ("chih",0), ("khā’ī",0), ("pin",0)
)

def julian_jdn(y,m,d):
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def ganzhi_for_jdn(jdn):
    i=(jdn+49)%60
    return STEMS[i%10]+BRANCHES[i%12], i%12

def jianchu(day_branch, month_builder):
    return OFFICERS[(day_branch-month_builder)%12]

def ancient_and_modern_series():
    records=[]
    for date in ((1240,10,29),(1240,10,30),(1240,10,31),(1240,11,1)):
        jd=julian_jdn(*date)
        gz,branch=ganzhi_for_jdn(jd)
        # Ancient official almanac changes month on 1240-10-30 (立冬).
        old_month=11 if date >= (1240,10,30) else 10  # 亥/戌
        # Modern true Sun 225 longitude at Kyoto 1240-10-31 about 03:27 LMT.
        modern_month=11 if date >= (1240,10,31) else 10
        records.append((date,jd,gz,jianchu(branch,old_month),
                        jianchu(branch,modern_month)))
    return records

def run():
    assert len(PERSIAN)==len(OFFICERS)==12
    assert len(PERSIAN_633_657)==25
    assert sum(bool(flag) for _,flag in PERSIAN_633_657)==6
    assert [633+i for i,(_,flag) in enumerate(PERSIAN_633_657) if flag] == [
        633,638,642,646,650,654]
    transitions=[]
    for i in range(24):
        name,flag=PERSIAN_633_657[i]
        next_name=PERSIAN_633_657[i+1][0]
        step=(PERSIAN.index(next_name)-PERSIAN.index(name))%12
        assert step==5+flag, (633+i,step,5+flag)
        transitions.append(step)
    assert transitions.count(6)==6 and transitions.count(5)==18
    print("HISTORICAL TABLE CONTROL: Yazdigird 633–657, 24/24 annual officer transitions; 6 flagged k.")

    # Branch and seasonal month builder both advance at a Jie boundary:
    # this mathematically forces the day officer to repeat.
    for branch,month in product(range(12),repeat=2):
        assert (branch-month)%12==((branch+1)-(month+1))%12
        assert ((branch+1)-month)%12 !=(branch-month)%12
    print("MATHEMATICAL CONTROL: 144/144 Jie-repeat modular identities.")
    assert (365-12)%12==5
    assert (366-12)%12==6
    print("365/366 solar-day hypothesis: after 12 Jie repeats, annual shifts +5/+6.")
    print("LIMIT: historical k=solar leap-day is a hypothesis, NOT directly verified.")

    assert julian_jdn(1240,10,17)==2174258
    assert julian_jdn(1240,10,30)==2174271
    assert julian_jdn(1240,11,1)==2174273
    results=ancient_and_modern_series()
    assert [r[1] for r in results]==[2174270,2174271,2174272,2174273]
    assert [r[2] for r in results]==["癸卯","甲辰","乙巳","丙午"]
    assert [r[3] for r in results]==["执","执","破","危"]
    assert [r[4] for r in results]==["执","破","破","危"]
    differing=[r for r in results if r[3]!=r[4]]
    assert len(differing)==1 and differing[0][0]==(1240,10,30)
    assert results[-1][3]==results[-1][4]=="危"
    for date,jd,gz,old,new in results:
        print("PREDICTION ONLY",date,"JDN",jd,gz,"historical_jie",old,"modern_sun225",new)
    print("HISTORICAL MANUSCRIPT HIT: 1240-11-01 危; does NOT discriminate Jie models.")
    print("UNSCORED ORIGINAL: 1240-10-30 甲辰 十二直; old=执, modern=破.")

    # Prior one-day contradiction stays unresolved, irrespective of this rule.
    assert julian_jdn(1113,1,14)-julian_jdn(660,2,16)+1==165427
    assert 165428-165427==1
    print("UNRESOLVED: 1113 original 165428 vs fixed inclusive count 165427.")
    print("UNREAD: 1094 Western Xia original accumulated day number.")

    try:
        import swisseph as swe
    except ImportError:
        print("SKIPPED modern solar true-crossing validation: pyswisseph not installed.")
        return
    lo=swe.julday(1240,10,29,0,swe.JUL_CAL)
    hi=swe.julday(1240,11,3,0,swe.JUL_CAL)
    for _ in range(55):
        mid=(lo+hi)/2
        lng=swe.calc_ut(mid,swe.SUN,swe.FLG_MOSEPH)[0][0]
        if lng<225:lo=mid
        else:hi=mid
    jd=(lo+hi)/2
    y,m,d,ut_h=swe.revjul(jd,swe.JUL_CAL)
    local_kyoto_h=(ut_h+135.76/15)%24
    assert (y,m,d)==(1240,10,30)
    assert 18.3 <ut_h<18.5
    assert 3.3<local_kyoto_h<3.6
    assert swe.revjul(jd+135.76/15/24,swe.JUL_CAL)[:3]==(1240,10,31)
    print("MODERN SWISS-MOSHIER Sun 225° at 1240-10-30 Julian UT hour",
          round(ut_h,6),"= 1240-10-31 Kyoto LMT hour",
          round(local_kyoto_h,6))
    print("Historical NAOJ Jie Oct30 vs true solar Kyoto Oct31: one CIVIL-DAY shift.")
    print("MODERN ΔT model approx seconds",round(swe.deltat(jd)*86400,1),
          "is not observed medieval ΔT.")

if __name__=="__main__":
    run()
