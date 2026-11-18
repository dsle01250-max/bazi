#!/usr/bin/env python3
"""Reproducible lookup for Jingyou Liuren twelve lunar-station sectors.

Input is an old-style Chinese mansion coordinate (宿名, intra-mansion degree).
This deliberately does NOT convert to modern ecliptic longitude.
Intervals are inclusive at both ends as transcribed from 释璧度; adjacent
segments therefore start at the following degree, avoiding overlap.
"""
from dataclasses import dataclass

MANSIONS = (
    "角", "亢", "氐", "房", "心", "尾", "箕", "斗", "牛", "女",
    "虚", "危", "室", "壁", "奎", "娄", "胃", "昴", "毕", "觜",
    "参", "井", "鬼", "柳", "星", "张", "翼", "轸",
)
INDEX = {name: i for i, name in enumerate(MANSIONS)}
@dataclass(frozen=True)
class Sector:
    start: tuple[str, int]
    end: tuple[str, int]
    general: str
    branch: str

SECTORS = (
    Sector(("轸",12),("氐",4),"天罡","辰"),
    Sector(("氐",5),("尾",9),"太冲","卯"),
    Sector(("尾",10),("斗",11),"功曹","寅"),
    Sector(("斗",12),("女",7),"大吉","丑"),
    Sector(("女",8),("危",15),"神后","子"),
    Sector(("危",16),("奎",4),"登明","亥"),
    Sector(("奎",5),("胃",6),"河魁","戌"),
    Sector(("胃",7),("毕",11),"从魁","酉"),
    Sector(("毕",12),("井",15),"传送","申"),
    Sector(("井",16),("柳",8),"小吉","未"),
    Sector(("柳",9),("张",16),"胜光","午"),
    Sector(("张",17),("轸",11),"太乙","巳"),
)

def coordinate(position):
    mansion, degree = position
    if mansion not in INDEX or degree < 0:
        raise ValueError(position)
    return INDEX[mansion], degree

def between(point, start, end):
    p, a, b = map(coordinate, (point, start, end))
    # All intervals follow the mansion cycle; the first and last sectors wrap.
    if a <= b:
        return a <= p <= b
    return p >= a or p <= b

def lookup(mansion, degree):
    point = (mansion, degree)
    hits = [s for s in SECTORS if between(point, s.start, s.end)]
    if len(hits) != 1:
        raise ValueError(f"coordinate {point} has {len(hits)} matching sectors")
    return hits[0].general, hits[0].branch

def self_test():
    expected = {
        ("斗",11): ("功曹","寅"),
        ("斗",12): ("大吉","丑"),
        ("张",16): ("胜光","午"),
        ("张",17): ("太乙","巳"),
        ("轸",11): ("太乙","巳"),
        ("轸",12): ("天罡","辰"),
    }
    for point, value in expected.items():
        assert lookup(*point) == value, (point, lookup(*point), value)

if __name__ == "__main__":
    self_test()
    for point in (("斗",6), ("斗",11), ("斗",12), ("张",16), ("张",17)):
        print(point, "->", lookup(*point))
