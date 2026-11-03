#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推66：《九执历》朔虚分候选语义、714真实合朔与57年春分朔三控制。

Source layer: 晋书·律历志 (朔虚=日法−朔小余),
新唐书·大衍历 (3040−1613=1427), 新唐书·九执历 (历首朔虚126),
开元占经卷104 (703、169、429).
The Chinese historical complement usage does NOT establish that the
Indian→Chinese translated Jiuzhi epoch uses the identical register.
Arithmetic alone (stdlib) runs unconditionally. Swiss Ephemeris
(pyswisseph) Moshier is optional; not a native Tang/Indian calculation.
Calendar labels: PROLEPTIC JULIAN, TT−UT estimated by Swiss Ephemeris.
No independent stellar position/precession correction is applied to
tropical geocentric solar/moon longitudes.
"""
from __future__ import annotations
from math import floor

BASE=703
N=21150
EMPTY_NUMERATOR=11
XI=169
DIRECT_429=169+429
COMP_126=(BASE-126-(EMPTY_NUMERATOR*N)%BASE)%BASE
SITE_LON=108.94

def jz(c:int,n:int=N)->tuple[int,int,int]:
    q,r=divmod(EMPTY_NUMERATOR*n+c,BASE)
    return (q,r,n-q)

def historic_term_controls()->None:
    # 晋书·律历志五星 all give '朔小余 + 朔虚分 = 日法'.
    five={"木":(4093,466),"火":(3627,932),"土":(1674,2885),
          "金":(3535,1024),"水":(2419,2140)}
    for name,(small,void) in five.items():
        assert small+void==4559, (name,small,void)
    # 新唐书大衍历 月策余1613, 通法3040 and 朔虚1427.
    assert 3040-1613==1427
    # IMPORTANT: 九执历 mean-month remainder 373 -> 330, not 126.
    assert BASE-373==330
    assert 30*692==703*29+373
    print("Classical complements: Jin 5/5; DaYan 3040-1613=1427; "
          "Jiuzhi mean-month void=330, distinct from epoch void=126.")

def arithmetic_and_negative_controls()->None:
    assert COMP_126==620
    assert (EMPTY_NUMERATOR*N)%703==660
    for name,c in [
      ("H1 small=126",XI),
      ("H2 complement void=126",COMP_126),
      ("H3 directly add 429",DIRECT_429),
    ]:
        q,r,d=jz(c)
        assert (q,d)==(331,20819)
        print(name, "epoch c",c,"small r",r,
              "complement",703-r,"missing q",q,"elapsed days",d)
    assert jz(169)[1]==126
    assert jz(620)[1]==577
    assert BASE-jz(620)[1]==126
    assert jz(598)[1]==555
    assert (657+57)==714
    # Julian elapsed-days independently for the ancient JD dates.
    def jdn(y:int,m:int,d:int)->int:
        a=(14-m)//12
        yy=y+4800-a
        mm=m+12*a-3
        return d+(153*mm+2)//5+365*yy+yy//4-32083
    assert jdn(714,3,20)-jdn(657,3,20)==20819
    assert jdn(714,3,21)-jdn(657,3,20)==20820
    print("PASS E1 integer register tests: date alone cannot separate H1/H2/H3.")

def ephemeris_canaries()->None:
    try:
        import swisseph as swe
    except ImportError:
        print("SKIP astronomical check: pyswisseph not installed.")
        return
    flags=swe.FLG_MOSEPH
    def jd(y,m,d):
        return swe.julday(y,m,d,0,swe.JUL_CAL)
    def e(j):
        moon=swe.calc_ut(j,swe.MOON,flags)[0][0]
        sun=swe.calc_ut(j,swe.SUN,flags)[0][0]
        return (moon-sun+180)%360-180
    def sun(j):
        return swe.calc_ut(j,swe.SUN,flags)[0][0]
    def conjunction(y,m,d):
        start=jd(y,m,d)-1
        for i in range(240):
            l=start+i/48
            r=l+1/48
            if -40<e(l)<0<e(r)<40:
                for _ in range(55):
                    mid=(l+r)*0.5
                    if e(mid)>0:r=mid
                    else:l=mid
                return (l+r)*0.5
        raise ValueError(f"No conjunction near {(y,m,d)}")
    conj657=conjunction(657,3,20)
    conj714feb=conjunction(714,2,19)
    conj714mar=conjunction(714,3,20)
    for lbl,j in [("657 spring",conj657),
                  ("714 February",conj714feb),
                  ("714 spring",conj714mar)]:
        ut=swe.revjul(j,swe.JUL_CAL)
        lmt=swe.revjul(j+SITE_LON/360,swe.JUL_CAL)
        print(lbl,"UT Julian",ut,"Chang'an LMT Julian",lmt,
              "Sun tropical λ",round(sun(j),6),
              "DeltaT min",round(swe.deltat(j)*1440,3))
    assert swe.revjul(conj657+SITE_LON/360,swe.JUL_CAL)[:3]==(657,3,21)
    assert swe.revjul(conj714mar+SITE_LON/360,swe.JUL_CAL)[:3]==(714,3,20)
    assert swe.revjul(conj714feb+SITE_LON/360,swe.JUL_CAL)[:3]==(714,2,19)
    assert abs((conj714mar-conj657)-20818.704472)<0.00001
    assert abs(sun(conj657)-sun(conj714mar))<0.12
    assert abs((sun(conj657)-sun(conj714feb)))>25
    print("PASS E1 modern retrocomputed conjunction canaries, NOT native Jiuzhi.")

def main()->None:
    historic_term_controls()
    arithmetic_and_negative_controls()
    ephemeris_canaries()

if __name__=="__main__":
    main()
