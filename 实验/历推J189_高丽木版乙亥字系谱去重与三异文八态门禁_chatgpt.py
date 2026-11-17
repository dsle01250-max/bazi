#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J189: source-genealogy and syntax-gate falsifiers, no probability estimates.
Facts: KCI and Korean heritage sources identify 1613 woodblocks as recarving
of Eulhae metal-type Goryeosa; modern NIKH is a collation, not original leaf.
"""
from fractions import Fraction as F
from itertools import product

# Only sources with verified parent relationship have arrows.
parent={'乙亥字本':None,'1613木板覆刻本':'乙亥字本',
        '1909市岛编刊本':None,'韩国官方校录本':None}
def ancestors(node):
    seen=set()
    while node is not None:
        if node in seen: raise ValueError('genealogy cycle')
        seen.add(node)
        node=parent[node]
    return seen
assert ancestors('1613木板覆刻本') == {'1613木板覆刻本','乙亥字本'}
assert ancestors('乙亥字本') == {'乙亥字本'}
# A copy and its exemplar are NOT automatically 2 independent lineages.
def independent_roots(nodes):
    roots=set()
    for node in nodes:
        path=ancestors(node)
        # Unknown roots are intentionally not counted as positive independence.
        known=[x for x in path if parent[x] is None]
        assert len(known)==1
        roots.add(known[0])
    return roots
assert independent_roots(['乙亥字本','1613木板覆刻本'])=={'乙亥字本'}

# Do not force 3 fields to move together: 2^3 joint string states.
variants=set(product(('每日','每氣'),('大雪','大寒'),('陰曆加','陰曆減')))
assert len(variants)==8
assert ('每日','大雪','陰曆加') in variants
assert ('每氣','大寒','陰曆減') in variants

seasonal_terms=('立冬','小雪','大雪','冬至','小寒','大寒','立春')
assert seasonal_terms.index('大雪')<seasonal_terms.index('冬至')
peak,step=F(51),F(17)
assert peak/step==3 # literal daily decrease exhausts in 3 days, not 大寒
assert peak-2*step==17 # if stop at 大寒 first day
assert peak-3*step==0 # only at end of 大寒/立春 threshold
print('J189 genealogy and 8-state lexical audit PASS')
print('known branch count for 乙亥字+1613:', len(independent_roots(['乙亥字本','1613木板覆刻本'])))
print('mixed textual combinations:',len(variants))
print('1909 image target page/edition ancestry unknown; E3 Korean target leaf OPEN')
