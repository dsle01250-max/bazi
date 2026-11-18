#!/usr/bin/env python3
"""P62: Qiyao Rangzaijue 724 solar-table precession vs 1113 holdout.
This is a multi-semantics audit. It intentionally does NOT choose the best residual.
Stdlib only.
"""
from decimal import Decimal as D, getcontext
from math import sin, radians, floor

getcontext().prec=30
BASE_YEAR=D(724)
TARGET_CIVIL=D(1113)
TARGET_TRAD=D(1112)
PRECESSION_YEARS=D(83)
HOLDOUT=D("5.19")
DAY2=D(9)
DAY3=D(10)

def predictions(year, base):
    dt=year-BASE_YEAR
    cont=dt/PRECESSION_YEARS
    step=D(int(dt//PRECESSION_YEARS))
    near=D(int(cont+D("0.5")))
    return {
      "continuous":(base-cont, cont),
      "completed_83y":(base-step, step),
      "nearest_integer_sensitivity":(base-near, near),
    }

# Julian-calendar JD, sufficient for independent date indexing.
def jd_julian(y,m,d,h=0.0):
    if m<=2:
        y-=1; m+=12
    return floor(365.25*(y+4716))+floor(30.6001*(m+1))+d-1524.5+h/24.0

def sun_true_lon_low(jd):
    # Low-order Meeus solar true longitude. Used only to identify the civil date
    # containing the 300-degree solar-term crossing; not used to fit lodge degrees.
    T=(jd-2451545.0)/36525.0
    L0=(280.46646+36000.76983*T+0.0003032*T*T)%360.0
    M=radians((357.52911+35999.05029*T-0.0001537*T*T+T*T*T/24490000.0)%360.0)
    C=(1.914602-0.004817*T-0.000014*T*T)*sin(M)+(0.019993-0.000101*T)*sin(2*M)+0.000289*sin(3*M)
    return (L0+C)%360.0

def great_cold_crossing():
    lo=jd_julian(1113,1,13,0.0); hi=jd_julian(1113,1,14,0.0)
    assert sun_true_lon_low(lo)<300<sun_true_lon_low(hi)
    for _ in range(70):
        mid=(lo+hi)/2
        if sun_true_lon_low(mid)<300: lo=mid
        else: hi=mid
    jd=(lo+hi)/2
    ut_hours=(jd-jd_julian(1113,1,13,0.0))*24
    return jd,ut_hours

def audit():
    rows=[]
    for y_label,y in (("1113_civil",TARGET_CIVIL),("1112_era_label",TARGET_TRAD)):
        for day_label,base in (("great_cold_day2",DAY2),("great_cold_day3",DAY3)):
            for method,(pred,corr) in predictions(y,base).items():
                rows.append((y_label,day_label,method,corr,pred,pred-HOLDOUT,abs(pred-HOLDOUT)))
    # frozen headline branches
    d={ (a,b,c):(p,r) for a,b,c,_,p,r,_ in rows }
    assert d[("1113_civil","great_cold_day3","continuous")][0] == D(10)-D(389)/D(83)
    assert d[("1113_civil","great_cold_day3","continuous")][1].quantize(D("0.000001")) == D("0.123253")
    assert d[("1113_civil","great_cold_day2","continuous")][1].quantize(D("0.000001")) == D("-0.876747")
    assert d[("1113_civil","great_cold_day3","completed_83y")][1] == D("0.81")
    assert d[("1113_civil","great_cold_day2","completed_83y")][1] == D("-0.19")
    jd,h=great_cold_crossing()
    assert 9.5<h<10.8
    return rows,jd,h

if __name__=="__main__":
    rows,jd,h=audit()
    print("ALL_ASSERTIONS_PASS")
    print("HOLDOUT: Sun = 女5.19 (historic horoscope)")
    for row in rows:
        print(*row)
    print("modern-index-only Great Cold 300deg crossing, Julian 1113-01-13 UT hour =",h)
    print("NO_MODEL_SELECTED_BY_MINIMUM_RESIDUAL")
    print("NO_CLAIM_THAT_QR_360-DAY_TABLE_AND_FUTIAN_DEGREE_SCALE_ARE_IDENTICAL")
