#!/usr/bin/env python3
"""P57 ZiQi Zonggui integer residues and competing long-period models.
The manuscript zero point, lodge boundaries and date-label convention
remain UNVERIFIED. Stdlib only; do not interpret as observed planet.
"""
from decimal import Decimal as D, getcontext
import csv,sys
getcontext().prec=40

def jdn(y,m,d,cal="julian"):
    assert cal in ("julian","gregorian")
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    if cal=="julian":
        return d+(153*mm+2)//5+365*yy+yy//4-32083
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045

def accumulated(y,m,d,cal="julian"):
    # Taking 1129-02-12 under the same calendar is only an explicit
    # counterfactual convention, not an identification of historical JD.
    return 171300+jdn(y,m,d,cal)-jdn(1129,2,12,cal)

def ziqi(N):
    r=(N-1288)%10228
    degree,rest=divmod(10*r,280)
    internal_digit,rest2=divmod(rest,28)
    return r,degree,internal_digit,rest2,D(r)/D(28)

def wrap(x):
    return x%D(360) if x>=0 else (x%D(360)+D(360))%D(360)

def audit():
    assert ziqi(171300)[:4]==(6364,227,2,24)
    assert accumulated(930,10,3)==98848
    assert accumulated(1531,2,4)==318122
    assert ziqi(98848)[:4]==(5508,196,7,4)
    assert ziqi(318122)[:4]==(9994,356,9,8)
    assert jdn(1531,2,4)-D(".5")==D("2280289.5")
    delta=jdn(1531,2,4)-jdn(930,10,3)
    assert delta==219274
    anchor=D("284.58")
    factor=D(360)/D("365.25")
    r930=ziqi(98848)[0];r1531=ziqi(318122)[0]
    historical=wrap(anchor+D(r930-r1531)/D(28)*factor)
    uniform=wrap(anchor-D(delta)*D(360)/D(10228))
    continuous=wrap(anchor-D(delta)/D(28)*factor)
    assert abs(historical-D("126.6685890290407744"))<D(".000000001")
    assert abs(uniform-D("126.6840281579976535"))<D(".000000001")
    assert abs(continuous-D("125.9293693165151071"))<D(".000000001")
    assert delta//10228==21 and delta%10228==4486
    assert abs(historical-continuous-D(21)/D(28)*factor)<D(".000000000001")
    assert ziqi(1288+10227)[4]==D("365.25")
    assert ziqi(1288+10228)[4]==D("0")
    assert D(28)*D("365.25")==D(10227)
    assert D(280)/D(28)==D(10)
    ng930=accumulated(930,10,3,"gregorian")
    ng1531=accumulated(1531,2,4,"gregorian")
    assert (ng930,ng1531)==(98850,318119)
    assert jdn(1531,2,4,"gregorian")-jdn(930,10,3,"gregorian")==219269
    greg=wrap(anchor+D(ziqi(ng930)[0]-ziqi(ng1531)[0])/D(28)*factor)
    assert abs(greg-D("126.8445937224992666"))<D(".000000001")
    return [("1129_formal",171300),
            ("930_Julian_label",98848),
            ("1531_Julian_label",318122),
            ("930_Gregorian_label",ng930),
            ("1531_Gregorian_label",ng1531)],[
        ("period_residue_then_28_days_per_old_degree",historical),
        ("P56_uniform_360_per_10228",uniform),
        ("continuous_28_days_per_old_degree_without_period_reset",continuous),
        ("proleptic_Gregorian_date_labels",greg)]

if __name__=="__main__":
    cases,models=audit()
    if "--csv" in sys.argv:
        w=csv.writer(sys.stdout)
        w.writerow(["label","N","R","integer_degree","internal_28unit_digit",
                    "internal_remainder","relative_old_degree"])
        for label,N in cases:w.writerow([label,N,*ziqi(N)])
    else:
        print("ALL_ASSERTIONS_PASS")
        for label,N in cases:print(label,"N",N,"ziqi",ziqi(N))
        for label,value in models:print(label,str(value))
        print("NO original 930 lodge boundaries independently recovered.")
