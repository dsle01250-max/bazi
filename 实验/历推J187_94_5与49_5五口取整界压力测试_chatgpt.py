#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J187 exact Fraction stress test, NOT historical rounding reconstruction.
All upstream sample values frozen from J181/J185 and provenance in J187 memo.
Five artificial one-unit floor/ceil gates; enumerate 2**5 each rate branch.
"""
from fractions import Fraction as F
from itertools import product
from math import floor, ceil

daily_part=F(200896,348895)  # J181 assumption, NOT historical fact
night=F(19)+F(75,84)+(F(18)+F(74,84)-F(19)-F(75,84))*daily_part
halfday=(F(100)-(2*night+5))/2
fixed_new_moon=F('4458.4589937542')  # J181 freeze, decimal transcription
node_distance=F('2256.3026613191') # J181 freeze

def cut(v, ceil_switch):
    return F(ceil(v) if ceil_switch else floor(v))

def branch(rate):
    outputs=[]
    for bits in product((0,1), repeat=5):
        # Each cut is deliberately **coarse**, not evidence of ancient protocol.
        fixed=cut(fixed_new_moon,bits[0])
        t=halfday/147
        time_corr=cut(2*(fixed-4200)*t/84,bits[1])
        ke=(fixed+time_corr-4200)/84
        gas=cut(1040*(1-ke/halfday),bits[2])
        ke_diff=cut(rate*ke,bits[3])
        node=cut(node_distance,bits[4])
        d=node+gas+ke_diff
        magnitude=(F(15)-(d-2640)/404)/15
        outputs.append((bits,d,magnitude))
    return sorted(outputs,key=lambda row: row[2])

r94=branch(F(189,2))
r49=branch(F(99,2))
assert len(r94)==len(r49)==32
assert r94[0][2]==F(1741,2020) # .8618811881...
assert r94[-1][2]==F(5227,6060) # .8625412541...
assert r49[0][2]==F(5363,6060) # .8849834983...
assert r49[-1][2]==F(2683,3030) # .8854785479...
gap=r49[0][2]-r94[-1][2]
assert gap==F(136,6060)  # .022442244224...
assert gap>0
print('J187 conditional rounding stress PASS')
print('94.5 interval',float(r94[0][2]),float(r94[-1][2]))
print('49.5 interval',float(r49[0][2]),float(r49[-1][2]))
print('minimum separation',float(gap))
print('E3 Yuan-borne evidence: page4 147 and 94.5, page5 per-Qi/Dahan/Yin-minus')
print('Koryo edition leaf unverified; no historical rounding claim')
