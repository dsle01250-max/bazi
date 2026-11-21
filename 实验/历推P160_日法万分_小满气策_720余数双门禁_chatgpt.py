#!/usr/bin/env python3
# coding: utf-8
"""P160: reproducible exact-rational audit of Taiyi 720-day cycles.

The earlier P159 (sum of day-fen) %720 was DIMENSIONALLY INVALID.
This code takes day-fen -> days BEFORE modulo 720. All counterfactual
scenarios are explicitly labeled, NEVER historic reconstructions.
Source texts: Gujin Tushu Jicheng Yishu Dian juan 697/698, transcription.
S1 original print numerals NOT independently high-resolution verified.
Run: python3 实验/历推P160_日法万分_小满气策_720余数双门禁_chatgpt.py
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as Q
import unittest

FEN_PER_DAY=10000
YEAR_FEN=3652425  # one year = 365.2425 days, P697 original rule
TERM_FEN=Q(YEAR_FEN,24)
EPOCH_FEN=133235450
YEAR5_FEN=18262125
PRINTED_XIAOMAN_FEN=Q("1522843.75")
MEAN_XIAOMAN_FEN=10*TERM_FEN
PUBLISHED_TRIAD=(188,44,8)

@dataclass(frozen=True)
class DayFen:
    value:Q
    def __post_init__(self):
        if not isinstance(self.value,Q):
            raise TypeError("day-fen requires exact Fraction, not raw days")

def accumulate(*parts:DayFen)->DayFen:
    if any(not isinstance(x,DayFen) for x in parts):
        raise TypeError("mixing fen and day is forbidden")
    return DayFen(sum((p.value for p in parts),Q(0)))

def to_days(amount:DayFen)->Q:
    if not isinstance(amount,DayFen):
        raise TypeError("convert day-fen before day modulus")
    return amount.value / FEN_PER_DAY

@dataclass(frozen=True)
class Cycle:
    remainder720_days: Q
    tian_integer_day: int
    di: int
    ren: int

def cycles_from_fen(total:DayFen)->Cycle:
    rem=to_days(total)%720
    # CONDITIONAL: truncate fractional day. The ancient rounding convention
    # is not independently secured by the original printed calculation image.
    t=rem.numerator//rem.denominator
    return Cycle(rem,t,t%72,t%12)

def example(xiaoman_fen:Q,post_term_days:int)->tuple[DayFen,Cycle]:
    if not 0<=post_term_days<31:
        raise ValueError("post-term-day count out of experimental bounds")
    total=accumulate(DayFen(Q(EPOCH_FEN)),DayFen(Q(YEAR5_FEN)),
                     DayFen(xiaoman_fen),
                     DayFen(Q(post_term_days*FEN_PER_DAY)))
    return total,cycles_from_fen(total)

class P160Tests(unittest.TestCase):
    def test_exact_given_scale_from_juan697(self):
        self.assertEqual(YEAR5_FEN,5*YEAR_FEN)
        self.assertEqual(TERM_FEN,Q("152184.375"))
        self.assertEqual(Q(YEAR_FEN,FEN_PER_DAY),Q("365.2425"))
    def test_neighboring_terms_and_isolated_xiaoman_deviation(self):
        self.assertEqual(9*TERM_FEN,Q("1369659.375")) # 立夏
        self.assertEqual(MEAN_XIAOMAN_FEN,Q("1521843.75"))
        self.assertEqual(11*TERM_FEN,Q("1674028.125")) # 芒种
        self.assertEqual(PRINTED_XIAOMAN_FEN-MEAN_XIAOMAN_FEN,Q(1000))
        self.assertEqual((PRINTED_XIAOMAN_FEN-MEAN_XIAOMAN_FEN)/FEN_PER_DAY,Q("0.1"))
        self.assertEqual(PRINTED_XIAOMAN_FEN-9*TERM_FEN,TERM_FEN+1000)
        self.assertEqual(11*TERM_FEN-PRINTED_XIAOMAN_FEN,TERM_FEN-1000)
    def test_literal_p698_scaled_correctly(self):
        tot,out=example(PRINTED_XIAOMAN_FEN,8)
        self.assertEqual(tot.value,Q("153100418.75"))
        self.assertEqual(to_days(tot),Q("15310.041875"))
        self.assertEqual(out.remainder720_days,Q("190.041875"))
        self.assertEqual((out.tian_integer_day,out.di,out.ren),(190,46,10))
        # P159's 338 arose by modulo on fen WITHOUT conversion.
        self.assertEqual(int(tot.value)%720,338)
        self.assertNotEqual(int(tot.value)%720,out.tian_integer_day)
        with self.assertRaises(TypeError):cycles_from_fen(tot.value) # rejects raw fraction
    def test_mean_term_fix_only_still_fails(self):
        tot,out=example(MEAN_XIAOMAN_FEN,8)
        self.assertEqual(out.remainder720_days,Q("189.941875"))
        self.assertEqual((out.tian_integer_day,out.di,out.ren),(189,45,9))
        self.assertNotEqual((out.tian_integer_day,out.di,out.ren),PUBLISHED_TRIAD)
    def test_two_NONHISTORIC_proposals_both_fit(self):
        literal6=example(PRINTED_XIAOMAN_FEN,6)[1]
        mean7=example(MEAN_XIAOMAN_FEN,7)[1]
        self.assertEqual(literal6.remainder720_days,Q("188.041875"))
        self.assertEqual(mean7.remainder720_days,Q("188.941875"))
        for out in (literal6,mean7):
            self.assertEqual((out.tian_integer_day,out.di,out.ren),PUBLISHED_TRIAD)
        self.assertNotEqual(literal6.remainder720_days,mean7.remainder720_days)
    def test_scenarios_keep_raw_evidence_unchanged(self):
        table={}
        for label,xiaoman,postdays in (
          ("TRANSCRIPTION_LITERAL",PRINTED_XIAOMAN_FEN,8),
          ("MEAN_QI_ONLY_HYPOTHETICAL",MEAN_XIAOMAN_FEN,8),
          ("SIX_DAY_ONLY_HYPOTHETICAL",PRINTED_XIAOMAN_FEN,6),
          ("MEAN_QI_SEVEN_DAY_HYPOTHETICAL",MEAN_XIAOMAN_FEN,7)):
            v=example(xiaoman,postdays)[1]
            table[label]=(v.tian_integer_day,v.di,v.ren)
        self.assertEqual(table,{
          "TRANSCRIPTION_LITERAL":(190,46,10),
          "MEAN_QI_ONLY_HYPOTHETICAL":(189,45,9),
          "SIX_DAY_ONLY_HYPOTHETICAL":(188,44,8),
          "MEAN_QI_SEVEN_DAY_HYPOTHETICAL":(188,44,8)})
    def test_type_rejection(self):
        with self.assertRaises(TypeError):
            accumulate(DayFen(Q(10)),Q(1))
        with self.assertRaises(TypeError):
            to_days(Q("365.2425"))
if __name__=="__main__":
    unittest.main(verbosity=2)
