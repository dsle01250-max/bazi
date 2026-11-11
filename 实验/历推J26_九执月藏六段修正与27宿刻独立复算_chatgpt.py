#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J26: exact, self-contained *partial* Jiuzhi-li lunar operators in Kaiyuan Zhanjing 104.

Source: https://www.taijizhidian.com/book/read/11244.html (chapter 推高月,
推月藏, 推定月, 推宿刻; text reconstruction not an autographed Tang manuscript)
Corrected 27 equal-angle astronomical lodges exclude 牛 (800 arcminutes each).
This is NOT 28-day cyclic lodge/day nor 930 horoscope reconstruction.
No epoch constant or true Xiǎoyú '積日' is fabricated.
"""
from fractions import Fraction

ARC_MINUTES_PER_CIRCLE=21600
LODGE_ARCMIN=800
LUNAR_SIX_SEGMENTS_ARCMIN=(77,71,61,47,30,10)
LODGES_27=tuple("娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 女 虚 危 室 壁 奎".split())

def phase_anomaly(mean_lunar_deg, apogee_deg):
    """月藏 = (中月 - 高月) modulo 360°, both at a common epoch."""
    return (Fraction(mean_lunar_deg)-Fraction(apogee_deg))%360

def signed_lunar_equation_arcmin(anomaly_deg):
    """Tables and quadrant folding of 推定月, signed correction in *arcminutes*.
    Half-open endpoints do not change value at 0/90/180/270/360.
    """
    a=Fraction(anomaly_deg)%360
    if a<=180:
        phi=a
        sign=-1
    else:
        phi=a-180
        sign=1
    if phi>90:
        phi=180-phi
    full=int(phi//15)
    gain=Fraction(sum(LUNAR_SIX_SEGMENTS_ARCMIN[:full]),1)
    if full<6:
        gain+=LUNAR_SIX_SEGMENTS_ARCMIN[full]*((phi-15*full)/15)
    return sign*gain

def true_lunar_deg(mean_lunar_deg, apogee_deg):
    ang=phase_anomaly(mean_lunar_deg,apogee_deg)
    return (Fraction(mean_lunar_deg)+signed_lunar_equation_arcmin(ang)/60)%360

def high_moon_variable_motion_deg(accumulated_day_register):
    """Only the D-dependent HIGH-MOON term; do not supply unknown epoch constant."""
    d=Fraction(accumulated_day_register)
    return (d*Fraction(401,3600))%360

def ordinal_and_remainder(true_moon_min_from_lou):
    """宿次: longitude origin '婁為始' internal to this historic model."""
    a=Fraction(true_moon_min_from_lou)%ARC_MINUTES_PER_CIRCLE
    passed=int(a//LODGE_ARCMIN)
    return (LODGES_27[passed],a-passed*LODGE_ARCMIN)

def elapsed_lodge_ke(remainder_arcmin,daily_moon_motion_arcmin):
    """推宿刻: remainder*60 / 月域, in Indian 60-ke per day."""
    rem,motion=Fraction(remainder_arcmin),Fraction(daily_moon_motion_arcmin)
    assert 0<=rem<LODGE_ARCMIN and motion>0
    return rem*60/motion

def test():
    assert len(LODGES_27)==27
    assert "牛" not in LODGES_27 and LODGES_27[0]=="娄" and LODGES_27[-1]=="奎"
    assert LODGE_ARCMIN*len(LODGES_27)==360*60
    assert Fraction(LODGE_ARCMIN,60)==Fraction(40,3)  # 13°20'
    assert sum(LUNAR_SIX_SEGMENTS_ARCMIN)==296  # 4°56'
    assert [signed_lunar_equation_arcmin(a) for a in (0,15,30,45,60,75,90)]==[0,-77,-148,-209,-256,-286,-296]
    assert [signed_lunar_equation_arcmin(a) for a in (105,120,135,150,165,180)]==[-286,-256,-209,-148,-77,0]
    assert [signed_lunar_equation_arcmin(a) for a in (195,225,270,300,345)]==[77,209,296,256,77]
    for a in range(0,360,3):
        assert signed_lunar_equation_arcmin(a+180)==-signed_lunar_equation_arcmin(a)
        assert signed_lunar_equation_arcmin((360-a)%360)==-signed_lunar_equation_arcmin(a)
    # Synthetic register input; NOT ancient epoch result or 930 actual location.
    assert phase_anomaly(100,10)==90
    assert true_lunar_deg(100,10)==Fraction(1426,15)  # 95°04'
    assert phase_anomaly(280,10)==270
    assert true_lunar_deg(280,10)==Fraction(4274,15)  # 284°56'
    assert high_moon_variable_motion_deg(60)==Fraction(401,60) # 6°41'
    assert high_moon_variable_motion_deg(99910)==Fraction(118391,360) # conditional only
    assert ordinal_and_remainder(0)==("娄",0)
    assert ordinal_and_remainder(400)==("娄",400)
    assert ordinal_and_remainder(800)==("胃",0)
    assert ordinal_and_remainder(21600)==("娄",0)
    assert elapsed_lodge_ke(400,800)==30
    assert elapsed_lodge_ke(400,720)==Fraction(100,3)
    # A fixed 28-DAY cycle is not mathematically the same operator as 27 angular sectors:
    assert 27 != 28 and 27*800==21600
    print("PASS J26: 27 equal-sector angular lodges, sans 牛; 800' = 13°20' each")
    print("PASS J26: six corrections up to ±296'=±4°56', all quadrant folding")
    print("PASS J26: example true Moon 95°04'/284°56' from SYNTHETIC mean/apogee")
    print("PASS J26: lunar motion-dependent 宿刻 at 30 and 33⅓ Indian ke")
    print("UNRESOLVED: source epoch constants and true lunar tithi/欠夜 date→積日")
    print("UNRESOLVED: P4071 實仇15873 generator, 930 astronomical lunar position")
if __name__=="__main__":
    test()
