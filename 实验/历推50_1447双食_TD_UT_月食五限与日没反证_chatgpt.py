#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推50：NASA月食TD/UT勘误 + 1458五限及日没反证。

Only E1 arithmetic and an explicitly approximate NASA phase-center construction.
DO NOT treat this as a physical moonrise, local-eclipse, or historical observation model.
Sources:
  https://eclipse.gsfc.nasa.gov/LEcat5/LE1401-1500.html (entry 08315)
  https://eclipse.gsfc.nasa.gov/LEcat5/LEcatkey.html
  https://eclipse.gsfc.nasa.gov/SEsearch/SEdata.php?Ecl=14470910
  https://zh.wikisource.org/wiki/交食推步法/假令下
"""
from decimal import Decimal as D

SECONDS_PER_DAY = D("86400")
PARTS_PER_DAY = D("10000")
SECONDS_PER_PART = SECONDS_PER_DAY / PARTS_PER_DAY

def sec(hhmmss):
    h, m, s = map(int, hhmmss.split(":"))
    return D(h * 3600 + m * 60 + s)

def clock(seconds):
    seconds = D(seconds)
    if seconds < 0:
        return "-" + clock(-seconds)
    h, rem = divmod(seconds, D(3600))
    m, s = divmod(rem, D(60))
    return f"{int(h):02}:{int(m):02}:{s:06.3f}"

def part_to_sec(part):
    return D(str(part)) * SECONDS_PER_PART

def local_mean_time(ut_sec, longitude_deg_east):
    return D(ut_sec) + D(str(longitude_deg_east)) * D(240)

def main():
    # NASA LEcat5 column is 'TD of Greatest Eclipse', NOT UT.
    moon_td = sec("08:22:29")
    model_delta_t = D(255)
    moon_ut = moon_td - model_delta_t
    assert clock(moon_ut) == "08:18:14.000"
    assert moon_ut == sec("08:18:14")
    beijing = local_mean_time(moon_ut, "116.42")
    hanyang = local_mean_time(moon_ut, "126.98")
    assert beijing == D("57834.80")   # 16:03:54.8
    assert hanyang == D("60369.20")   # 16:46:09.2
    assert hanyang - beijing == D("2534.40")   # 42m14.4s
    # Published 2016 Beijing-modern clock 16:13:48 is not yet proven same time standard.
    assert sec("16:13:48") - beijing == D("593.20")  # 9m53.2s
    # Solar page already publishes both TDT and UT; 254.7s is approximate and rounds.
    sun_td = sec("08:41:40")
    sun_ut_from_delta = sun_td - D("254.7")
    assert abs(sun_ut_from_delta - sec("08:37:25")) < D("0.5")

    # A 1458 retrospective eclipse example for Julian 1447 Sep 24 (not real observation).
    phases = {
        "U1_ancient_initial": D("5622.86"),
        "U2_ancient_total_start": D("6125.72"),
        "maximum_ancient": D("6302.47"),
        "U3_ancient_total_end": D("6479.22"),
        "U4_ancient_end": D("6982.08"),
        "sunset_ancient": D("7431.06"),
        "dusk_ancient": D("7681.06"),
    }
    assert list(phases.values()) == sorted(phases.values())
    assert part_to_sec("6302.47") == D("54453.3408") # 15:07:33.3408
    assert part_to_sec("6982.08") == D("60325.1712") # 16:45:25.1712
    assert part_to_sec("7431.06") == D("64204.3584") # 17:50:04.3584
    before_sunset = part_to_sec("7431.06") - part_to_sec("6982.08")
    assert before_sunset == D("3879.1872") # 1h04m39.1872

    # NASA catalog gives durations (in minutes) Umbral=211.3, Total=80.5.
    # Greatest eclipse is NOT necessarily exact midpoint of contact pairs.
    # Therefore these are approximation ONLY; never claim exact U1/U4 predictions.
    half_umbra_s = D("211.3") * D(30)
    half_totality_s = D("80.5") * D(30)
    approx_u1 = hanyang - half_umbra_s
    approx_u2 = hanyang - half_totality_s
    approx_u3 = hanyang + half_totality_s
    approx_u4 = hanyang + half_umbra_s
    assert (approx_u1, approx_u2, approx_u3, approx_u4) == (
        D("54030.20"), D("57954.20"), D("62784.20"), D("66708.20"))
    # A candidate visibility conflict, NOT yet actual visibility.
    umbral_end_after_old_sunset = approx_u4 - part_to_sec("7431.06")
    assert umbral_end_after_old_sunset == D("2503.8416")
    assert approx_u4 - part_to_sec("6982.08") == D("6383.0288")

    print("NASA Moon: TD",clock(moon_td),"DeltaT",model_delta_t,
          "=> model UT",clock(moon_ut))
    print("Beijing LMT",clock(beijing),"Hanyang LMT",clock(hanyang))
    print("1458 ancient phases (book clock):")
    for name, value in phases.items():
        print(" ",name, str(value), clock(part_to_sec(value)))
    print("NASA model approximate Hanyang U1/U2/max/U3/U4:",
          *[clock(s) for s in (approx_u1,approx_u2,hanyang,approx_u3,approx_u4)])
    print("Ancient end precedes ancient sunset:",clock(before_sunset))
    print("NASA approx U4 after ancient sunset:",clock(umbral_end_after_old_sunset))
    print("HOLD lunar altitude and moonrise on 1447 Sep24 in Hanyang")
    print("HOLD ancient clock, actual photographic sources, DeltaT uncertainty")
    print("HOLD nearest-contact symmetry used for NASA approximate U1/U4")

if __name__ == "__main__":
    main()
