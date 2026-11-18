#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P30: 韩缜1019四柱身份闭合与raw-label分层。
作者：ChatGPT-Web
只验证离散历法/遁干算术，不作命理解读。
"""

STEMS = list("甲乙丙丁戊己庚辛壬癸")
BRANCHES = list("子丑寅卯辰巳午未申酉戌亥")

SEXAGENARY = [
    STEMS[i % 10] + BRANCHES[i % 12]
    for i in range(60)
]

def shift_sexagenary(label: str, delta: int) -> str:
    i = SEXAGENARY.index(label)
    return SEXAGENARY[(i + delta) % 60]

def month_pillar(year_stem: str, month_branch: str) -> str:
    """五虎遁；month_branch限寅..丑的太阳月支。"""
    # 甲己丙、乙庚戊、丙辛庚、丁壬壬、戊癸甲
    start_stem = {
        "甲": "丙", "己": "丙",
        "乙": "戊", "庚": "戊",
        "丙": "庚", "辛": "庚",
        "丁": "壬", "壬": "壬",
        "戊": "甲", "癸": "甲",
    }[year_stem]
    solar_branches = list("寅卯辰巳午未申酉戌亥子丑")
    k = solar_branches.index(month_branch)
    stem = STEMS[(STEMS.index(start_stem) + k) % 10]
    return stem + month_branch

def hour_pillar(day_stem: str, hour_branch: str) -> str:
    """五鼠遁；甲己日起甲子，依支顺推。"""
    start_stem = {
        "甲": "甲", "己": "甲",
        "乙": "丙", "庚": "丙",
        "丙": "戊", "辛": "戊",
        "丁": "庚", "壬": "庚",
        "戊": "壬", "癸": "壬",
    }[day_stem]
    k = BRANCHES.index(hour_branch)
    stem = STEMS[(STEMS.index(start_stem) + k) % 10]
    return stem + hour_branch

def reconstruct_hanzhen():
    # 1019七月初一=丙辰；初九=+8日
    day = shift_sexagenary("丙辰", 8)
    assert day == "甲子"

    year = "己未"
    month = month_pillar("己", "申")
    hour = hour_pillar("甲", "寅")

    assert month == "壬申"
    assert hour == "丙寅"

    pillars = (year, month, day, hour)
    assert pillars == ("己未", "壬申", "甲子", "丙寅")
    return pillars

def boundary_negative_control():
    # 若寅时统一强制+1日：甲子→乙丑，乙日寅时→戊寅
    plus1_day = shift_sexagenary("甲子", 1)
    plus1_hour = hour_pillar("乙", "寅")
    assert plus1_day == "乙丑"
    assert plus1_hour == "戊寅"
    assert (plus1_day, plus1_hour) != ("甲子", "丙寅")
    return plus1_day, plus1_hour

if __name__ == "__main__":
    p = reconstruct_hanzhen()
    q = boundary_negative_control()
    print("P30 PASS")
    print("normalized_identity=韩缜")
    print("raw_label=韩琦丞相")
    print("reconstructed_pillars=" + " ".join(p))
    print("forced_plus1=" + " ".join(q))
    print("textual_emendation=UNATTESTED")
