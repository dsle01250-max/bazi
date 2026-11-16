#!/usr/bin/env python3
# coding: utf-8
"""J174: exact rational conditional threshold test, NOT a full 53-method true-new-moon."""
from fractions import Fraction as F

U,A,M,R=8400,3068055,248057,91371
N=7070138  # 822 Xuanming heavenly-year index; winter solstice occurs late Julian 821
W=F(23145819,100)
leap=(N%M)*R%M
c=F(N*A,1)%W
phase=((c-leap)%W)/U
r=phase-3
assert leap==160264
assert c==F(18873801,100)
assert phase==F(2847401,840000)
assert 0<r<1

# "进四日" lunar accumulation 2162, "益471", next "进五日" 2633.
lunar=F(2162)+F(471)*r
mean=F(5726)
T=F(6300)
assert lunar==F(2162)*(1-r)+F(2633)*r
assert abs(float(lunar)-2345.5784178571428)<1e-9

# Conditional bound from solar accumulated values of printed table.
sun_bound=F(1526)
lower=mean+lunar-sun_bound
upper=mean+lunar+sun_bound
assert lower>T
assert upper<2*U
assert lower>0
# If upper>U, the arithmetic event has already moved into the next day;
# otherwise it crosses the 3/4进朔 boundary. Both paths select the next day
# (assuming no historical computed eclipse exception).
assert lower>F(3,4)*U and upper<U+F(3,4)*U
margin=lower-T
print("N",N,"leap",leap,"moon c",c,"phase",phase,float(phase))
print("lunar simple 8400-day units",float(lunar))
print("mean + lunar",float(mean+lunar),"fraction",float((mean+lunar)/U))
print("conditional solar envelope",float(lower/U),float(upper/U))
print("minimum threshold margin: units",float(margin),"minutes",float(margin/U*1440))
print("Long moon 53-method, exact solar second-order and eclipse exception: OPEN")
