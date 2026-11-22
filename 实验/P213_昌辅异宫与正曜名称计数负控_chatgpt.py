#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P213: E1 negative control, label-count ambiguity and Wenchang/Zuofu identity.
Pure mathematical conditional test; not a historical manuscript glyph test.
m = 1..12: lunar-month index, h = 0..11: 子时=0; palace 子=0.
Source formula family: digital seven-juan ch.3 (Shidian link in memo).
"""
import json
from itertools import product

MAIN_14 = ("紫微","天機","太陽","武曲","天同","廉貞",
           "天府","太陰","貪狼","巨門","天相","天梁","七殺","破軍")
EXTRA_5 = ("祿存","文昌","文曲","左輔","右弼")

def wenchang(hour):
    return (10 - hour) % 12

def zuofu(month):
    return (month + 3) % 12

def run():
    same = [(m,h) for m,h in product(range(1,13), range(12))
            if wenchang(h) == zuofu(m)]
    all_pairs = 12 * 12
    monthly = {str(m): sum(1 for a,b in same if a == m) for m in range(1,13)}
    assert len(MAIN_14) == 14 and len(EXTRA_5) == 5
    assert len(MAIN_14) + len(EXTRA_5) == 19
    assert len(MAIN_14) + 4 == 18
    assert len(same) == 12 and all_pairs - len(same) == 132
    assert all((m + h) % 12 == 7 for m,h in same)
    assert (wenchang(0),zuofu(1)) == (10,4) # 正月子时: 戌/辰
    assert (wenchang(6),zuofu(1)) == (4,4)  # 正月午时: 辰/辰
    assert all(v == 1 for v in monthly.values())
    return {
        "status":"PASS_E1_ONLY",
        "inputs":all_pairs,
        "same_palace":len(same),
        "different_palace":all_pairs-len(same),
        "by_month":monthly,
        "formula":"wenchang=(10-h)%12; zuofu=(m+3)%12; equal iff (m+h)%12=7",
        "first_month_zi":[wenchang(0),zuofu(1)],
        "first_month_wu":[wenchang(6),zuofu(1)],
        "fourteen_main_names":len(MAIN_14),
        "four_optional_names_without_lucun":4,
        "printed_name_count_with_lucun":len(MAIN_14)+len(EXTRA_5),
        "historical_starcount_explanation":"OPEN: do not silently exclude Lucun or assume 18 flying stars",
        "historical_double_read":"NOT_DONE",
        "independent_ancient_chart":"NOT_DONE"
    }

if __name__ == "__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
