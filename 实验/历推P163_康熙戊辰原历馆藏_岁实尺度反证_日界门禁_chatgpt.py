#!/usr/bin/env python3
# coding: utf-8
"""P163: exact fractions to rule out Qing-year-length explanation of a 2-day
Taiyi day-count mismatch; preserve catalog vs source-ink evidence separately.

All values are conditional on unproofread Gujin Tushu Jicheng 697/698
transcriptions and the tentatively FLOORED integer tian. Does NOT verify any
1688 original printed Xiaoman clock, a historical natal chart, or E4 lineage.
Run: python3 实验/历推P163_康熙戊辰原历馆藏_岁实尺度反证_日界门禁_chatgpt.py
"""
from datetime import date,timedelta
from fractions import Fraction as Q
import unittest

FEN_PER_DAY=10000
Y_TAIYI=Q("365.2425")
Y_QING=Q("365.2421875")
XIAOMAN_DIGITAL=Q("1522843.75")
XIAOMAN_CALCULATED=Q("1521843.75")
RAW_ROOT_FEN=Q(133235450)
RAW_YEAR5_FEN=Q(18262125)
POST_DAYS_IN_DIGITAL=8
BOOK_LATER_TIAN=188
CYCLE=720
SOURCE_KIND="GJTSJ_ELECTRONIC_UNPROOFREAD"
CATALOG_KIND="BIBLIOGRAPHIC_ONLY_NO_1688_TERM_INK"

def taiyi_days(term_fen:Q,post_days:int,year_days:Y_TAIYI.__class__=Y_TAIYI,
               update_mean_term_from_year:bool=False)->Q:
    """Cycle units are whole DAYS, not day-fen. Optional official-year swap
    is a HYPOTHETICAL sensitivity test and never an attested text variant.
    """
    if not isinstance(term_fen,Q) or not isinstance(year_days,Q):
        raise TypeError("day-fen and years must use exact Fraction")
    if not isinstance(post_days,int) or post_days<0: raise ValueError("post days")
    changed_year_fen = 5*year_days*FEN_PER_DAY
    changed_term_fen = (10*year_days/24*FEN_PER_DAY
                        if update_mean_term_from_year else term_fen)
    numerator=RAW_ROOT_FEN+changed_year_fen+changed_term_fen+post_days*FEN_PER_DAY
    return (numerator/FEN_PER_DAY)%CYCLE

def triad(rem:Q)->tuple[int,int,int]:
    # This FLOORED policy is an E1 explicit model only; historical rule not verified.
    if not isinstance(rem,Q): raise TypeError("fraction day")
    n=rem.numerator//rem.denominator
    return n,n%72,n%12

def source_literal()->Q:
    return (RAW_ROOT_FEN+RAW_YEAR5_FEN+XIAOMAN_DIGITAL+
            POST_DAYS_IN_DIGITAL*FEN_PER_DAY)/FEN_PER_DAY%CYCLE

def lower_correction_needed_for_188()->Q:
    """Minimum *strict* negative shift at fixed cycle to enter floor 188."""
    return source_literal()-Q(189)

class P163Checks(unittest.TestCase):
    def test_source_integer_day_units(self):
        self.assertEqual(RAW_YEAR5_FEN,5*Y_TAIYI*FEN_PER_DAY)
        self.assertEqual(source_literal(),Q("190.041875"))
        self.assertEqual(triad(source_literal()),(190,46,10))
        self.assertEqual(BOOK_LATER_TIAN,188)
    def test_qing_official_suishi_and_duration(self):
        self.assertEqual(Y_TAIYI-Y_QING,Q(1,3200))
        self.assertEqual((Y_TAIYI-Y_QING)*86400,27)
        self.assertEqual(5*(Y_TAIYI-Y_QING)*86400,135)
        self.assertEqual(Q(10,24)*(Y_TAIYI-Y_QING)*86400,Q("11.25"))
        self.assertEqual((5+Q(10,24))*(Y_TAIYI-Y_QING)*86400,Q("146.25"))
    def test_official_year_swap_cannot_make_188(self):
        only_year=taiyi_days(XIAOMAN_DIGITAL,8,Y_QING)
        self.assertEqual(only_year,Q("190.0403125"))
        self.assertEqual(triad(only_year),(190,46,10))
        # Compute ten equally spaced mean terms with official year constant.
        BOTH=taiyi_days(XIAOMAN_DIGITAL,8,Y_QING,True)
        self.assertEqual(BOTH,Q(7297543,38400))
        self.assertEqual(triad(BOTH),(190,46,10))
    def test_typo_and_year_swap_still_cannot_make_188(self):
        self.assertEqual(XIAOMAN_DIGITAL-XIAOMAN_CALCULATED,Q(1000))
        corrected=taiyi_days(XIAOMAN_CALCULATED,8)
        self.assertEqual(corrected,Q("189.941875"))
        self.assertEqual(triad(corrected),(189,45,9))
        qing_mean=taiyi_days(XIAOMAN_CALCULATED,8,Y_QING,True)
        self.assertEqual(qing_mean,Q(7297543,38400)) # official 10-term mean; overrides digital term
        self.assertEqual(triad(qing_mean),(190,46,10))
        # If the +1000 fen transcription correction is retained while adjusting
        # BOTH year and its mean-term amount, preserve the correction explicitly:
        corrected_official=qing_mean-Q(1000,FEN_PER_DAY)
        self.assertEqual(corrected_official,Q(7293703,38400))
        self.assertEqual(triad(corrected_official),(189,45,9))
    def test_no_go_bound_in_fixed_eight_days_model(self):
        needed=lower_correction_needed_for_188()
        allowed=(XIAOMAN_DIGITAL-XIAOMAN_CALCULATED)/FEN_PER_DAY + (
            5+Q(10,24))*(Y_TAIYI-Y_QING)
        self.assertEqual(needed,Q("1.041875"))
        self.assertLess(allowed,Q("0.102"))
        self.assertGreater(needed,10*allowed)
    def test_civil_day_control_not_24h_elapsed_clock(self):
        day_of_xiaoman=date(1688,5,20)
        xinwei=date(1688,5,28)
        self.assertEqual((xinwei-day_of_xiaoman).days,8)
        self.assertEqual((xinwei-day_of_xiaoman).days-1,7)
        # Calendar chronology does not identify source's inclusive boundaries,
        # nor verify the official 1688 precise term time.
    def test_types_reject_mixing_calendar_quantities(self):
        with self.assertRaises(TypeError):taiyi_days(1522843.75,8)
        with self.assertRaises(TypeError):taiyi_days(XIAOMAN_DIGITAL,8,365.2421875)
if __name__=="__main__":
    unittest.main(verbosity=2)
