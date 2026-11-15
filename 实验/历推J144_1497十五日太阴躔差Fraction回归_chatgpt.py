#!/usr/bin/env python3
"""J144: exact-Fraction regression on Takesako 2020 table 1, not an E3 blind test.
Source https://www.wagoyomi.info/futenreki/futenreki_moon.html
Requires Python standard library only.
"""
from fractions import Fraction as Q
from math import sqrt

A = tuple(map(Q, """332.0368 345.5629 358.8943 6.7443 19.6129 32.2500
44.6557 56.8300 68.7729 80.6243 92.6957 104.9985 117.5327
130.2981 143.2957""".split()))
D_PRINTED = tuple(map(Q, """5.2857 5.4786 5.4400 5.1700 4.6686
3.9357 2.9714 1.7757 0.3486 -1.1700 -2.4686 -3.5357
-4.3714 -4.9757 -5.3486""".split()))
E_PRINTED = tuple(map(Q, """326.7511 340.0843 353.4543 1.5743
14.9443 28.3143 41.6843 55.0543 68.4243 81.7943
95.1643 108.5342 121.9041 135.2738 148.6443""".split()))
assert len(A) == len(D_PRINTED) == len(E_PRINTED) == 15
Z, V, E2 = Q('365.25'), Q('13.37'), Q('340.0843')

def correction(q):
    q %= 248
    if q <= 62:
        m, sign = q, 1
    elif q <= 124:
        m, sign = 124 - q, 1
    elif q <= 186:
        m, sign = q - 124, -1
    else:
        m, sign = 248 - q, -1
    return sign * Q(m * (124 - m), 700)

def main():
    rows = []
    for day in range(1, 16):
        i = day - 1
        phase = (59 + 9*(day-2)) % 248
        d = correction(phase)
        mean = E2 + (day-2)*V
        model = mean + d
        observed_reconstructed = A[i] + (Z if day >= 4 else 0)
        e_reported = E_PRINTED[i] + (Z if day >= 4 else 0)
        assert abs(D_PRINTED[i] - d) <= Q(1, 20000)
        # E reported equals A - D printed after 4-decimal table rounding.
        assert abs(e_reported - (observed_reconstructed - D_PRINTED[i])) <= Q(1, 10000)
        residual = observed_reconstructed - model
        rows.append((day, phase, d, residual, e_reported - mean))
        print(day, phase, float(d), float(residual), float(e_reported-mean))
    def rmse(seq):
        return sqrt(sum(float(r[3]**2) for r in seq)/len(seq))
    print("RMSE all", rmse(rows))
    print("RMSE days 2–15", rmse(rows[1:]))
    print("RMSE days 2–11", rmse(rows[1:11]))
    print("max abs days 2–15", max(abs(float(r[3])) for r in rows[1:]))
    assert rows[0][3] == Q('0.0368') - Q(1, 70000)
    assert rows[13][3] == -Q('0.0005') + Q(1, 70000)
    assert abs(rmse(rows[1:]) - 0.0001409050297372234) < 1e-12
    assert Q(2*9*9,700) == Q(81,350)
if __name__ == "__main__":
    main()
