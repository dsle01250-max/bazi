#!/usr/bin/env python3
"""P65a: compare Japanese horoscope Jupiter positions in fixed Ch lodge coordinates.
Stdlib only. Explicitly avoids mixing tropical ecliptic longitude with sidereal rotation.
"""
from decimal import Decimal as D, getcontext
getcontext().prec = 40

CH = [17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10]
Y = D(83)
R = D(7)
YEAR = D("365.2450")
CIRCUMFERENCE = D("365.25")
DATE_DAYS = D(56817)
OBSERVED = D("42.70")

def main():
    assert sum(CH) == 365 and len(CH) == 28
    # Yano Table2: order starts Kui; Ching is index 7, Chang is index 11.
    ching_start = D(sum(CH[:7]))
    chang_start = D(sum(CH[:11]))
    jup_1113 = ching_start + D("21.30")
    jup_1268 = chang_start + D("10")
    observed_arc = jup_1268 - jup_1113
    assert ching_start == D(82)
    assert chang_start == D(136)
    assert jup_1113 == D("103.30")
    assert jup_1268 == D("146")
    assert observed_arc == OBSERVED

    rate = CIRCUMFERENCE * R / (Y * YEAR)
    predictions = {
        h: (DATE_DAYS + D(h)/D(24)) * rate % CIRCUMFERENCE
        for h in (18,20,22)
    }
    residuals = {h: p - observed_arc for h,p in predictions.items()}
    assert abs(predictions[20] - D("43.681059808509455692968591638522219860")) < D("1e-25")
    assert abs(residuals[20] - D("0.981059808509455692968591638522219860")) < D("1e-25")

    # Alternative one-day earlier 1113 calendar branch.
    alt_mid = (DATE_DAYS + D(1) + D(20)/D(24)) * rate % CIRCUMFERENCE
    alt_resid = alt_mid - observed_arc

    # Coordinate-scale sensitivity.
    scales = {}
    for circ in (D(365), D("365.25"), D("365.25625")):
        r = circ * R / (Y * YEAR)
        pred = (DATE_DAYS + D(20)/D(24)) * r % circ
        scales[str(circ)] = (pred, pred - observed_arc)

    print("ALL_ASSERTIONS_PASS")
    print("Ch width sum =", sum(CH))
    print("1113 Jupiter Ch =", jup_1113, "1268 Jupiter Ch =", jup_1268)
    print("Observed fixed-Ch arc =", observed_arc)
    print("Mean rate Ch/day =", rate)
    for h in (18,20,22):
        print(f"birth-time difference {h}h: predicted={predictions[h]}, residual={residuals[h]}")
    print("Jan14 alternative midpoint prediction/residual =", alt_mid, alt_resid)
    print("circumference sensitivity =", scales)
    print("No Tuckerman tropical longitude comparison is used.")
    print("No 794 QR absolute phase is transplanted to 660 Futian charts.")

if __name__ == "__main__":
    main()
