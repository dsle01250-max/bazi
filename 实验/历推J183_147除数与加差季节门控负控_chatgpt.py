#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J183: text-driven gates and arithmetic; standard library only.
No independent historical reconstruction or calibration to modern eclipse.
"""
from fractions import Fraction as F

# Frozen J181 Yangcheng table and its explicitly provisional daily interpolation.
fraction = F(200896, 348895)
night = F(19)+F(75,84) + (F(18)+F(74,84)-F(19)-F(75,84))*fraction
halfday = (100-(2*night+5))*F(84,200)
time_diff = halfday/147                 # New Tang working parse: 約 = divide by
new_moon = F('4458.4589937542')         # J181 frozen conditional value
correction = 2*(new_moon-4200)*time_diff/84
noon_to_eclipse = (new_moon+correction-4200)/100
rate94 = F(189,2)
rate49 = F(99,2)
ke94 = rate94*noon_to_eclipse/84
ke49 = rate49*noon_to_eclipse/84
mag94 = F('0.9094604758')               # J181 print-rounded, not claimed exact
mag49 = mag94+(ke94-ke49)/(404*15)

assert abs(float(time_diff)-0.16108459526203)<1e-12
assert abs(float(correction)-0.99128005716)<1e-8
assert abs(float(noon_to_eclipse)-2.594502738)<1e-8
assert rate94 == F(21,10)*45           # numeric structural discriminator
assert abs(float(ke94)-2.9188155804)<1e-8
assert abs(float(ke49)-1.5289033992)<1e-8
assert abs(float(mag49)-0.9096898342)<1e-8

seasonal_terms = ['立春','雨水','惊蛰','春分','清明','谷雨','立夏','小满','芒种',
'夏至','小暑','大暑','立秋','处暑','白露','秋分','寒露','霜降',
'立冬','小雪','大雪','冬至','小寒','大寒']
winter_gate = {'立冬','小雪','大雪','冬至','小寒','大寒'}
assert '谷雨' not in winter_gate         # 822-04-25 spring condition
assert '冬至' in winter_gate
assert seasonal_terms.index('大雪')<seasonal_terms.index('冬至')
# Competing source's literal timeline says decrease *after* solstice, ends at
# 大雪 *before* solstice. That literal timeline cannot be executed as written.

print('halfday_ancient_84_ke', float(halfday))
print('time_difference_halfday_over_147', float(time_diff))
print('eclipse_small_correction', float(correction))
print('eclipse_noon_distance_ke', float(noon_to_eclipse))
print('ke_difference_94_5', float(ke94))
print('ke_difference_49_5', float(ke49))
print('conditional_magnitude_94_5',float(mag94))
print('conditional_magnitude_49_5',float(mag49))
print('add_difference_822',0,'(seasonal gate)')
print('Koryo daily-decrease / ends-at-Daxue literal branch: INCONSISTENT')
