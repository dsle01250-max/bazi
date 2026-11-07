#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推79L：用《西游录》历史两段里程次序测试寻思干地名候选。
E1：大圆几何反事实，不能当元代路线里数或元历地理零点复原。
作者：ChatGPT-Web，2026-11-07；仅标准库。
"""
import math
from dataclasses import dataclass

@dataclass(frozen=True)
class Pt:
    lat: float
    lon: float

# Sources are documented in the 79L memo. Modern coordinates, not Yuan's measurements.
OTRAR = Pt(42 + 51/60 + 8.64/3600, 68 + 18/60 + 9.26/3600)
SAMARKAND = Pt(39.65416667, 66.95972222)
BUKHARA = Pt(39.77026, 64.43069)
TASHKENT = Pt(41.26465, 69.216270)

RADIUS_KM = 6371

def gc_distance(a, b):
    p1,p2 = math.radians(a.lat), math.radians(b.lat)
    dp = math.radians(b.lat-a.lat)
    dl = math.radians(b.lon-a.lon)
    h=math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*RADIUS_KM*math.asin(math.sqrt(h))

def candidate_ratio(candidate):
    return gc_distance(OTRAR,candidate)/gc_distance(candidate,BUKHARA)

def main():
    # Text: Otrar->X > 1000 li, X->Pu Hua ~600--700 li.
    # This ratio test cancels a *common* ancient li scale, if both route mileages are comparable.
    text_lower_bound = 1000/700
    s = candidate_ratio(SAMARKAND)
    t = candidate_ratio(TASHKENT)
    assert s>text_lower_bound
    assert t<text_lower_bound
    assert gc_distance(OTRAR,SAMARKAND)>gc_distance(SAMARKAND,BUKHARA)
    assert gc_distance(OTRAR,TASHKENT)<gc_distance(TASHKENT,BUKHARA)
    assert abs(s-1.7208054336743013)<1e-11
    assert abs(t-0.4390759285843607)<1e-11

    # Q=(actual ancient Otrar->Tashkent distance / modern straight OT)
    #   /(actual ancient Tashkent->Bukhara distance / modern straight TB).
    # Historical road data are not known, so this is a required relative detour,
    # not a measured detour and certainly not a probability or odds ratio.
    required_relative_detour = text_lower_bound/t
    assert 3.25 < required_relative_detour < 3.26
    # Observed primary author's name, 3 traditions and independent city identity:
    # sources must be checked philologically; code only protects model scope.
    print("TEXT R >", round(text_lower_bound, 6))
    for name,site in (("Samarkand",SAMARKAND),("Tashkent",TASHKENT)):
        print(name, "Otrar-X",round(gc_distance(OTRAR,site),3),
              "X-Bukhara",round(gc_distance(site,BUKHARA),3),
              "R",round(candidate_ratio(site),6))
    print("Tashkent hypothesis requires ancient relative road detour factor >",
          round(required_relative_detour,6))
    print("OPEN: 1726 copper-print two glyphs; Ming Yuan56 both glyphs/plate centres.")
    print("NOT PROVED: old-to-modern li; astronomy location parameter; old roads.")

if __name__ == "__main__":
    main()
