#!/usr/bin/env python3
"""J44: independent reproducible arithmetic, no external packages.

Sources: van Dalen 2021 PAL Texts 2, Table 46 pp224-225 and commentary pp457-458;
Zieme 2023 JHA DOI 10.1177/00218286221140848 for the Ptolemaic 10-degree
table (NOT its historical numerical entries); Kaye 1919 paper pp165-166 as
previously indexed in J43 (NOT independently inspected Sanskrit manuscripts).
This is a SYNTHETIC matched-input test, not an ancient birth chart.
"""
from math import acos, asin, atan2, cos, degrees, radians, sin, tan
RATE = 360 / 23.9344696
EPS_KUSH = 23 + 35/60
# Table 46: 36N edited historical oblique ascension time-degrees, normalized at Aries 0.
HIST_36 = {
    42:27+53/60,   # Taurus 12
    60:42+13/60,   # Taurus 30
    90:71+30/60,   # Gemini 30
    120:106+39/60, # Cancer 30
    144:136+13/60, # Leo 24
    145:137+27/60, # Leo 25
    146:138+41/60, # Leo 26
    150:143+35/60, # Leo 30
}

def rising_longitude(phi, theta, eps):
    p, t, e = map(radians, (phi, theta, eps))
    A = cos(p)*cos(t)
    B = cos(p)*sin(t)*cos(e) + sin(p)*sin(e)
    first = degrees(atan2(-A, B)) % 360
    for longitude in (first, (first+180)%360):
        lam = radians(longitude)
        ra = atan2(cos(e)*sin(lam), cos(lam))
        if sin(t-ra) < 0:
            return longitude
    raise AssertionError("east horizon missing")

def rising_time_angle(phi, longitude, eps):
    p, l, e = map(radians, (phi, longitude, eps))
    ra = atan2(cos(e)*sin(l), cos(l))
    dec = asin(sin(e)*sin(l))
    h = -acos(-tan(p)*tan(dec))
    return (degrees(ra+h)+90) % 360

def exact_asc_after_sunrise(phi, sun, hours, eps):
    R = (rising_time_angle(phi, sun, eps) + hours*RATE) % 360
    return rising_longitude(phi, (R-90)%360, eps)

def inverse_linear(table, target):
    ss = sorted(table.items())
    for (x0,y0),(x1,y1) in zip(ss,ss[1:]):
        if y0 <= target <= y1:
            return x0+(target-y0)*(x1-x0)/(y1-y0)
    raise ValueError("target outside registered ancient nodes")

def two_hour_arc(phi, sun, eps=23.5):
    actual = exact_asc_after_sunrise(phi,sun,2,eps)
    return (actual-sun)%360

def main():
    hours = 7+17/60
    indian = 120+30*(7*60+17-55-117-141)/148
    assert abs(indian-145.13513513513513)<1e-10
    R_target = HIST_36[42]+hours*RATE
    k = inverse_linear(HIST_36, R_target)
    exact_historical_eps = exact_asc_after_sunrise(36,42,hours,EPS_KUSH)
    exact_235 = exact_asc_after_sunrise(36,42,hours,23.5)
    assert abs(R_target-137.4324498928246)<1e-8
    assert abs(k-144.9857701833713)<1e-8
    assert abs(exact_historical_eps-144.98771213400175)<1e-8
    assert abs(exact_235-145.02161839246088)<1e-8
    R0_exact = rising_time_angle(36,42,EPS_KUSH)
    assert abs(R0_exact-27.883227363748347)<1e-9
    # Synthetic 10-degree grid: this is NOT a historical Almagest 36N table.
    R_exact = (R0_exact+hours*RATE)%360
    x0, x1 = 140,150
    R140 = rising_time_angle(36,140,EPS_KUSH)
    R150 = rising_time_angle(36,150,EPS_KUSH)
    mock10 = x0+(R_exact-R140)/(R150-R140)*(x1-x0)
    assert abs(mock10-144.99549470381402)<1e-7
    segments = [
        (HIST_36[60]-HIST_36[42])*60/RATE,
        (HIST_36[90]-HIST_36[60])*60/RATE,
        (HIST_36[120]-HIST_36[90])*60/RATE,
        (HIST_36[150]-HIST_36[120])*60/RATE,
    ]
    assert all(abs(a-b)<0.005 for a,b in zip(segments,[57.177,116.814,140.216,147.330]))
    print("R_target:", round(R_target,9), "hist_ASC:", round(k,9))
    print("exact epsilon23d35m:", round(exact_historical_eps,9),
          "hist minus exact arcmin:", round(60*(k-exact_historical_eps),5))
    print("India old table:",round(indian,9),
          "India minus exact eps23d30m arcmin:",round(60*(indian-exact_235),5))
    print("synthetic10d asc:",round(mock10,9),
          "minus exact arcmin:",round(60*(mock10-exact_historical_eps),5))
    print("Full sign rise-time parts (minutes):", [round(x,3) for x in segments])
    eq_lats=[two_hour_arc(p,0) for p in (0,20,36,55)]
    seasonal=[two_hour_arc(36,s) for s in (0,90,180,270)]
    assert all(abs(a-b)<0.025 for a,b in zip(eq_lats,[32.279,37.705,44.852,65.914]))
    assert all(abs(a-b)<0.025 for a,b in zip(seasonal,[44.852,25.881,24.831,30.933]))
    print("2h ecliptic arc at equinox lat0/20/36/55:",[round(v,3) for v in eq_lats])
    print("2h ecliptic arc at 36N sun0/90/180/270:",[round(v,3) for v in seasonal])
    print("LIMIT: historical numerical table edited; manuscript scan not independently read; no E3 birth-chart blind sample, no E5 direct lineage.")

if __name__=="__main__":
    main()
