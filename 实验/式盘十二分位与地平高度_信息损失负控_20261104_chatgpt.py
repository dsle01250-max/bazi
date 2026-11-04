#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""式盘几何反证：离散12宫和固定转位并不等于完整地平坐标计算。

Interpretation: a controlled **abstract model**, not reconstruction of a
specific Fuyang bronze/lacquer board or a verified ancient liuren rule.
Historical hypothesis: an instrument taking only a symbolic sector+time
rotation cannot retrieve observer-latitude-dependent celestial altitude.
See 备忘/研究支线_20261104_式盘载体与天文算法分离_盖浑并存规则迭代_chatgpt.md
"""
import math

def alt_deg(lat_deg, dec_deg, hour_angle_deg):
    lat,dec,h=[math.radians(v) for v in (lat_deg,dec_deg,hour_angle_deg)]
    s=(math.sin(lat)*math.sin(dec)
       +math.cos(lat)*math.cos(dec)*math.cos(h))
    return math.degrees(math.asin(max(-1,min(1,s))))

def symbolic_sector(longitude_deg):
    return int((longitude_deg%360)//30)

def symbolic_rotation(sector, offset):
    return (sector+offset)%12

def test():
    for lat, expected in ((0,90),(40,50),(55,35)):
        assert abs(alt_deg(lat,0,0)-expected)<1e-7
    # Same input sector and symbolic rotation, different real altitude.
    fixed_sector=symbolic_sector(0.1)
    out={lat:symbolic_rotation(fixed_sector,3) for lat in (0,40,55)}
    assert len(set(out.values()))==1
    assert symbolic_sector(0.1)==symbolic_sector(29.9)==0
    assert symbolic_sector(30.1)==1
    # If only 12-palace label survives, true ecliptic longitude is not
    # invertible, unless preserved in a separate register or text.
    print("latitude 0/40/55: meridian altitude",
          [round(alt_deg(lat,0,0),4) for lat in (0,40,55)])
    print("symbolic results at same input and offset",out)
    print("continuous longitudes 0.1° and 29.9° both -> sector",
          symbolic_sector(0.1))
    print("PASS: projection/quantization information bounds; NOT proof of lineage")

if __name__=="__main__":
    test()
