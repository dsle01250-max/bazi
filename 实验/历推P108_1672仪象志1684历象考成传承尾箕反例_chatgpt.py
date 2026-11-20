#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P108: audit ecliptic mansion lineage, 1672->1684 precession, and 20' counterexample.

The direct 1684 figures are quotations in Qing compilations; independently
inspected original printed glyphs and identified Western stars are still OPEN.
Never treat OCR of 1-based/0-based houses or of equatorial columns as ecliptic.
"""
import unittest
from fractions import Fraction

NAMES="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 参 觜 井 鬼 柳 星 张 翼 轸".split()
WIDTHS="10:35 10:40 17:54 4:46 7:33 15:36 9:20 23:51 7:41 11:39 9:59 20:07 15:41 13:16 11:29 13:00 13:01 8:29 13:58 1:21 11:33 30:25 5:30 16:06 8:23 18:04 17:00 13:03".split()
CIRCLE=360*60

def to_min(s):
    a,b=map(int,s.split(":"))
    if a<0 or not 0<=b<60: raise ValueError(s)
    return a*60+b

WIDTH=dict(zip(NAMES,map(to_min,WIDTHS)))
# P108 only identifies 4 additional machine table entries that were absent in P106.
# 房、心 extracted from original NLC PDF machine renderer, not verified at glyph level.
# 尾、箕 ALSO independently attested as copied excerpts (same old catalogue lineage)
# in 《日下舊聞考》卷1 and 《欽定盛京通志》卷22.
CAT1684={
 "斗":(0,"5:50","TEXTUAL_ANCHOR"),  # confirmed in Qing table's use instructions
 "房":(10,"28:31","NLC_PDF_MACHINE_UNVERIFIED"),
 "心":(11,"3:21","NLC_PDF_MACHINE_UNVERIFIED"),
 "尾":(11,"10:54","QING_QUOTED_CATALOGUE_NOT_ORIGINAL_GLYPH"),
 "箕":(11,"26:50","QING_QUOTED_CATALOGUE_NOT_ORIGINAL_GLYPH"),
}
# Ancient 1628 widths are historical parameters, not modern sky observations.
# The first star Dou is fitted once. All other 28 starts must be out-of-fit.
def model_min(name,anchor=to_min("5:50")):
    if name not in NAMES: raise ValueError(name)
    j=NAMES.index("斗"); k=NAMES.index(name)
    return (anchor+sum(WIDTH[NAMES[(j+i)%28]] for i in range((k-j)%28)))%CIRCLE

def observed_min(name):
    house,pair,_=CAT1684[name]
    degree=to_min(pair)
    if not 0<=house<12 or not 0<=degree<1800: raise ValueError("invalid house")
    return house*1800+degree

def delta(name):
    return observed_min(name)-model_min(name)

def offset_for_year(start,end,seconds_per_year=51):
    if end<start: raise ValueError("reverse years")
    return (end-start)*seconds_per_year

def precess_interval_1672_from_1684_dou():
    # print was minute-quantized, not a measured second-level position.
    # If floor-minute, actual 1684 within [350'*60,351'*60) arcseconds.
    printed_1684 = observed_min("斗")*60
    delta_seconds=offset_for_year(1672,1684)
    return (printed_1684-delta_seconds,
            printed_1684+60-delta_seconds) # upper exclusive

def issue_gate():
    return {"1684_source":"DIRECT_TEXT_SAYS_FROM_1672_YIXIANGZHI_PLUS_PRECESSION",
            "1628_to_1672":"SECONDARY_SCHOLARSHIP_CHAIN_NEEDS_PRIMARY_PAIRWISE_TEST",
            "1684_tail_ji_difference":"20_ARCMIN_DISCORDANCE_TO_CHECK_ORIGINAL_GLYPHS",
            "western_star_ids":"UNKNOWN",
            "independent_1684_observations":0,
            "natal_degree_reconstruction":"NOT_E3"}

class AuditTests(unittest.TestCase):
    def test_names(self): self.assertEqual(len(NAMES),28)
    def test_width_count(self): self.assertEqual(len(WIDTH),28)
    def test_width_cycle(self): self.assertEqual(sum(WIDTH.values()),CIRCLE)
    def test_dou_fitted(self): self.assertEqual(delta("斗"),0)
    def test_fang_pred(self): self.assertEqual(model_min("房")%1800,to_min("28:35"))
    def test_fang_diff(self): self.assertEqual(delta("房"),-4)
    def test_xin_pred(self): self.assertEqual(model_min("心")%1800,to_min("3:21"))
    def test_xin_diff(self): self.assertEqual(delta("心"),0)
    def test_wei_pred(self): self.assertEqual(model_min("尾")%1800,to_min("10:54"))
    def test_wei_diff(self): self.assertEqual(delta("尾"),0)
    def test_ji_pred(self): self.assertEqual(model_min("箕")%1800,to_min("26:30"))
    def test_ji_diff(self): self.assertEqual(delta("箕"),20)
    def test_ancient_tail_width(self): self.assertEqual(WIDTH["尾"],to_min("15:36"))
    def test_1684_derived_tail_width(self):
        self.assertEqual(observed_min("箕")-observed_min("尾"),to_min("15:56"))
    def test_twenty_arcmin_mismatch(self):
        self.assertEqual(observed_min("箕")-observed_min("尾")-WIDTH["尾"],20)
    def test_precession_year_span(self): self.assertEqual(offset_for_year(1672,1684),612)
    def test_precession_to_arcmin_seconds(self): self.assertEqual(divmod(612,60),(10,12))
    def test_1628_to_1684_precession(self): self.assertEqual(offset_for_year(1628,1684),2856)
    def test_1672_interval_12sec_relative(self): self.assertEqual(precess_interval_1672_from_1684_dou(),(5*3600+39*60+48,5*3600+40*60+48))
    def test_1672_is_not_exact(self): self.assertEqual(precess_interval_1672_from_1684_dou()[1]-precess_interval_1672_from_1684_dou()[0],60)
    def test_1684_from_1628_36sec(self):
        self.assertEqual((to_min("5:03")*60+2856)-(to_min("5:50")*60),36)
    def test_1628_model_1672_dou(self):
        self.assertEqual(to_min("5:03")*60+offset_for_year(1628,1672),5*3600+40*60+24)
    def test_1628_1672_in_interval(self):
        x=to_min("5:03")*60+offset_for_year(1628,1672)
        low,high=precess_interval_1672_from_1684_dou()
        self.assertTrue(low<=x<high)
    def test_machine_no_ecliptic_di(self): self.assertNotIn("氐",CAT1684)
    def test_no_claim_independent(self): self.assertEqual(issue_gate()["independent_1684_observations"],0)
    def test_failure_open(self): self.assertEqual(issue_gate()["natal_degree_reconstruction"],"NOT_E3")
    def test_bad_minute(self):
        with self.assertRaises(ValueError): to_min("1:60")
    def test_bad_name(self):
        with self.assertRaises(ValueError): model_min("不存在")
    def test_reverse_year(self):
        with self.assertRaises(ValueError): offset_for_year(1684,1672)
    def test_ji_source_status(self): self.assertIn("NOT_ORIGINAL",CAT1684["箕"][2])
    def test_future_1672_attribution(self): self.assertTrue("1672" in issue_gate()["1684_source"])
if __name__=="__main__":
    unittest.main(verbosity=1)
