#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J190: two source-internal end-of-term numerical negative controls.
E1 exact Fraction model, NOT a recovered ancient day-by-day rounding rule.
No external packages, no modern eclipse data, no originals silently modified.
"""
from fractions import Fraction as F

TONG, SECOND = 8400, 8
# 高麗史卷50: 中節十五餘一千八百三十五秒五; 秒法八.
QI = F(15) + F(1835, TONG) + F(5, SECOND * TONG)
assert abs(float(QI)-15.218526785714285)<1e-12

# Basic eclipse ke difference: from Lidong max 94.5, loss 2.10 per day.
ke_max, ke_daily = F(189,2), F(21,10)
ke_zero = ke_max / ke_daily
assert ke_zero == 45
assert ke_zero - 2*QI > 14  # Daxue opening is too early by >14d.
assert abs(ke_zero - 3*QI) < 1  # end of Daxue/start of Dongzhi.
assert ke_max - ke_daily*2*QI > 30
assert ke_max - ke_daily*3*QI < 0

# Gas difference: from Dongzhi max 2350, daily loss 26.
gas_max, gas_daily = F(2350), F(26)
gas_zero = gas_max / gas_daily
assert gas_zero == F(1175,13)
assert gas_zero - 5*QI > 14  # Jingzhe opening >14d before zero.
assert abs(gas_zero - 6*QI) < 1 # Jingzhe end/Chunfen opening.
assert gas_max - gas_daily*5*QI > 370
assert gas_max - gas_daily*6*QI < 0

terms=('立冬','小雪','大雪','冬至','小寒','大寒','立春')
seasonal_add=dict(zip(terms,(0,17,34,51,34,17,0)))
assert seasonal_add['冬至'] == 3*17
assert seasonal_add['大寒']==17 and seasonal_add['立春']==0
assert terms.index('大雪') < terms.index('冬至')
# Shidian OCR is “每曰”, not a verified historical missing “日” variant.
ocr='自後每曰損所加十七終於大雪'
modern='自後每日損所加十七終於大雪'
assert '每曰損' in ocr and '每日損' in modern and len(ocr)==len(modern)

print('J190 internal two-control and OCR source guard PASS')
for name,val in (
 ('qi_days',QI),
 ('ke_zero_days_after_lidong',ke_zero),
 ('ke_remain_at_daxue_begin',ke_max-ke_daily*2*QI),
 ('ke_remain_at_dongzhi_begin',ke_max-ke_daily*3*QI),
 ('gas_zero_days_after_dongzhi',gas_zero),
 ('gas_remain_at_jingzhe_begin',gas_max-gas_daily*5*QI),
 ('gas_remain_at_chunfen_begin',gas_max-gas_daily*6*QI)):
    print(name,round(float(val),9))
print('Source-derived priority: term-end for 終大雪/終驚蟄/終大寒')
print('Actual historical rounding, 2024 annotations, Korean original leaves: OPEN')
