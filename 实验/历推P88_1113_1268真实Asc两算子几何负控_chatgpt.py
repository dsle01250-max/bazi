#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P88: conditional true-ascendant geometry, 1113 vs 1268 Japanese charts.
Needs pyswisseph / Swiss Ephemeris 2.10.03; no network. No claim of ancient
provenance or documented birthplaces. All timestamps are Julian calendar + LMT.
"""
import math
import swisseph as swe

LON, LAT = 135.75, 35.0  # hypothetical Heian-kyo reference, not birthplace
SIGNS = ("Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
         "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces")

def jd_at(y, m, d, local_hour, lon=LON):
    return swe.julday(y, m, d, local_hour - lon / 15.0, swe.JUL_CAL)

def asc(jd, lat=LAT, lon=LON):
    return swe.houses_ex(jd, lat, lon)[1][0]

def manual_horizon_asc(jd, lat=LAT, lon=LON):
    # Equatorial zenith dot ecliptic unit vector must be zero on horizon:
    # A*cos(lambda)+B*sin(lambda)=0. Select EASTERN of two intersections.
    theta = math.radians((swe.sidtime(jd) * 15 + lon) % 360)
    eps = math.radians(swe.calc_ut(jd, swe.ECL_NUT, swe.FLG_MOSEPH)[0][0])
    phi = math.radians(lat)
    a = math.cos(phi) * math.cos(theta)
    b = math.cos(phi) * math.sin(theta) * math.cos(eps) + math.sin(phi) * math.sin(eps)
    x = math.degrees(math.atan2(-a, b)) % 360
    r = math.radians(x)
    east = -math.sin(theta) * math.cos(r) + math.cos(theta) * math.cos(eps) * math.sin(r)
    return x if east >= 0 else (x + 180) % 360

def moon(jd):
    return swe.calc_ut(jd, swe.MOON, swe.FLG_MOSEPH)[0][0]

def sun(jd):
    return swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH)[0][0]

def sign(deg):
    return SIGNS[int((deg % 360) // 30)]

def ascf(y, mo, day, hour, lat=LAT, lon=LON):
    return asc(jd_at(y, mo, day, hour, lon), lat, lon)

def threshold_1113(lat=LAT):
    lo, hi = 1.0, 4.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if ascf(1113,1,15,mid,lat) < 240: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def main():
    print("Swiss engine:", swe.version)
    j1 = jd_at(1113,1,15,2)
    j2 = jd_at(1268,8,6,22)
    assert abs(j1 - 2127595.20625) < 1e-7
    assert abs(j2 - 2184413.039583333) < 1e-7
    for year,jd,asc_expected,moon_expected,sun_expected,expected_asc,expected_moon in [
        (1113,j1,229.7506792037,240.7538201512,301.3086577806,"Scorpio","Sagittarius"),
        (1268,j2,34.1025573480,95.5843285665,141.0549561944,"Taurus","Cancer"),
    ]:
        aa,mm,ss = asc(jd),moon(jd),sun(jd)
        assert abs(aa - asc_expected) < 0.01
        assert abs(mm - moon_expected) < 0.01
        assert abs(ss - sun_expected) < 0.01
        assert sign(aa) == expected_asc and sign(mm) == expected_moon
        independent = manual_horizon_asc(jd)
        assert abs(aa - independent) < 1e-7
        print(year, "JD_UT", jd, "ASC",aa, sign(aa),
              "Moon",mm,sign(mm),"Sun",ss,
              "independent horizon delta(deg)",aa-independent)
    # Latitude/time sensitivity; exact birth sites unknown.
    asc1113_at2 = [ascf(1113,1,15,2,phi) for phi in [25,30,35,40,45]]
    assert all(210 <= x < 240 for x in asc1113_at2)
    assert 2.80 < threshold_1113() < 2.86
    asc1268 = [ascf(1268,8,6,hh,phi)
               for phi in [25,30,35,40,45]
               for hh in [21,21.5,22,22.5,23]]
    assert min(asc1268) > 0 and max(asc1268) < 90
    for hh in [21,22,23]:
        assert 90 <= moon(jd_at(1268,8,6,hh)) < 120
    for hh in [1,2,3]:
        assert 240 <= moon(jd_at(1113,1,15,hh)) < 270
    wrong = moon(jd_at(1113,1,14,2))
    assert 210 <= wrong < 240
    print("1113 wrongly shifted full previous day Moon:", wrong,sign(wrong))
    print("1113 02 ASC latitude25..45:",min(asc1113_at2),max(asc1113_at2))
    print("1113 35N Scorpio->Sag threshold LMT h:", threshold_1113())
    print("1268 ASC 25..45N 21..23 LMT:",min(asc1268),max(asc1268))
    # A single modern Indian sidereal convention is only a control, not
    # a reconstruction of all ancient sidereal zodiacs.
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    for yr,j in [(1113,j1),(1268,j2)]:
        ay = swe.get_ayanamsa_ut(j)
        m = (moon(j)-ay)%360
        print("modern Lahiri",yr,"ayanamsa",ay,"Moon",m,sign(m))
    # A solar event under explicit weather/elevation assumptions; this
    # does NOT define what a historical text called 平明.
    jmid = jd_at(1113,1,15,0)
    for label,flag in [
        ("apparent sunrise",swe.CALC_RISE),
        ("civil morning twilight",swe.CALC_RISE|swe.BIT_CIVIL_TWILIGHT),
    ]:
        _,event=swe.rise_trans(jmid,swe.SUN,flag,
                               (LON,LAT,0.0),atpress=1013.25,attemp=5,
                               flags=swe.FLG_MOSEPH)
        solarLMT=((event[0]-swe.julday(1113,1,15,0,swe.JUL_CAL))*24
                  +LON/15)%24
        print(label,"1113 LMT hour",solarLMT)
    print("PASS geometry, historical sign labels conditional, time/latitude controls.")
    print("UNPROVEN: birthplaces; literal time mapping; ancient algorithm; independent holdout.")
if __name__ == "__main__":
    main()
