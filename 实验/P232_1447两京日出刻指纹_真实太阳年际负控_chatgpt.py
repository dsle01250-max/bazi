#!/usr/bin/env python3
"""P232 reproducible conditional historical sunrise audit. NOT source-provenance proof.
Requires pyswisseph 2.10.03 with MOSEPH (no external ephemeris files).
Times are LOCAL APPARENT SOLAR time, NOT civil clocks; historical year choice is sensitivity only.
"""
import math
import swisseph as swe

BINS = {
    '辰初初': (7.00, 7.24),
    '辰初一': (7.24, 7.48),
    '寅正二': (4.48, 4.72),
    '寅正四': (4.96, 5.00),
}

def solar_state(jd):
    lon = swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH)[0][0]
    dec = swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0][1]
    return lon, dec

def solstice_jd(year, summer):
    mon, target = (6, 90) if summer else (12, 270)
    lo = swe.julday(year, mon, 15, 0, swe.GREG_CAL)
    hi = lo + 14
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if solar_state(mid)[0] < target else (lo, mid)
    return (lo + hi) / 2

def rise(phi, dec, center_alt=0):
    lat, decl, alt = (math.radians(v) for v in (phi, dec, center_alt))
    co = (math.sin(alt) - math.sin(lat)*math.sin(decl))/(math.cos(lat)*math.cos(decl))
    return 12 - math.degrees(math.acos(co)) / 15

def daytime_ke(rise_hour):
    return (24 - 2 * rise_hour) / 0.24

def clock(t):
    return f'{int(t):02d}:{int((t%1)*60):02d}:{int((t*3600)%60):02d}'

def in_bin(x, label):
    lo, hi = BINS[label]
    return lo <= x < hi

def main():
    print('P232 HISTORICAL SUNRISE SOURCE-FINGERPRINT / CONDITIONAL E1')
    print('Swiss Ephemeris', swe.version, '| MOSEPH | true solar time | h=0 or -0.833')
    print('BINS (hours):', BINS)
    for year in (1447, 1563, 1599):
        data = {}
        for season, flag, offsets in [('WINTER', False, (0,19)), ('SUMMER', True, (0,8,15))]:
            jd = solstice_jd(year, flag)
            for off in offsets:
                _, dec = solar_state(jd+off)
                data[(season,off)] = dec
        print('\nYEAR', year)
        for phi in (32.5, 35, 36*360/365.25, 36, 40):
            for alt in (0, -0.833):
                a = {k: rise(phi,d,alt) for k,d in data.items()}
                win0,win19,sum0,sum15 = (a[x] for x in [('WINTER',0),('WINTER',19),('SUMMER',0),('SUMMER',15)])
                print(f'lat={phi:.6f} h={alt:+.3f} W0={clock(win0)} W19={clock(win19)} S0={clock(sum0)} S15={clock(sum15)} '
                      f'S0_day_ke={daytime_ke(sum0):.4f} '
                      f'NANJING_W0={int(in_bin(win0,"辰初初"))} S0={int(in_bin(sum0,"寅正四"))} KE59={int(round(daytime_ke(sum0))==59)} '
                      f'BEIJING_W0={int(in_bin(win0,"辰初一"))} S0={int(in_bin(sum0,"寅正二"))} KE62={int(round(daytime_ke(sum0))==62)} '
                      f'XING_W19={int(in_bin(win19,"辰初初"))} S15={int(in_bin(sum15,"寅正四"))}')
        # Sanming text at winter solstice matches Beijing clock BIN, summer solstice matches Nanjing clock BIN, independent source name unresolved.
    # Frozen 1447 positive and negative controls at geometrical horizon.
    w0 = solar_state(solstice_jd(1447, False))[1]
    s0 = solar_state(solstice_jd(1447, True))[1]
    assert in_bin(rise(40,w0),'辰初一') and in_bin(rise(40,s0),'寅正二')
    assert round(daytime_ke(rise(40,s0))) == 62
    assert in_bin(rise(36,w0),'辰初初') and not in_bin(rise(36,s0),'寅正四')
    assert round(daytime_ke(rise(36,s0))) != 59
    assert in_bin(rise(32.5,w0),'辰初初') and not in_bin(rise(32.5,s0),'寅正四')
    assert round(daytime_ke(rise(32.5,s0))) == 59
    print('\nASSERTIONS_PASS | historical source values E2, source scan S1=NOT_ATTAINED')

if __name__ == '__main__':
    main()

