#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P261 E1: Same astronomical syzygies, two civil-day boundaries.
Source types: NASA UT phases (independent), HKO retrospective CN calendar,
Korean/Japanese-era historical table (E2 machine transcript, S1 not acquired).
This is NOT evidence Wang's 1935 text adopted the Korean calendar.
Requires pyswisseph 2.10.03 or compatible; MOSEPH backend is explicit.
"""
from datetime import datetime, date, timedelta, timezone
import swisseph as swe

UTC = timezone.utc
TARGETS = ((1925, 4, 23), (1925, 5, 22), (1925, 6, 21))
NASA_UT_MINUTES = ((2, 28), (15, 48), (6, 17))
# HKO 1925 official retrospective Gregorian dates for regular 4, leap 4, regular 5.
HKO_STARTS = (date(1925, 4, 23), date(1925, 5, 22), date(1925, 6, 21))
# 20th-century Korean/Japanese-calendar correspondence PDF p76; original ink not independently verified.
KOREAN_TABLE_STARTS = (date(1925, 4, 23), date(1925, 5, 23), date(1925, 6, 21))
WANG_WEB_DAYS = (13, 15, 17)  # E2 modern transcription, not confirmed 1935 ink.
TERM_GREG_DATES = (date(1925, 5, 6), date(1925, 6, 6), date(1925, 7, 8))


def julian_day(t):
    t = t.astimezone(UTC)
    hour = t.hour + t.minute / 60 + (t.second + t.microsecond / 1e6) / 3600
    return swe.julday(t.year, t.month, t.day, hour, swe.GREG_CAL)


def signed_phase(jd):
    moon = swe.calc_ut(jd, swe.MOON, swe.FLG_MOSEPH)[0][0]
    sun = swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH)[0][0]
    return (moon - sun + 180) % 360 - 180


def conjunction(y, m, d):
    center = julian_day(datetime(y, m, d, tzinfo=UTC))
    lo, hi = center - 2, center + 2
    assert signed_phase(lo) < 0 < signed_phase(hi)
    for _ in range(48):
        mid = (lo + hi) / 2
        if signed_phase(mid) < 0:
            lo = mid
        else:
            hi = mid
    yr, mo, day, hours = swe.revjul((lo + hi) / 2, swe.GREG_CAL)
    return datetime(yr, mo, day, tzinfo=UTC) + timedelta(hours=hours)


def lunar_day(greg_day, starts):
    index = (0 if greg_day < starts[1] else 1 if greg_day < starts[2] else 2)
    return index, (greg_day - starts[index]).days + 1


def main():
    print('Swiss Ephemeris version:', swe.version, '| mode: MOSEPH')
    result = [conjunction(*target) for target in TARGETS]
    for i, t in enumerate(result):
        nasa_hour, nasa_min = NASA_UT_MINUTES[i]
        nasa_rounded = t.replace(hour=nasa_hour, minute=nasa_min, second=0, microsecond=0)
        assert abs((t - nasa_rounded).total_seconds()) < 35, (t, nasa_rounded)
        local_eight = t.astimezone(timezone(timedelta(hours=8)))
        local_nine = t.astimezone(timezone(timedelta(hours=9)))
        print('conjunction', t.isoformat(timespec='seconds'),
              '| UTC+8', local_eight.isoformat(timespec='seconds'),
              '| UTC+9', local_nine.isoformat(timespec='seconds'))
        assert local_eight.date() == HKO_STARTS[i]
        assert local_nine.date() == KOREAN_TABLE_STARTS[i]
    sizes_hko = tuple((b - a).days for a,b in zip(HKO_STARTS,HKO_STARTS[1:]))
    sizes_k = tuple((b - a).days for a,b in zip(KOREAN_TABLE_STARTS,KOREAN_TABLE_STARTS[1:]))
    assert sizes_hko == (29,30) and sizes_k == (30,29)
    assert sum(sizes_hko) == sum(sizes_k) == 59
    print('month_sizes HKO', sizes_hko, 'Korean/Japan', sizes_k, 'sum', sum(sizes_hko))
    lunar_hko = tuple(lunar_day(day, HKO_STARTS) for day in TERM_GREG_DATES)
    lunar_k = tuple(lunar_day(day, KOREAN_TABLE_STARTS) for day in TERM_GREG_DATES)
    assert lunar_hko == ((0,14),(1,16),(2,18)), lunar_hko
    assert lunar_k == ((0,14),(1,15),(2,18)), lunar_k
    residual_hko = tuple(web - item[1] for web,item in zip(WANG_WEB_DAYS,lunar_hko))
    residual_k = tuple(web - item[1] for web,item in zip(WANG_WEB_DAYS,lunar_k))
    assert residual_hko == (-1,-1,-1) and residual_k == (-1,0,-1)
    print('term_lunar_days HKO', lunar_hko, 'Korean/Japan', lunar_k)
    print('Wang_transcription_minus_table residual HKO',residual_hko, 'Korean/Japan',residual_k)
    boundary_utc = result[1]
    eastern_threshold = timedelta(days=1) - (boundary_utc - boundary_utc.replace(hour=0,minute=0,second=0,microsecond=0))
    print('May22 conjunction crosses local midnight for offset >=',eastern_threshold)
    assert timedelta(hours=8) < eastern_threshold < timedelta(hours=9)
    print('P261_E1_PASS lunar_boundary_swap=2/2, phase_independent=3/3, residual_control=3/3')

if __name__ == '__main__':
    main()
