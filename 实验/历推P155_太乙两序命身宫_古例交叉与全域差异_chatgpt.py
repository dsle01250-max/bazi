#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P155: competing Taiyi natal palace placement candidate operators.
Source texts are electronic transcriptions only; these are publicly exposed
teaching examples. NO hidden historical natal chart, E3, or transmission claim.
Run: python3 实验/历推P155_太乙两序命身宫_古例交叉与全域差异_chatgpt.py
"""
from __future__ import annotations
from itertools import product
import unittest

ZHI = "子丑寅卯辰巳午未申酉戌亥"
GAN = "甲乙丙丁戊己庚辛壬癸"

def idx(x: str) -> int: return ZHI.index(x)
def palace(i: int) -> str: return ZHI[i % 12]
def residue(i: int) -> int: return i % 12

def model_T(y: int, m: int, d: int, h: int, sigma: int) -> tuple[int, int]:
    """Baojian: month branch label on year branch; count to hour/day."""
    if sigma not in (1,-1): raise ValueError("direction must be +/-1")
    return residue(y + sigma * (h-m)), residue(y + sigma * (d-m))

def model_G(y: int, m: int, d: int, h: int, sigma: int) -> tuple[int, int]:
    """Gujin: year label on month branch for ming; month label on day for shen."""
    if sigma not in (1,-1): raise ValueError("direction must be +/-1")
    return residue(m + sigma * (h-y)), residue(d - sigma * (h-m))

def month_stem(year_stem: str, month_branch: str) -> str:
    """Conventional Five-Tiger bridge; branch must be a solar-month sequence."""
    return GAN[(2*GAN.index(year_stem) + 2 + (idx(month_branch)-2)%12) % 10]

def hour_stem(day_stem: str, hour_branch: str) -> str:
    """Conventional Five-Rat bridge; no midnight-boundary claim."""
    return GAN[(2*GAN.index(day_stem) + idx(hour_branch)) % 10]

PUBLIC_TRAINING = (
    dict(id="T_YANG_JIAZI",source="T",year="甲子",month="丙寅",
         day="戊辰",hour="庚申",sigma=1,observed=("午","寅")),
    dict(id="T_YIN_YICHOU",source="T",year="乙丑",month="戊寅",
         day="丙午",hour="丙申",sigma=-1,observed=("未","酉")),
    dict(id="G_YIN_WUCHEN",source="G",year="戊辰",month="丁巳",
         day="辛未",hour="庚寅",sigma=-1,observed=("未","辰")),
)

def as_args(x):
    return idx(x["year"][1]),idx(x["month"][1]),idx(x["day"][1]),idx(x["hour"][1]),x["sigma"]

def count_over_12power4(sigma: int) -> dict[str,int]:
    out={"n":0,"ming":0,"shen":0,"both":0}
    for y,m,d,h in product(range(12),repeat=4):
        a=model_T(y,m,d,h,sigma); b=model_G(y,m,d,h,sigma)
        im=(a[0]==b[0]); ish=(a[1]==b[1])
        out["n"]+=1;out["ming"]+=im;out["shen"]+=ish
        out["both"]+=im and ish
        # Analytic check, no sampling. M_G-M_T = (1+sigma)*(m-y) mod 12.
        assert residue(b[0]-a[0])==residue((1+sigma)*(m-y))
    return out

class Tests(unittest.TestCase):
    def test_three_public_teaching_examples_and_discriminants(self):
        alt={ "T_YANG_JIAZI":("戌","戌"),"T_YIN_YICHOU":("未","子"),
              "G_YIN_WUCHEN":("未","寅") }
        for x in PUBLIC_TRAINING:
            self.assertEqual(month_stem(x["year"][0],x["month"][1]),x["month"][0],x["id"])
            self.assertEqual(hour_stem(x["day"][0],x["hour"][1]),x["hour"][0],x["id"])
            which=model_T if x["source"]=="T" else model_G
            other=model_G if x["source"]=="T" else model_T
            self.assertEqual(tuple(map(palace,which(*as_args(x)))),x["observed"],x["id"])
            self.assertEqual(tuple(map(palace,other(*as_args(x)))),alt[x["id"]],x["id"])
    def test_exhaustive_formal_counts(self):
        self.assertEqual(count_over_12power4(1),{"n":20736,"ming":3456,"shen":1728,"both":288})
        self.assertEqual(count_over_12power4(-1),{"n":20736,"ming":20736,"shen":1728,"both":1728})
    def test_inverse_branch_identical_ming_but_not_shen(self):
        for y,m,h in product(range(12),repeat=3):
            self.assertEqual(model_T(y,m,0,h,-1)[0],model_G(y,m,0,h,-1)[0])
        self.assertNotEqual(model_T(1,2,6,8,-1)[1],model_G(1,2,6,8,-1)[1])
    def test_invalid_direction_rejected(self):
        with self.assertRaises(ValueError):model_T(0,2,4,8,0)
        with self.assertRaises(ValueError):model_G(0,2,4,8,2)

if __name__=="__main__":
    unittest.main(verbosity=2)
