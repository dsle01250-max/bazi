#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P262: strict E1 identifiability audit of 1925 lunar day in Wang's E2 text.
Event timestamps are fixed from P260/P261 Swiss Ephemeris Moshier; no refit.
Names are hypotheses, not claims about Wang's historical method.
"""
from datetime import datetime, timezone, timedelta

UTC = timezone.utc
TERMS = [
    datetime(1925, 5, 6, 1, 17, 50, tzinfo=UTC),  # Lixia: Sun 45deg
    datetime(1925, 6, 6, 5, 56, 22, tzinfo=UTC),  # Mangzhong 75deg
    datetime(1925, 7, 7, 16, 24, 54, tzinfo=UTC), # Xiaoshu 105deg
]
MOONS = [
    datetime(1925, 4, 23, 2, 27, 49, tzinfo=UTC),
    datetime(1925, 5, 22, 15, 48, 2, tzinfo=UTC),
    datetime(1925, 6, 21, 6, 16, 44, tzinfo=UTC),
]
WANG_E2 = (13, 15, 17)

def dates_at_offset(offset_hours):
    tz = timezone(timedelta(hours=offset_hours))
    terms = [t.astimezone(tz).date() for t in TERMS]
    starts = [t.astimezone(tz).date() for t in MOONS]
    return terms, starts

def days_for(terms, starts):
    return tuple((d - start).days + 1 for d, start in zip(terms, starts))

def score(values):
    return sum(a == b for a, b in zip(values, WANG_E2))

def main():
    print('Wang E2 transcription day numbers:', WANG_E2)
    results = []
    for half_hours in range(12, 21):  # UTC+6 through UTC+10 in half hours
        offset = half_hours / 2
        terms, starts = dates_at_offset(offset)
        values = days_for(terms, starts)
        print('UTC%+04.1f' % offset, 'solar_dates', terms,
              'moon_starts', starts, 'lunar_days', values, 'matches', score(values))
        results.append((offset, score(values)))
    assert max(s for _, s in results) == 1, results
    assert days_for(*dates_at_offset(8)) == (14,16,18)
    assert days_for(*dates_at_offset(7)) == (14,16,17)
    assert days_for(*dates_at_offset(9)) == (14,15,18)
    solar, moon = dates_at_offset(8)
    hypothesis_shift_solar = days_for([x - timedelta(days=1) for x in solar], moon)
    hypothesis_shift_moon = days_for(solar, [x + timedelta(days=1) for x in moon])
    assert hypothesis_shift_solar == hypothesis_shift_moon == WANG_E2
    print('HYPOTHESIS_SHIFT_SOLAR_MINUS_1', hypothesis_shift_solar,
          'HYPOTHESIS_SHIFT_ALL_MOON_STARTS_PLUS_1', hypothesis_shift_moon)
    print('E1_PASS time-zone-only maximum 1/3; two date-shift explanations E1-equivalent 3/3.')
    print('HISTORY_BLOCKED both shift hypotheses lack independent 1928/1935 original and historical almanac support.')

if __name__ == '__main__':
    main()
