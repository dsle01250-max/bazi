#!/usr/bin/env python3
"""P72: type-checked distinct calendar/astrology month registers."""
from dataclasses import dataclass
@dataclass(frozen=True)
class TermMonth:
    ordinal:int
    marker:str
@dataclass(frozen=True)
class ZodiacIngress:
    sign:str
    term:str
    offset_civil_days:int
@dataclass(frozen=True)
class PlanetTableMonth:
    ordinal:int
    origin_hypothesis:str
assert TermMonth(1,"立春").marker=="立春"
assert TermMonth(3,"清明").marker=="清明"
ingress=(ZodiacIngress("雙魚","雨水",1),ZodiacIngress("白羊","春分",3))
assert tuple(x.offset_civil_days for x in ingress)==(1,3)
assert PlanetTableMonth(1,"H_YANO_雨水")!=PlanetTableMonth(1,"H_JIE_立春")
# No type-preserving inference J=Z=Q without a sourced bridge.
def q_slot(month,day):
    assert 1<=month<=12 and 1<=day<=30
    return 30*(month-1)+day-1
assert q_slot(9,2)-q_slot(8,17)==15
print("PASS separate J (solar-term month), Z (zodiac ingress), Q (planet-table solar day)")
print("OPEN: primary manuscript rule Q origin and J/Z/Q conversion")
