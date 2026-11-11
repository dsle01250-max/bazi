#!/usr/bin/env python3
"""J46: Sūrya Siddhānta native rising-sign algorithm and Burgess 1858 example.

Evidence:
- Received Sanskrit recension 3.43-51 (multiple digital e-text sites, not scanned manuscripts).
- E. Burgess's 1858 worked example in his 1860 published translation, pp265-267:
  Washington 38°54'N, sun longitude 42°, after sunrise 18 nadi 12 vinadi
  3 prana = 6555 prana, chart sign-rise durations supplied by the editor.
- Kaye 1919's 36°/42°/7h17 demonstration uses 13th-century Arabic tables,
  NOT a second independently witnessed ancient Indian birth chart.
Numerical geometry is a modern conditional comparator. No external packages.
"""
from fractions import Fraction
from math import asin, acos, atan2, cos, degrees, radians, sin, tan

SUN=42
PHI=38+54/60
HOURS=7+17/60
SIDEREAL_RATE=360/23.9344696

def time_from_sunrise_prana(nadi=18, vinadi=12, prana=3):
    return 360*nadi+6*vinadi+prana

def historic_burgess():
    # First six signs in ascending zodiacal order as Burgess gives them at Washington.
    first=[1092,1312,1733,2137,2278,2248]
    full=first+first[::-1]  # second six mirrored by the old rule
    assert sum(first)==10800 and sum(full)==21600
    t=time_from_sunrise_prana()
    assert t==6555 and t*4/60==437
    rem_taurus=Fraction(18,30)*first[1]
    assert rem_taurus==Fraction(3936,5) # 787.2 prana
    rounded_old=787
    remaining=t-rounded_old-first[2]-first[3]
    assert remaining==1898
    lagna=120+30*remaining/first[4]
    raw_lagna=120+30*(t-rem_taurus-first[2]-first[3])/first[4]
    assert abs(lagna-144.99561018437)<1e-9
    assert abs(raw_lagna-144.992976295)<1e-8
    return t,rem_taurus,remaining,lagna,raw_lagna,first

def asc_from_geometry(phi=PHI,sun=SUN,hours=HOURS,eps=24,rate=SIDEREAL_RATE):
    p,s,e=map(radians,(phi,sun,eps))
    ra=atan2(cos(e)*sin(s),cos(s))
    dec=asin(sin(e)*sin(s))
    H=-acos(-tan(p)*tan(dec))
    theta=(degrees(ra+H)+hours*rate)%360
    th=radians(theta)
    A=cos(p)*cos(th)
    B=cos(p)*sin(th)*cos(e)+sin(p)*sin(e)
    first=degrees(atan2(-A,B))%360
    for lam in (first,(first+180)%360):
        alpha=atan2(cos(e)*sin(radians(lam)),cos(radians(lam)))
        if sin(th-alpha)<0:
            return lam
    raise ValueError("No eastern ecliptic intersection")

def test():
    t,taurus,rem,old,raw,signs=historic_burgess()
    exact24=asc_from_geometry()
    exact235=asc_from_geometry(eps=23.5)
    slow=asc_from_geometry(rate=15)
    old_sine=degrees(asin(1397/3438))
    assert abs(exact24-144.65530940096062)<1e-7
    assert abs(exact235-144.85846428552793)<1e-7
    assert abs(slow-144.41875596377082)<1e-7
    assert abs(old_sine-23.975181903708638)<1e-9
    print("OLD_NATIVE_SIGN_ASCENT_FIRST_6",signs,"HALF_CYCLE",sum(signs))
    print("BURGESS_MODERN_EDITOR_EXAMPLE sun42 lat38deg54 time_prana",t,
          "taurus_remaining",float(taurus),"after_gemini_cancer",rem,
          "lagna_deg_rounded",round(old,9),"no_early_round",round(raw,9))
    print("INTERNAL_CLOSURE: 18nadi 12vinadi 3prana = 6555 = 437 civil min")
    print("IDEAL_SPHERE ε24 rate_sidereal",round(exact24,9),
          "old_minus_model_arcmin",round((old-exact24)*60,4))
    print("CLOCK_NEG_CONTROL ε24 rate15",round(slow,9),
          "eps23.5_sidereal",round(exact235,9))
    print("SIDDHANTA_SINE 1397/3438 arc degrees",round(old_sine,6))
    kaye=120+30*124/148
    assert abs(kaye-145.1351351351)<1e-8
    print("KAYE_1919_36N same_Sun42_same_elapsed_7h17:",round(kaye,9),
          "SOURCE Arabian al-Marrakushi, not independent original Indian table")
    print("EVIDENCE: ancient Sanskrit rule (received text), 1858 editor numerical exercise; 0 independent ancient natal charts; E5 transmission unproven.")
if __name__=="__main__":
    test()
