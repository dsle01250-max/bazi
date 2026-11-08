#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推92L：1220-06-17深半影月食时基、初更日落几何与条件性半影深度。

标准库；所有天文输入明确来自EclipseWise/Fred Espenak或NASA。
不是独立星历积分，不是古人真实时钟，亦不包含人眼亮度模型。
作者：ChatGPT-Web 2026-11-08
"""
from decimal import Decimal as D
from math import sin, cos, tan, acos, asin, radians, degrees, sqrt

LAT = 39.654167
LON = D("66.959722")  # east degrees, US NGA geographical name dataset
TD = D(17 * 3600 + 47 * 60) + D("12.4")  # DE406/EclipseWise
DT = D("670.1")
UT1 = TD - DT
P1_UT1 = D(15 * 3600 + 21 * 60) + D("16.1")
P4_UT1 = D(19 * 3600 + 50 * 60) + D("53.2")
OLD_PAPER_LOCAL = D(21 * 3600 + 40 * 60)
PAPER_FIRST_WATCH_END = D(21 * 3600 + 18 * 60)
SOLAR_DECL = 23 + 30 / 60 + 24.2 / 3600  # Sun at greatest eclipse, DE406
MOON_SEMI_DIAMETER = (15 + 1.8/60) / 60  # degrees
PENUMBRA_RADIUS = 1.1931  # degrees
D_MIN = 0.9702  # axis-center distance at greatest eclipse, degrees

def format_clock(seconds):
    t = float(seconds) % 86400
    hh, rem = divmod(t, 3600)
    mm, ss = divmod(rem, 60)
    return f"{int(hh):02d}:{int(mm):02d}:{ss:05.2f}"

def sunset_watch_end(altitude_deg):
    """Solar-hour-angle approximation, local apparent solar clock, NOT mean solar clock.
    To compare with eclipse LMT, assume equation-of-time = 0 as a bounded conditional model.
    """
    phi, dec, h = map(radians, (LAT, SOLAR_DECL, altitude_deg))
    cos_hour_angle = (sin(h) - sin(phi)*sin(dec))/(cos(phi)*cos(dec))
    H = degrees(acos(cos_hour_angle))
    day_hours = 2*H/15
    night_hours = 24-day_hours
    sunset = 12 + day_hours/2
    end_first_watch = sunset + night_hours/5
    return day_hours, night_hours, sunset, end_first_watch

def conditional_pen_magnitude(t_local, p1_local, mid_local):
    """Hypothesis: near-constant Moon apparent motion in the projected shadow plane.
    Derive speed from P1 and mid. Returns geometric overlapping diameter fraction,
    NOT observable visual darkness and NOT a new NASA measurement.
    """
    t = float(t_local)
    p1, mid = float(p1_local), float(mid_local)
    contact_dist = PENUMBRA_RADIUS + MOON_SEMI_DIAMETER
    speed_deg_per_min = sqrt(contact_dist**2 - D_MIN**2) / ((mid-p1)/60)
    x = speed_deg_per_min * ((t-mid)/60)
    dist = sqrt(D_MIN**2 + x*x)
    return max(0, min(1, (contact_dist - dist)/(2*MOON_SEMI_DIAMETER)))

def main():
    offset = LON * D(240)  # seconds east of Greenwich
    mid_local = UT1 + offset
    p1_local = P1_UT1 + offset
    p4_local = P4_UT1 + offset
    paper_gap = mid_local - OLD_PAPER_LOCAL
    req_lon = (OLD_PAPER_LOCAL - UT1)/D(240)
    req_dt = TD + offset - OLD_PAPER_LOCAL

    assert UT1 == D(17*3600+36*60) + D("2.3")
    assert abs(float(mid_local - (22*3600+4*60))) < 20
    assert D("23") < paper_gap / D(60) < D("25")
    assert D("60") < req_lon < D("62")
    assert req_dt - DT == paper_gap

    print("=== 1220-06-17: ephemeris and conditional historical-clock comparison ===")
    print("DE406 greatest TD:", format_clock(TD), "ΔT:", DT, "s")
    print("UT1:", format_clock(UT1), "lon:", LON, "east offset:", format_clock(offset))
    print("Samarkand LMT P1:", format_clock(p1_local))
    print("Samarkand LMT greatest:", format_clock(mid_local))
    print("Samarkand LMT P4:", format_clock(p4_local), "(next local day)")
    print("Scholar paper 21:40 gap (minutes):", round(float(paper_gap / D(60)),6))
    print("If ΔT fixed, implied longitude E:", round(float(req_lon),6))
    print("If longitude fixed, required ΔT seconds:", round(float(req_dt),3))
    print("NASA catalog variant (TD17:47:16 ΔT672): UT1=17:36:04; local ~22:03:54")

    for altitude in (0, -0.833):
        day,night,sunset,watch = sunset_watch_end(altitude)
        sec_watch = D(str(watch*3600))
        mag = conditional_pen_magnitude(sec_watch,p1_local,mid_local)
        print(f"h0={altitude:+.3f} deg; day={day:.6f}h night={night:.6f}h "
              f"sunset={format_clock(D(str(sunset*3600)))} "
              f"first-watch-end={format_clock(sec_watch)} "
              f"conditional_pen_magnitude={mag:.6f}")
        assert 9.0 < night < 9.3
        assert 21*3600+10*60 < float(sec_watch) < 21*3600+22*60
        assert 0.7 < mag < 0.9

    paper_mag = conditional_pen_magnitude(PAPER_FIRST_WATCH_END,p1_local,mid_local)
    mag_at_greatest = conditional_pen_magnitude(mid_local,p1_local,mid_local)
    print("Magnitude at paper first-watch end 21:18 (conditional):",round(paper_mag,6))
    print("Magnitude at greatest (input geometry reconstruction):",round(mag_at_greatest,6))
    print("Time before greatest at 21:18 (min):",round(float((mid_local-PAPER_FIRST_WATCH_END)/D(60)),6))
    print("Time since P1 at 21:18 (min):",round(float((PAPER_FIRST_WATCH_END-p1_local)/D(60)),6))
    assert abs(mag_at_greatest - 0.94484) < 0.002
    assert .79 < paper_mag < .84

    for mins_shift in (-15,0,15):
        shifted = PAPER_FIRST_WATCH_END + D(mins_shift*60)
        print("watch-end mean/true-time ±15m sensitivity:",mins_shift,
              round(conditional_pen_magnitude(shifted,p1_local,mid_local),6))
    print("PASS: fixed-source timing / basic solar geometry / conditional shadow overlap.")
    print("WARNING: no historical eye-detection threshold or original source small-print attribution inferred.")

if __name__=="__main__":
    main()
