#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P260: 1925 leap-four-month boundaries and typed birth/transit/sun-term rules.
Dependencies: pyswisseph 2.10.03; computations use explicit MOSEPH.
HKO lunar-month starts from modern official chart; NOT 1925 historical almanac.
"""
import datetime as dt
import swisseph as swe

UTC = dt.timezone.utc
CST = dt.timezone(dt.timedelta(hours=8))
MOON_START = {
    "regular4": dt.date(1925, 4, 23),
    "leap4": dt.date(1925, 5, 22),
    "regular5": dt.date(1925, 6, 21),
}
TERMS = (("立夏", 45., dt.datetime(1925,5,6, tzinfo=UTC), "regular4", 13),
         ("芒种", 75., dt.datetime(1925,6,6, tzinfo=UTC), "leap4", 15),
         ("小暑",105., dt.datetime(1925,7,8, tzinfo=UTC), "regular5", 17))

def jd_utc(t):
    t = t.astimezone(UTC)
    return swe.julday(t.year,t.month,t.day,
                      t.hour + t.minute / 60 + (t.second + t.microsecond / 1e6) / 3600,
                      swe.GREG_CAL)

def sun_longitude(jd):
    return swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH)[0][0]

def angular_residual(jd, degree):
    return (sun_longitude(jd) - degree + 180) % 360 - 180

def solve_term(degree, near_date):
    lo=jd_utc(near_date-dt.timedelta(days=4))
    hi=jd_utc(near_date+dt.timedelta(days=4))
    assert angular_residual(lo,degree)<0<angular_residual(hi,degree)
    for _ in range(52):
        mid=(lo+hi)/2
        if angular_residual(mid,degree)<0:
            lo=mid
        else:
            hi=mid
    y,m,d,h=swe.revjul((lo+hi)/2,swe.GREG_CAL)
    return (dt.datetime(y,m,d,tzinfo=UTC) + dt.timedelta(hours=h)).astimezone(CST)

def month_day(calendar_key, t):
    return (t.date()-MOON_START[calendar_key]).days + 1

def typed_month(role, local_time, solar_crossing):
    assert local_time.tzinfo is not None
    if role == "natal_whole_next":
        return 5
    if role == "flow_month_split":
        # Later operational convention, NOT automatically Ming natal rule.
        return 4 if month_day("leap4",local_time)<=15 else 5
    if role == "solar_term":
        return 4 if local_time < solar_crossing else 5
    raise ValueError(role)

def main():
    crossings={}
    for name,degree,near,key,quoted_day in TERMS:
        local=solve_term(degree,near)
        crossings[name]=local
        actual_day=month_day(key,local)
        print(name, "CST",local.isoformat(timespec="seconds"),
              "lunar_day_modern",key,actual_day,
              "Wang_text_lunar_day",quoted_day,
              "difference", actual_day-quoted_day)
        assert actual_day==quoted_day+1
    assert crossings["立夏"].date()==dt.date(1925,5,6)
    assert crossings["芒种"].date()==dt.date(1925,6,6)
    assert crossings["小暑"].date()==dt.date(1925,7,8)
    before=dt.datetime(1925,6,6,0,1,tzinfo=CST)
    after=dt.datetime(1925,6,6,14,0,tzinfo=CST)
    assert month_day("leap4",before)==16
    assert month_day("leap4",after)==16
    for label,t in (("before",before),("after",after)):
        signature=(typed_month("natal_whole_next",t,crossings["芒种"]),
                   typed_month("flow_month_split",t,crossings["芒种"]),
                   typed_month("solar_term",t,crossings["芒种"]))
        print(label,t.isoformat(),signature)
    assert tuple(typed_month(role,before,crossings["芒种"])
                 for role in ("natal_whole_next","flow_month_split","solar_term"))==(5,5,4)
    assert tuple(typed_month(role,after,crossings["芒种"])
                 for role in ("natal_whole_next","flow_month_split","solar_term"))==(5,5,5)
    print("E1_PASS calendar/solar/typed-role tests. ORIGINAL_1935_INK=UNREAD")

if __name__ == "__main__":
    main()
