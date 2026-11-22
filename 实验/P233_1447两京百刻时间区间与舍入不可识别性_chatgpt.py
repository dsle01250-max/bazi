#!/usr/bin/env python3
"""P233: 1447 two-capitals time-bin consistency, with exact vs rounded ke.

Conditional on the 'eight large + two small ke, small at each half's end'
interpretation given in Sanming Tonghui. This does NOT establish that the 1447
water-clock used this exact sub-hour implementation. stdlib only.
"""
from fractions import Fraction

DAY = Fraction(86400)
KE = DAY / 100               # 14m24s
SMALL = KE / 6               # 2m24s
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
PART = {'初': 0, '一': 1, '二': 2, '三': 3, '四': 4}

def bucket(branch, half, part):
    branch_start = Fraction(((23 + 2 * BRANCHES.index(branch)) % 24) * 3600)
    half_start = branch_start + (3600 if half == '正' else 0)
    left = half_start + PART[part] * KE
    width = SMALL if part == '四' else KE
    return left, left + width

def clock(secs):
    seconds = Fraction(secs)
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f'{int(h):02}:{int(m):02}:{int(s):02}' + (f'+{s-int(s)}s' if s.denominator != 1 else '')

def lohi(a, b):
    return f'[{clock(a)}, {clock(b)})' if a < b else 'EMPTY'

ROWS = (
    ('南京冬至', ('辰','初','初'), ('申','正','四'), 41), # 59 ke NIGHT
    ('南京夏至', ('寅','正','四'), ('戌','初','初'), 59),
    ('北京冬至', ('辰','初','一'), ('申','正','二'), 38), # 62 ke NIGHT
    ('北京夏至', ('寅','正','二'), ('戌','初','一'), 62),
)

def exact_result(r, s, k):
    r0, r1 = r; s0, s1 = s
    d = k * KE
    low = max(r0, s0 - d)
    high = min(r1, s1 - d)
    assert low < high
    return (low, high), (low + d/2, high + d/2)

def mean_noon_witness(r, s, k):
    # New condition: whole-day ke count only rounded to nearest integer.
    # With midpoint = 12:00, sunset = 24:00 - sunrise.
    r0, r1 = r; s0, s1 = s
    low = max(r0, DAY - s1, (DAY - (k + Fraction(1,2)) * KE) / 2)
    high = min(r1, DAY - s0, (DAY - (k - Fraction(1,2)) * KE) / 2)
    if low >= high:
        return None
    point = (low + high)/2
    return point, DAY-point, (DAY - 2*point)/KE

def main():
    print('P233 exact-interval arithmetic; no ephemerides, no fitted parameters')
    print(f'KE={clock(KE)} SMALL={clock(SMALL)}')
    noon_ranges = {}
    for cityseason, sunrise, sunset, day_ke in ROWS:
        r = bucket(*sunrise); s = bucket(*sunset)
        feasible, noon = exact_result(r, s, day_ke)
        noon_ranges[cityseason] = noon
        witness = mean_noon_witness(r, s, day_ke)
        print(f'[{cityseason}] rise={lohi(*r)} sunset={lohi(*s)} day_ke={day_ke}')
        print(f'  EXACT day_ke: feasible rise={lohi(*feasible)} noon={lohi(*noon)}')
        if witness is None:
            print('  ROUNDED-to-integer day_ke: noon=12:00 WITNESS_NONE')
        else:
            r0, s0, dk = witness
            print(f'  ROUNDED-to-integer day_ke: noon=12:00 witness rise={clock(r0)} sunset={clock(s0)} actual_ke={float(dk):.6f}')
            assert abs(float(dk) - day_ke) < 0.5
    assert noon_ranges['南京冬至'] == noon_ranges['南京夏至'] == (Fraction(12*3600+144),Fraction(12*3600+288))
    assert noon_ranges['北京冬至'] == noon_ranges['北京夏至'] == (Fraction(12*3600-288),Fraction(12*3600+144))
    assert all(mean_noon_witness(bucket(*r),bucket(*s),k) is not None for _,r,s,k in ROWS)
    print('E1 PASS: identical seasonal noon intervals per city under exact-ke model; under nearest-integer-ke all four admit noon 12:00')
    print('HISTORICAL attribution unresolved: clock subhour scheme & original manuscript S1 not verified')

if __name__ == '__main__':
    main()
