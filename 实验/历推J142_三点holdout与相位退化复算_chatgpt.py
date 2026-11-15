#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J142: corrected Japanese lunisolar dates + three-point holdout identifiability test.

All 1494/1500 values printed are MODEL PREDICTIONS or SYNTHETIC residuals,
never manuscript observations. Uses stdlib Fraction only.
"""
from fractions import Fraction as Q

CIRCLE=Q(1461,4)             # 365.25 old-calendar coordinate degrees
# IMPORTANT: this is Takesako 2020 p19's reconstructed mansion coordinate,
# not yet proven identical to modern true ecliptic longitude.
BASE_MEAN=Q(3400843,10000)   # Takesako 2020 p9, 1497 lunar day 2 in that model
MEAN_SPEED=Q(1337,100)
BASE_PHASE=Q(59)
PERIODS={
    "248/9":Q(248,9),
    "27.5546":Q(137773,5000),
    "27.5544":Q(172215,6250),
}

def jdn(y,m,d):
    """Julian-calendar date -> integer JDN."""
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

BASE_JDN=jdn(1497,2,4)       # 明応6年旧正月初二

# Japanese lunisolar month starts mapped to Julian calendar.
MONTH_START={
    (1494,1):(1494,2,6),
    (1494,3):(1494,4,6),
    (1494,5):(1494,6,4),
    (1497,1):(1497,2,3),
    (1497,2):(1497,3,4),
    (1500,1):(1500,1,31),
    (1500,4):(1500,4,29),
    (1500,7):(1500,7,26),
}
def old_jdn(y,month,day):
    sy,sm,sd=MONTH_START[(y,month)]
    return jdn(sy,sm,sd)+day-1

def correction(phase):
    x=phase%248
    q=x if x<124 else x-124
    m=min(q,124-q)
    return (1 if x<124 else -1)*m*(124-m)/700

def phase(day_offset,period):
    return (BASE_PHASE+Q(248*day_offset)/period)%248

def predict(day_offset,period):
    mean=(BASE_MEAN+MEAN_SPEED*day_offset)%CIRCLE
    return (mean+correction(phase(day_offset,period)))%CIRCLE

def correction_float(x):
    p=x%248.0
    q=p if p<124.0 else p-124.0
    m=min(q,124.0-q)
    return (1.0 if p<124.0 else -1.0)*m*(124.0-m)/700.0

def all_phase_fits(true_period,alt_period,d1,d2,step=0.005):
    """Find alternative phases fitting two synthetic true-period observations.
    The free mean-longitude intercept alpha then makes the first point exact.
    """
    p_true=float(phase(d1,true_period))
    dt=d2-d1
    true_rate=float(Q(248)/true_period)
    alt_rate=float(Q(248)/alt_period)
    target=correction_float(p_true+true_rate*dt)-correction_float(p_true)
    def f(phi):
        return correction_float(phi+alt_rate*dt)-correction_float(phi)-target
    roots=[]
    x0=0.0;v0=f(x0)
    for i in range(1,int(248/step)+1):
        x1=min(248.0,i*step);v1=f(x1)
        if v0*v1<0.0:
            lo,hi,flo=x0,x1,v0
            for _ in range(55):
                mid=(lo+hi)/2.0;fm=f(mid)
                if flo*fm<=0.0:
                    hi=mid
                else:
                    lo=mid;flo=fm
            roots.append((lo+hi)/2.0)
        x0,v0=x1,v1
    return [(phi,correction_float(p_true)-correction_float(phi)) for phi in roots]

def holdout_residual(true_period,alt_period,d1,d2,d3):
    """Best-fitting alternative root residual at third date; lower is conservative."""
    fits=all_phase_fits(true_period,alt_period,d1,d2)
    p0=float(phase(d1,true_period))
    dt3=d3-d1
    tr=float(Q(248)/true_period)
    ar=float(Q(248)/alt_period)
    residuals=[]
    for phi,alpha in fits:
        residual=alpha+correction_float(phi+ar*dt3)-correction_float(p0+tr*dt3)
        residuals.append(residual)
    if not residuals:
        raise AssertionError("No two-point phase solution found")
    return min(residuals,key=abs),len(fits)

def main():
    # Corrected old-calendar -> Julian date assertions.
    assert jdn(1494,2,6)==old_jdn(1494,1,1)
    assert jdn(1494,4,10)==old_jdn(1494,3,5)
    assert jdn(1494,6,13)==old_jdn(1494,5,10)
    assert jdn(1494,6,14)==old_jdn(1494,5,11)
    assert jdn(1500,1,31)==old_jdn(1500,1,1)
    assert jdn(1500,5,5)==old_jdn(1500,4,7)
    assert jdn(1500,8,9)==old_jdn(1500,7,15)

    # Table 2 mean-longitude boundary negative control (Takesako 2020 p9).
    e_day1=Q(3267511,10000)
    e_day2=Q(3400843,10000)
    e_day15=Q(1486443,10000)
    first_step=e_day2-e_day1
    day2_to_day15=(e_day15-e_day2+CIRCLE)/13
    assert first_step==Q(133332,10000)  # 13.3332, not 13.37
    assert day2_to_day15==Q(1337,100)   # exactly 13.3700 over 13 days
    boundary_residual=Q(1337,100)-first_step
    equivalent_seconds=float(boundary_residual/Q(1337,100)*86400)
    print("Takesako 2020 table2 E: day1->2 =",float(first_step),
          "; day2->15 mean/day =",float(day2_to_day15),
          "; boundary residual =",float(boundary_residual),
          "; equivalent time =",round(equivalent_seconds,2),"seconds (diagnostic only).")
    print("Coordinate hypothesis only: a +0.0368 Chinese-degree cumulative origin shift")
    print("from 危 to 室 and following mansions reconciles the first interval; NOT applied.")
    print("The p19 mansion starts are reconstructed from winter-solstice longitude 273.94")
    print("at 斗宿 1 degree; raw宿内度 and converted黄经 must remain separate.")

    # Regression against the frozen 1497 table.
    assert round(float(predict(0,PERIODS["248/9"])),4)==345.5629
    assert round(float(predict(1,PERIODS["248/9"])),4)==358.8943
    assert round(float(predict(13,PERIODS["248/9"])),4)==143.2957

    cases={
        "1494":(
            old_jdn(1494,1,1)-BASE_JDN,  # train 1: lunar 1/1
            old_jdn(1494,5,10)-BASE_JDN,# train 2: lunar 5/10
            old_jdn(1494,3,5)-BASE_JDN, # holdout: lunar 3/5
            "Julian 1494-02-06 / 06-13 / 04-10"),
        "1500":(
            old_jdn(1500,1,1)-BASE_JDN, # train 1: lunar 1/1
            old_jdn(1500,7,15)-BASE_JDN,# train 2: lunar 7/15
            old_jdn(1500,4,7)-BASE_JDN, # holdout: lunar 4/7
            "Julian 1500-01-31 / 08-09 / 05-05"),
    }
    print("PREDICTIONS only; no archival 1494/1500 lunar values embedded.")
    for year,(d1,d2,d3,dates) in cases.items():
        print(f"\n{year}: {dates}; offsets d1,d2,d3={d1},{d2},{d3}")
        for name,T in PERIODS.items():
            print(f"  T={name}: holdout A={float(predict(d3,T))%365.25:.4f}")
        print("  Synthetic pairwise holdout residuals (Chinese degrees):")
        for true_name,trueT in PERIODS.items():
            for alt_name,altT in PERIODS.items():
                if trueT==altT:continue
                residual,nroots=holdout_residual(trueT,altT,d1,d2,d3)
                print(f"    true {true_name} -> fitted {alt_name}: "
                      f"residual={residual:+.9f}; phase_roots={nroots}")
    print("\nPASS: date bridge, J140 frozen-anchor regression, two-point-fit/third-point-holdout.")
    print("OPEN: Hi-CAT manifest/canvas and manuscript AM0 readings remain NULL.")
if __name__=="__main__":
    main()
