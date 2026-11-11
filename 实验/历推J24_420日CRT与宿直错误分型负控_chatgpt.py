#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J24, fixed historical 930 房 lodge phase; two independent modular constraints.
This models continuous 28-day day-lodge, NOT physical lunar ecliptic longitude.
Tests historical dated positive controls and SYNTHETIC mutations only.
No 877 actual row-level error data is available from the accessed abstract.
"""
from math import gcd, lcm

LODGES=tuple("角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split())
STEMS="甲乙丙丁戊己辛庚壬癸"  # overwritten below to avoid mistyped stem index
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
ANCHOR=2061016            # 930-10-03 Julian, P4071 己巳/星期日/房日兔
ANCHOR_LODGE=LODGES.index("房")

def jdn_julian(y,m,d):
    a=(14-m)//12
    yy,mm=y+4800-a,m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def sex_index(jdn):
    return (jdn+49)%60

def sex_name(jdn):
    i=sex_index(jdn)
    return STEMS[i%10]+BRANCHES[i%12]

def weekday(jdn):
    return jdn%7  # Monday=0

def lodge_index(jdn):
    return (ANCHOR_LODGE + jdn-ANCHOR)%28

def recover_420_from_sex_and_week(g, w):
    """Chinese remainder theorem: 60 inverse mod7 = 2."""
    r60=(g-49)%60
    return (r60+60*((w-r60)*2%7))%420

def predicted_lodge_from_sex_and_week(g,w):
    state=recover_420_from_sex_and_week(g,w)
    return LODGES[(ANCHOR_LODGE+state-ANCHOR)%28]

def residue28_from_lodge(name):
    # Relative to the physically documented P4071 day-lodge at ANCHOR.
    return (ANCHOR+LODGES.index(name)-ANCHOR_LODGE)%28

def check_lodge_against_sex_week(g,w,name):
    r60=(g-49)%60
    r28=residue28_from_lodge(name)
    week_valid=(r28%7 == w)
    four_valid=((r60-r28)%4 == 0)
    predicted=predicted_lodge_from_sex_and_week(g,w)
    return (week_valid,four_valid,name==predicted)

def verify():
    assert lcm(60,7,28)==lcm(60,7)==lcm(60,28)==420
    assert gcd(60,28)==4 and 60*28//420==4
    assert ANCHOR==jdn_julian(930,10,3)
    assert sex_name(ANCHOR)=="己巳" and weekday(ANCHOR)==6
    assert LODGES[lodge_index(ANCHOR)]=="房"
    states=set()
    pairs=set()
    for j in range(420):
        g,w=sex_index(j),weekday(j)
        k=recover_420_from_sex_and_week(g,w)
        assert k==j
        assert predicted_lodge_from_sex_and_week(g,w)==LODGES[lodge_index(j)]
        assert check_lodge_against_sex_week(g,w,LODGES[lodge_index(j)])==(True,True,True)
        states.add((g,w))
        pairs.add((g,lodge_index(j)))
    assert len(states)==len(pairs)==420
    assert len({(j%7,lodge_index(j)) for j in range(420)})==28
    # All 27 nonzero circular offsets are detected in one of two layers.
    base=jdn_julian(1171,10,31)
    g,w=sex_index(base),weekday(base)
    assert sex_name(base)=="壬寅" and w==6 and LODGES[lodge_index(base)]=="星"
    for offset in range(1,28):
        mutated=LODGES[(lodge_index(base)+offset)%28]
        week_ok,four_ok,overall=check_lodge_against_sex_week(g,w,mutated)
        assert not overall
        if offset%7==0:
            assert offset in (7,14,21)
            assert week_ok and not four_ok
        else:
            assert not week_ok
    other=jdn_julian(1047,10,22)
    assert base-other==45300
    assert 45300%60==0 and 45300%7==3 and 45300%28==24
    assert sex_name(other)=="壬寅" and weekday(other)==3
    assert LODGES[lodge_index(other)]=="角"
    assert predicted_lodge_from_sex_and_week(sex_index(other),weekday(other))=="角"
    assert predicted_lodge_from_sex_and_week(g,w)=="星"
    # Preserve negative-space controls, NOT misreport as verified manuscript text.
    source_missing=jdn_julian(1369,1,6)
    assert sex_name(source_missing)=="甲子" and LODGES[lodge_index(source_missing)]=="氐"
    newyear986=jdn_julian(986,2,12)
    assert sex_name(newyear986)=="庚午" and weekday(newyear986)==4
    assert LODGES[lodge_index(newyear986)]=="牛"
    print("PASS J24: CRT 60+7 -> 420 uniquely predicts 28宿; 420 states tested")
    print("PASS J24: 1171 vs 1047 same 干支; different weekday already decides lodges")
    print("PASS J24: all 27 synthetic lodge mutations fail: 7/14/21 keep weekday but fail mod4")
    print("UNKNOWN: 877 BD16365 true wrong rows inaccessible; no manuscript fault identified")
    print("PREDICTION ONLY: 1369-01-06 historical 1368-11-27 甲子 missing lodge -> 氐")

if __name__=="__main__":
    verify()
