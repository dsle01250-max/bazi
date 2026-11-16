#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J186: actual stdlib Fraction type gates; conditional Xuanming 822 arithmetic.
Units here are historical algorithm registers, NOT reconstructed modern SI.
"""
from dataclasses import dataclass
from fractions import Fraction as F

@dataclass(frozen=True)
class Q:
    v: F
    u: str
    def __add__(self, other):
        if not isinstance(other, Q) or other.u != self.u:
            raise TypeError('incompatible add')
        return Q(self.v + other.v, self.u)
    def __sub__(self, other):
        if not isinstance(other, Q) or other.u != self.u:
            raise TypeError('incompatible subtract')
        return Q(self.v - other.v, self.u)
    def scale(self, x):
        return Q(self.v * F(x), self.u)

def to_ke(x):
    if x.u != 'tong': raise TypeError('requires tong')
    return Q(x.v / 84, 'ke')
def to_tong(x):
    if x.u != 'ke': raise TypeError('requires ke')
    return Q(x.v * 84, 'tong')
def node_rate_times_ke(rate, ke):
    if (rate.u, ke.u) != ('node_per_ke', 'ke'): raise TypeError
    return Q(rate.v * ke.v, 'node')
def to_degree(node):
    if node.u != 'node': raise TypeError
    return Q(node.v * F(11, 7303), 'degree')
def ratio(a, b):
    if a.u != b.u: raise TypeError
    return a.v / b.v
def must_fail(fn):
    try: fn()
    except TypeError: return
    raise AssertionError('Invalid operation unexpectedly passed')

assert 100 * 84 == 8400
part = F(200896, 348895)  # J181 provisional seasonal interpolation
night0 = Q(F(19)+F(75,84),'ke')
night1 = Q(F(18)+F(74,84),'ke')
night = night0 + (night1-night0).scale(part)
total_night = night.scale(2) + Q(F(5),'ke')
daylight = Q(F(100),'ke') - total_night
halfday = daylight.scale(F(1,2))
assert daylight.v + total_night.v == 100

fixed_moon = Q(F('4458.4589937542'),'tong')
noon = Q(F(4200),'tong')
end_rate = (fixed_moon-noon).v
T = halfday.v / 147  # textual working read, not modern physical rate
correction = Q(2*end_rate*T/F(84),'tong')
eclipse = fixed_moon + correction
noon_ke = to_ke(eclipse-noon)
assert to_tong(noon_ke) == eclipse-noon
minutes1 = noon_ke.v * F(144,10)
minutes2 = (eclipse-noon).v * F(1440,8400)
assert minutes1 == minutes2

gas = Q(F(1040),'node')
gas_fixed = gas.scale(1-ratio(noon_ke,halfday))
rate = Q(F(189,2),'node_per_ke')
ke_fixed = node_rate_times_ke(rate,noon_ke)
node = Q(F('2256.3026613191'),'node')
D = node + gas_fixed + ke_fixed
angle = to_degree(D)
magnitude = (F(15)-(D.v-2640)/404)/15
assert abs(float(halfday.v)-28.18980417085506)<1e-10
assert abs(float(minutes1)-44.50955812463024)<1e-8
assert abs(float(gas_fixed.v)-925.9666006047158)<1e-8
assert abs(float(ke_fixed.v)-292.0939751928859)<1e-8
assert abs(float(D.v)-3474.363237116702)<1e-8
assert abs(float(magnitude)-0.8623162975054948)<1e-9
assert '谷雨' not in {'立冬','小雪','大雪','冬至','小寒','大寒'}
must_fail(lambda: D+angle)
must_fail(lambda: D+noon_ke)
must_fail(lambda: D+eclipse)
must_fail(lambda: to_degree(noon_ke))
assert (eclipse-noon).v/100 != noon_ke.v
print('J186 E1 PASS')
print('halfday',float(halfday.v),'noon_ke',float(noon_ke.v))
print('minutes_agree',float(minutes1),'node_D',float(D.v))
print('degree_separate',float(angle.v),'conditional_magnitude',float(magnitude))
print('critical_original_leaf_E3_OPEN')
