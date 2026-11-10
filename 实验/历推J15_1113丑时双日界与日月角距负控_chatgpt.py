#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J15 one-day split-calendar candidate and ephemeris negative control.
Pure day-count assertions run with Python standard library.
Optional numeric astronomy requires pyswisseph (swisseph); if absent, prints SKIP.
No historical star-boundary reconstruction or proof of the split-clock hypothesis.
"""
GAN = "甲乙丙丁戊己庚辛壬癸"
ZHI = "子丑寅卯辰巳午未申酉戌亥"
SEX = tuple(GAN[i % 10] + ZHI[i % 12] for i in range(60))
WDAY = ("月", "火", "水", "木", "金", "土", "日")
def jdn_julian(y, m, d):
    a = (14-m)//12
    yy,mm=y+4800-a,m+12*a-3
    return d + (153*mm+2)//5 + 365*yy + yy//4 - 32083

def test_integer_day():
    a, b, c = (jdn_julian(1113,1,14), jdn_julian(1113,1,15), jdn_julian(1268,8,6))
    assert (a,b,c)==(2127595,2127596,2184413)
    anchor=(SEX.index("己巳")-jdn_julian(930,10,3))%60
    assert (SEX[(a+anchor)%60],SEX[(b+anchor)%60],SEX[(c+anchor)%60]) == ("戊申","己酉","丙午")
    assert (WDAY[a%7],WDAY[b%7],WDAY[c%7]) == ("火","水","月")
    assert b-jdn_julian(660,2,15) == 165428
    assert c-jdn_julian(660,2,15) == 222245
    assert (c-a)%60 == 58 and (222245-165428)%60 == 57
    print("E1 PASS: Jan14 戊申/火; Jan15 己酉/水; first 165428 from Feb15 epoch points Jan15.")

def mod_angular_dist(a,b):
    return abs(((a-b+180)%360)-180)

def test_ephemeris():
    try:
        import swisseph as swe
    except ImportError:
        print("EPHEMERIS SKIP: install pyswisseph for conditional physical-angle comparison.")
        return
    obs_sun, obs_moon = 302.64,245.08  # Secondary 2025 estimate, NOT original 360/365.25 star-lodge data.
    target = (obs_moon-obs_sun+180)%360-180
    residuals={}
    for day in (14,15):
        residuals[day]=[]
        for h in (1,2,3):
            # Conditional 135°E local mean solar time ~UTC+9h, location not an actual verified birthplace.
            jd=swe.julday(1113,1,day,h-9,swe.JUL_CAL)
            sun=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
            moon=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]
            elong=(moon-sun+180)%360-180
            err=mod_angular_dist(target,elong)
            residuals[day].append(err)
            print("1113 Jan%d local %02d, Sun %.4f Moon %.4f elong %.4f ref-residual %.4f deg" %
                  (day,h,sun,moon,elong,err))
    assert max(residuals[15]) < min(residuals[14])
    assert 2.0 < residuals[15][1] < 4.0
    assert 14.0 < residuals[14][1] < 16.0
    print("E1 COND PASS: fixed 2025 derived λ estimates prefer physical Jan15, NOT ancient-star-unit verification.")

if __name__ == "__main__":
    test_integer_day()
    test_ephemeris()
