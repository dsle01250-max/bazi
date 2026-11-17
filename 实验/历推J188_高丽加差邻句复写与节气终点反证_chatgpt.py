#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J188 lexical adjacency and term-boundary discriminator; no historical attribution."""
from fractions import Fraction as F
QI = ('立冬','小雪','大雪','冬至','小寒','大寒','立春')
assert QI.index('大雪') < QI.index('冬至') < QI.index('大寒')
# NIKH Koryosa 50 consecutive sections: base ke-difference & conditional addition.
base_rate = '自後每日損差二分小分十終大雪'
base_sign = '冬至後以刻定差蝕甚在午正已西陰曆以加陽曆以減'
extra = '立冬初日後每氣益所求十七至冬至初日加五十一自後每日損所加十七終於大雪蝕甚在午正已西卽每刻累益其差陰曆以加陽曆以減'
assert all(s in base_rate and s in extra for s in ('每日損','大雪'))
assert '陰曆以加陽曆以減' in base_sign and '陰曆以加陽曆以減' in extra
peak, step = F(51), F(17)
assert peak / step == 3
assert peak - 2*step == 17  # two term starts: 冬至→小寒→大寒
assert peak - 3*step == 0   # possible 大寒段末/立春交界
grid = dict(zip(QI,(0,17,34,51,34,17,0)))
assert grid['冬至']==51 and grid['大寒']==17 and grid['立春']==0
assert all(grid[QI[i+1]]-grid[QI[i]]==17 for i in range(3))
assert all(grid[QI[i+1]]-grid[QI[i]]==-17 for i in range(3,6))
# Distinct witness outcomes; string overlap alone never selects historical origin.
outcomes = {
 '乙亥字+木版均異常':'pre-modern transcript or shared lineage candidate',
 '乙亥字唐讀+木版異常':'woodblock-side change candidate',
 '乙亥字異常+木版唐讀':'diverging edition branches',
 '兩原本唐讀+資料庫異常':'editorial collating candidate'
}
assert len(outcomes)==4
print('J188 E1 lexical/chronological discriminators PASS')
print('Koryo literal -17/day exhausted in 3 days; Daxue precedes solstice')
print('Tang Dahan-start residual',int(peak-2*step))
print('Tang Dahan-end residual',int(peak-3*step))
print('grid', [(x,grid[x]) for x in QI])
print('Korean original-leaf E3 OPEN; wording hypothesis C-grade only')
