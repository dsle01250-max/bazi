#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P161: Taiyi 60-year epoch recurrence, 720/72/24/36 cycles, and chart projection.

A standard-library E1 audit of conditions transcribed in Gujin Tushu Jicheng
art dian 697-698, NOT an E3 historical natal-chart validation.  The historical
source's day-fen and incomplete/uncertain page images are preserved as such.

Run:
 python3 实验/历推P161_祖数跨元720与小游四神宫位互证_chatgpt.py
"""
from fractions import Fraction as Q
from math import lcm
import unittest

FEN_PER_DAY = 10000
YEAR_FEN = 3652425
CYCLE_FEN = 720*FEN_PER_DAY
ROOTS = (
    ("中元甲子_嘉靖四十三年",126944450),
    ("下元甲子_天启四年",130089950),
    ("上元甲子_康熙二十三年",133235450),
)
SKY_24 = ("亥","午","寅","卯","酉","申","子","巳")  # 8 stations * 3 = 24
FOUR_36 = ("亥","午","寅","卯","辰","酉","申","子","巳","戌","未","丑")
EARTH = "子丑寅卯辰巳午未申酉戌亥"

def epoch_day_fen_reduced(root_fen: int)->Q:
    if not isinstance(root_fen,int):raise TypeError("root must be day-fen integer")
    return Q(root_fen%CYCLE_FEN,FEN_PER_DAY)
def cycle_heaven_days(day_fen:Q)->Q:
    if not isinstance(day_fen,Q):raise TypeError("requires exact DAY-FEN quantity")
    return (day_fen/FEN_PER_DAY)%720
def day_to_integer_hypothesis(cycle_days:Q)->int:
    """Explicit E1 model only, ancient rounding/zero policies NOT ink-verified."""
    if not isinstance(cycle_days,Q):raise TypeError("expects DAY fraction")
    return cycle_days.numerator//cycle_days.denominator
def xiaoyou(n:int)->str:
    if not isinstance(n,int) or n<1:raise ValueError("positive integral tian days only")
    return SKY_24[((n-1)%24)//3]
def sishen(n:int)->str:
    if not isinstance(n,int) or n<1:raise ValueError("positive integral tian days only")
    return FOUR_36[((n-1)%36)//3]
def ju(n:int)->int:
    if not isinstance(n,int) or n<1:raise ValueError("positive day counts only")
    return (n-1)%72+1  # residue zero is position 72
def sky_constant(m:int,h:int)->int:
    if not (0<=m<12 and 0<=h<12):raise ValueError("branch index range")
    return (m+h)%12
def sky_to_earth(tian_branch:str,C:int)->str:
    if tian_branch not in EARTH or not 0<=C<12:raise ValueError("sky/earth interface")
    return EARTH[(C-EARTH.index(tian_branch))%12]

def text_case(month_fen:Q=Q("1522843.75"),post_days:int=8):
    """Printed-transcription baseline: no silent changes to 8-day count."""
    if not isinstance(month_fen,Q) or not isinstance(post_days,int):
        raise TypeError("keep unit and scenario types explicit")
    raw=Q(ROOTS[2][1]+5*YEAR_FEN+post_days*FEN_PER_DAY)+month_fen
    rem=cycle_heaven_days(raw)
    n=day_to_integer_hypothesis(rem)
    return {"raw_fen":raw,"days720":rem,"tian":n,
            "di":n%72,"ren":n%12,
            "xiaoyou":xiaoyou(n),"sishen":sishen(n)}

class Tests(unittest.TestCase):
    def test_60_year_recurrence_equals_root_differences(self):
        step=(60*YEAR_FEN)%CYCLE_FEN
        self.assertEqual(step,3145500)
        self.assertEqual(ROOTS[1][1]-ROOTS[0][1],step)
        self.assertEqual(ROOTS[2][1]-ROOTS[1][1],step)
        self.assertEqual(Q(60*YEAR_FEN,FEN_PER_DAY),Q("21914.55"))
        self.assertEqual(Q(step,FEN_PER_DAY),Q("314.55"))
    def test_ancestor_alternative_record_is_exact_720_reduction(self):
        self.assertEqual(epoch_day_fen_reduced(ROOTS[0][1]),Q("454.445"))
        self.assertEqual(epoch_day_fen_reduced(ROOTS[1][1]),Q("48.995"))
        self.assertEqual(epoch_day_fen_reduced(ROOTS[2][1]),Q("363.545"))
        # Variant reading in juan 697 upper root: 三百六十三日五四五
    def test_day_fen_before_cycle_and_public_188_vs_literal_190(self):
        a=text_case()
        self.assertEqual(a["raw_fen"],Q("153100418.75"))
        self.assertEqual(a["days720"],Q("190.041875"))
        self.assertEqual((a["tian"],a["di"],a["ren"]),(190,46,10))
        self.assertEqual((a["xiaoyou"],a["sishen"]),("巳","卯"))
        self.assertEqual(xiaoyou(188),"子")
        self.assertEqual(sishen(188),"寅")
        self.assertEqual((ju(188),ju(190)),(44,46))
    def test_both_188_counterfactuals_remain_unproved(self):
        a=text_case(Q("1522843.75"),6)
        b=text_case(Q("1521843.75"),7)
        self.assertEqual(a["days720"],Q("188.041875"))
        self.assertEqual(b["days720"],Q("188.941875"))
        self.assertEqual((a["tian"],a["di"],a["ren"]),(188,44,8))
        self.assertEqual((b["tian"],b["di"],b["ren"]),(188,44,8))
        self.assertNotEqual(a["days720"],b["days720"])
    def test_24_and_36_both_factor_through_72(self):
        self.assertEqual(lcm(24,36),72)
        for n in range(1,721):
            self.assertEqual(xiaoyou(n),xiaoyou(ju(n)))
            self.assertEqual(sishen(n),sishen(ju(n)))
        # These outputs therefore cannot be counted as independent
        # observations beyond the common 72-residue.
    def test_transcribe_known_44_chart_locations_to_ground(self):
        C=sky_constant(5,2)  # 月巳时寅; sky_constant = 未=7
        self.assertEqual(C,7)
        names = {
            "五福":"申","君基":"辰","臣基":"子","民基":"巳",
            "小游":"子","四神":"寅","客参将":"午",
        }
        target = {
            "五福":"亥","君基":"卯","臣基":"未","民基":"寅",
            "小游":"未","四神":"巳","客参将":"丑",
        }
        self.assertEqual({k:sky_to_earth(v,C) for k,v in names.items()},target)
        self.assertEqual((sky_to_earth(xiaoyou(190),C),
                          sky_to_earth(sishen(190),C)),("寅","辰"))
        self.assertEqual((sky_to_earth(xiaoyou(188),C),
                          sky_to_earth(sishen(188),C)),("未","巳"))
    def test_invalid_model_inputs(self):
        with self.assertRaises(TypeError):cycle_heaven_days(Q("190.5").numerator)
        with self.assertRaises(ValueError):xiaoyou(0)
        with self.assertRaises(ValueError):sky_to_earth("己",7)
        with self.assertRaises(ValueError):sky_constant(12,0)
if __name__ == "__main__":
    unittest.main(verbosity=2)
