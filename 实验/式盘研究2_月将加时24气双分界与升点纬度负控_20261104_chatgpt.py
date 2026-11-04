#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""式盘支线2：月将加时、24气节/中气错位、真实升点纬度负控。

历史文献：李筌《太白阴经》卷十(传世后代校本)；
杨惟德《景祐六壬神定经》卷二释擘度/释日度/释造式/释用式；
陈公献(明)《六壬指南》卷一。
NOTE: This model implements the LATER conventional fixed 中气 rule, NOT
the original astronomical mansion-degree switch described in 景祐.
Modern obliquity is controlled geometry, not a reconstruction of a Han disk.
"""
import math

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
TERMS = ("立春","雨水","惊蛰","春分","清明","谷雨","立夏","小满",
         "芒种","夏至","小暑","大暑","立秋","处暑","白露","秋分",
         "寒露","霜降","立冬","小雪","大雪","冬至","小寒","大寒")

def month_build(k):
    """后世以节换月建：k=0立春为寅，双节令切换一次。"""
    return (2 + k//2)%12

def month_general(k):
    """明清以中气换月将：雨水后亥、春分后戌。"""
    return (-((k+1)//2))%12

def upper_on_lower(ground, general, hour):
    """把月将放在地盘占时支上，其他按地支顺序布满。"""
    return (ground+general-hour)%12

def true_ascendant(sun_longitude, local_apparent_hour, latitude, obliquity=23.439):
    """True ecliptic rising horizon intersection. Independent of symbolic disk.

    Coordinates: ecliptic r=(cos L,sin L cos e,sin L sin e);
    local zenith z=(cos f cos theta,cos f sin theta,sin f).
    Solve z.r=0, select rising root (positive dz.r/d sidereal angle).
    """
    sl, e, f = map(math.radians, (sun_longitude,obliquity,latitude))
    ra = math.atan2(math.sin(sl)*math.cos(e),math.cos(sl))
    theta = ra + math.radians(15*(local_apparent_hour-12))
    a = math.cos(f)*math.cos(theta)
    c = math.cos(f)*math.sin(theta)*math.cos(e)+math.sin(f)*math.sin(e)
    x = math.atan2(-a,c)
    for root in (x,x+math.pi):
        root%=2*math.pi
        change=math.cos(f)*(-math.sin(theta)*math.cos(root)
                            +math.cos(theta)*math.sin(root)*math.cos(e))
        if change>1e-9: return math.degrees(root)
    raise ValueError("Horizon singularity")

def tests():
    assert len(BRANCHES)==12 and len(TERMS)==24
    for k in range(24):
        B,J=month_build(k),month_general(k)
        assert (B+J)%12 == (2 if k%2==0 else 1)
        if k:
            if k%2==0:
                assert B==(month_build(k-1)+1)%12
                assert J==month_general(k-1)
            else:
                assert B==month_build(k-1)
                assert J==(month_general(k-1)-1)%12
    assert [BRANCHES[month_build(k)] for k in range(6)]==list("寅寅卯卯辰辰")
    assert [BRANCHES[month_general(k)] for k in range(6)]==list("子亥亥戌戌酉")
    all_rotations={tuple(upper_on_lower(i,J,H) for i in range(12))
                   for J in range(12) for H in range(12)}
    assert len(all_rotations)==12
    assert all(sum((J-H)%12==R for J in range(12) for H in range(12))==12
               for R in range(12))
    # 唐、宋传本例：地盘丑1安亥将11，地盘寅2天盘即子0
    assert upper_on_lower(1,11,1)==11
    assert upper_on_lower(2,11,1)==0
    # Solar equinox just AFTER switch, 后世月将=戌10; 09:30 local true Sun
    # time falls in 巳时5. Symbolic rotation stays 5 for every latitude.
    lat=(0,20,40,55)
    asc=[true_ascendant(0,9.5,p) for p in lat]
    assert [int(x//30) for x in asc]==[1,2,2,3]
    assert 35<max(asc)-min(asc)<37
    for e in (23.3,23.439,23.6):
        assert [int(true_ascendant(0,9.5,p,e)//30) for p in lat]==[1,2,2,3]
    # 景祐宿度 TEXTUAL boundary control: 春分在奎2度50分，戌将
    # 从奎5度起；冬至斗6度26分，丑将从斗12度起。
    # Assuming sexagesimal? 100-fen/du is only a *conditional* numeric scale.
    assert 5 > 2+50/100
    assert 12 > 6+26/100
    print("24 terms: B+J mod12 is 2 before 中气 and 1 after 中气")
    for k in (0,1,2,3,4,5,8,9,10,11,20,21):
        print(TERMS[k],(315+15*k)%360,BRANCHES[month_build(k)],
              BRANCHES[month_general(k)])
    print("144 month-general/hour input pairs -> 12 distinct board rotations")
    print("Spring equinox, 09:30 local apparent solar time: J=戌 H=巳 R=5")
    print("Latitude => true tropical ascendant (degrees, sector0..11):",
          [(p,round(x,3),int(x//30)) for p,x in zip(lat,asc)])
    print("Song 景祐 text spring equinox 奎2度50分 precedes 戌 switch 奎5度;")
    print("Song winter solstice 斗6度26分 precedes 丑 switch 斗12度.")
    print("PASS E1 arithmetic and coordinate negative control. E3 ancient sky pending.")

if __name__=="__main__":
    tests()
