#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J177: source-table daily solar recurrence, endpoint test, 821/1018 controls.
No parameter fitting. Original Tang integer algorithm and eclipse prediction
are NOT authenticated. Optional source J167 import verifies frozen 1018 branch.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util

U=8400
def segment(d,m,s):
    return F(d)+F(m,U)+F(s,8*U)

def discrete_correction(start,initial,daily_rate,t):
    n=t.numerator//t.denominator
    r=t-n
    return (F(start)+F(initial)*n+F(daily_rate)*n*(n-1)/2
            +r*(F(initial)+F(daily_rate)*n))

# Frozen J176 821 small-snow start and exact distance.
N=7070138
mean=F(5726)
winter=F(6390)
A=F(3068055,U)
w_to_xiaoxue=sum((segment(*x) for x in (
(14,4235,5),(14,5235,5),(14,6235,5),(14,7235,5),
(15,35,5),(15,1235,5),(15,2435,5),(15,3635,5),
(15,4835,5),(15,5835,5),(15,6835,5),(15,7835,5),
(15,7835,5),(15,6835,5),(15,5835,5),(15,4835,5),
(15,3635,5),(15,2435,5),(15,1235,5),(15,35,5),
(14,7235,5),(14,6235,5))),F(0))
elapsed=A-(F(19)+(winter-mean)/U)-w_to_xiaoxue
assert elapsed==F(562715,56000) # 10.048482142857...
solar821=discrete_correction(-823,F(230590,10000),F(3695,10000),elapsed)
l1=segment(14,5235,5);l2=segment(14,4235,5)
solar821_eq3=(F(-823)+elapsed*F(374)/l1+
              elapsed*(F(374)/l1-F(449)/l2)*(l1-elapsed)/(l1+l2))
assert solar821==F(-57448540875,100000000)
assert abs(float(solar821-solar821_eq3)-.010364701314359293)<1e-9

endcheck=discrete_correction(-823,F(230590,10000),F(3695,10000),l1)
assert abs(float(endcheck+449)-0.047186309523809526)<1e-10

moon_phase=((F(N*3068055)-(N%248057)*91371%248057)%
            F(23145819,100))/U
assert moon_phase==F(2847401,840000)
r=(moon_phase-3)*U
x=r/U
moon_simple=F(2162)+F(471)*x
through=F(404);diff=F(134)
first_rate=through+(diff*(U-r)/U+diff)/2
q=first_rate*x
r2=r+q/2
second_rate=through+diff*(U-r2)/U
moon_long=F(2162)+q+q*second_rate/U
f_simple=(mean+solar821+moon_simple)/U
f_long=(mean+solar821+moon_long)/U
assert F(3,4)<f_simple<f_long<1
assert abs(float(f_simple)-.892511072513)<1e-11
assert abs(float(f_long)-.895777252049)<1e-11

# 1018 independent repeat of solar table, with frozen J126 epoch year bridge.
def jdn(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083
JIAZI_MOD=(jdn(1287,1,15)-58)%60
def winter_jdn_fraction(y):
    q=(((N+y-822)%(60*U))*44055)%(60*U)
    sex,rem=divmod(q,U)
    mid=jdn(y-1,12,15)
    dates=[j for j in range(mid-15,mid+16) if (j-JIAZI_MOD)%60==sex]
    assert len(dates)==1
    return F(dates[0])+F(rem,U)
w1018=winter_jdn_fraction(1018)
n1018=N+1018-822
l1018=((n1018%248057)*91371)%248057
mean1018=w1018-F(l1018,U)+12*F(248057,U)
to_lidong=sum((segment(*row) for row in (
(14,4235,5),(14,5235,5),(14,6235,5),(14,7235,5),
(15,35,5),(15,1235,5),(15,2435,5),(15,3635,5),
(15,4835,5),(15,5835,5),(15,6835,5),(15,7835,5),
(15,7835,5),(15,6835,5),(15,5835,5),(15,4835,5),
(15,3635,5),(15,2435,5),(15,1235,5),(15,35,5),
(14,7235,5))),F(0))
t1018=mean1018-w1018-to_lidong
assert t1018==F(546079,67200) # 8.126175595...
solar1018=discrete_correction(-1122,F(178043,10000),F(3606,10000),t1018)
lidong_to_xiaoxue=segment(14,6235,5)
xiaoxue_to_daxue=segment(14,5235,5)
solar1018_eq3=(F(-1122)+t1018*F(299)/lidong_to_xiaoxue+
    t1018*(F(299)/lidong_to_xiaoxue-F(374)/xiaoxue_to_daxue)*
    (lidong_to_xiaoxue-t1018)/(lidong_to_xiaoxue+xiaoxue_to_daxue))
assert abs(float(solar1018-solar1018_eq3)-.021181789245849)<1e-10

# Cross-calendar constants: same physical draconic month, NOT shared epoch.
xuan=F(27)+(F(1782)+F(6512,10000))/8400
shoushi=F(27212224,100)/10000
difference_sec=(shoushi-xuan)*86400
assert abs(float(difference_sec)-.3126857142857143)<1e-12

# Existing J167 1018 lunar branch output is only a regression reference;
# not automatically a new blind test.
j167_path=Path(__file__).resolve().parent/"历推J167_1018宣明太阳月离二次插值与残差复算_chatgpt.py"
if j167_path.is_file():
    spec=importlib.util.spec_from_file_location("j177_j167_readonly",j167_path)
    old=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    assert old.solar_quadratic==solar1018
    assert old.solar_eq3==solar1018_eq3
    assert old.fraction_after_solar_and_lunar<F(3,4)
    print("1018 frozen J167 fraction",float(old.fraction_after_solar_and_lunar),
          "minutes below 0.75",float((F(3,4)-old.fraction_after_solar_and_lunar)*1440))
else:
    print("NOTE: J167 dependency absent; 1018 frozen lunar check skipped.")

print("821 solar discrete",float(solar821),"Eq3",float(solar821_eq3),
      "difference sec",float((solar821-solar821_eq3)/U*86400))
print("821 end term check units",float(endcheck),
      "difference sec",float((endcheck+449)/U*86400))
print("821 simple fraction",float(f_simple),"long candidate",float(f_long))
print("1018 solar discrete",float(solar1018),"Eq3",float(solar1018_eq3),
      "difference sec",float((solar1018-solar1018_eq3)/U*86400))
print("Xuanming/Shoushi period gap seconds",float(difference_sec))
print("CAUTION: Goryeosa 51 is Shoushi, NOT the original Xuanming eclipse module.")
print("Ancient Tang solar discrete denominators and eclipse visibility still OPEN.")
