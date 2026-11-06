#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推50：1447年9月24日全月食，汉阳月出与本影末段的独立几何测试。

Dependency: pyswisseph (swisseph 2.10.x); Moshier analytical lunar/solar ephemeris.
Julian calendar, historical date 1447-09-24; local mean solar time (LMT),
NOT modern Korea Standard Time. NASA baseline DeltaT=255s for this 1447 event.
NASA LEcat5/LE1401-1500.html: TD 08:22:29, DeltaT=255s,
Moon umbral (U1-U4) duration 211.3min, totality 80.5min.
1458 朝鲜《交食推步法假令下》日周10000分，复圆6982.08、日入7431.06.
This is a modern model of geometric *visibility*, NOT evidence that someone
actually watched the eclipse in 1447. Manuscript image/textual clock remains open.
"""
try:
    import swisseph as swe
except ImportError as exc:
    raise SystemExit("Requires pip install pyswisseph; no ephemeris download needed for MOSEPH") from exc

LONGITUDE=126.98
LATITUDE=37.57
ELEVATION_M=70
PRESSURE_MBAR=1013.25
TEMPERATURE_C=10
LOCATION=(LONGITUDE,LATITUDE,ELEVATION_M)
DELTA_T_NASA_SECONDS=255.0
ANCIENT_END=6982.08 / 10000.0 * 24.0
ANCIENT_SUNSET=7431.06 / 10000.0 * 24.0

def lmt_hours(julian_ut, lon=LONGITUDE):
    y,m,d,utc_hour=swe.revjul(julian_ut,swe.JUL_CAL)
    assert (y,m,d)==(1447,9,24),(y,m,d)
    return utc_hour + lon/15.0

def hours_as_clock(decimal_hours):
    h=int(decimal_hours)
    minutes=int((decimal_hours-h)*60)
    seconds=((decimal_hours-h)*60-minutes)*60
    return f"{h:02d}:{minutes:02d}:{seconds:05.2f}"

def scenario(delta_seconds,geo=LOCATION):
    swe.set_delta_t_userdef(delta_seconds / 86400.0)
    t0=swe.julday(1447,9,1,0,swe.JUL_CAL)
    eclipse_flag, times = swe.lun_eclipse_when(
        t0, swe.FLG_MOSEPH, swe.ECL_TOTAL)
    assert eclipse_flag & swe.ECL_TOTAL, eclipse_flag
    year,month,day,_=swe.revjul(times[0],swe.JUL_CAL)
    assert (year,month,day)==(1447,9,24)
    day_start=swe.julday(1447,9,24,0,swe.JUL_CAL)
    rise_status,rise_times=swe.rise_trans(
        day_start,swe.MOON,swe.CALC_RISE,geo,
        atpress=PRESSURE_MBAR,attemp=TEMPERATURE_C,flags=swe.FLG_MOSEPH)
    set_status,set_times=swe.rise_trans(
        day_start,swe.SUN,swe.CALC_SET,geo,
        atpress=PRESSURE_MBAR,attemp=TEMPERATURE_C,flags=swe.FLG_MOSEPH)
    assert rise_status==set_status==0
    swe.set_topo(*geo)
    moon_position,_=swe.calc_ut(
        times[3],swe.MOON,
        swe.FLG_MOSEPH|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR)
    azimuth,true_alt,apparent_alt=swe.azalt(
        times[3],swe.EQU2HOR,geo,PRESSURE_MBAR,TEMPERATURE_C,moon_position[:3])
    return {
        "maximum_ut":times[0],
        "U1_ut":times[2],
        "U2_ut":times[4],
        "U3_ut":times[5],
        "U4_ut":times[3],
        "moonrise_ut":rise_times[0],
        "sunset_ut":set_times[0],
        "apparent_altitude_at_U4_deg":apparent_alt,
        "true_altitude_at_U4_deg":true_alt,
    }

def main():
    try:
        for delta in (0,255,394,600):
            d=scenario(delta)
            lon=LOCATION[0]
            moonrise=lmt_hours(d["moonrise_ut"],lon)
            sunset=lmt_hours(d["sunset_ut"],lon)
            maximum=lmt_hours(d["maximum_ut"],lon)
            u4=lmt_hours(d["U4_ut"],lon)
            gap_min=(d["U4_ut"]-d["moonrise_ut"])*1440
            assert gap_min>45,(delta,gap_min)
            assert d["apparent_altitude_at_U4_deg"]>8,(delta,d)
            assert d["U4_ut"]>d["sunset_ut"],(delta,d)
            print("DeltaT",delta,"moonrise",hours_as_clock(moonrise),
                  "sunset",hours_as_clock(sunset),
                  "maximum",hours_as_clock(maximum),
                  "U4",hours_as_clock(u4),
                  "U4-minus-moonrise_min",round(gap_min,2),
                  "U4_moon_apparent_alt_deg",
                  round(d["apparent_altitude_at_U4_deg"],2))
            if delta==255:
                # Different ephemerides, same NASA DeltaT: modern max should
                # agree closely without fitting to ancient predictions.
                nasa_ut=8+18/60+14/3600
                assert abs((swe.revjul(d["maximum_ut"],swe.JUL_CAL)[3]-nasa_ut)*3600)<20
                assert 17.55<moonrise<17.75
                assert 18.4<u4<18.65
                assert ANCIENT_END<moonrise
                print("ANCIENT predicted U4",hours_as_clock(ANCIENT_END),
                      "ancient sunset",hours_as_clock(ANCIENT_SUNSET))
                assert ANCIENT_END<ANCIENT_SUNSET
        # Vary candidate Hanyang reference latitude and longitude modestly.
        for loc in ((126.7,37.45,70),(126.98,37.57,70),(127.1,37.7,70)):
            d=scenario(255,loc)
            gap=(d["U4_ut"]-d["moonrise_ut"])*1440
            assert gap>45 and d["apparent_altitude_at_U4_deg"]>8,(loc,gap,d)
            print("Location control",loc[:2],"U4-rise_minutes",round(gap,2),
                  "alt_deg",round(d["apparent_altitude_at_U4_deg"],2))
        print("PASS: modern Moshier model permits part of lunar umbra event after moonrise;")
        print("HOLD: historical first-hand observation, original Hanyang topography and clocks")
    finally:
        swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)

if __name__=="__main__":
    main()
