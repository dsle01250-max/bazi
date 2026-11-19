#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P98: preserve 1599 solar clock, season anchors, and source independence.

Independent civil-date checks: printed 1599 欽天監 大統曆 (lunar calendar,
not a daily planet ephemeris); 程道生 遁甲演義 八月初四庚辰丑時秋分.
Xing Yunlu 古今律歷考卷43 is ONE author/source family even where it quotes
the official 大統 model. No historical chart E3 or true zodiac boundary test.

Links:
https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999031452-149483_大明萬曆二十七年歲次己亥大統曆.pdf
https://www.shidianguji.com/book/SK1520/chapter/1laz2g892a5gm
https://libokang.com/en/classics/qimen/an-exposition-of-dun-jia/
"""
from decimal import Decimal, getcontext
from dataclasses import dataclass, asdict
import json
import unittest

getcontext().prec = 34
D = Decimal
GAN = "甲乙丙丁戊己庚辛壬癸"
ZHI = "子丑寅卯辰巳午未申酉戌亥"
SHOUSHI = "XING_1599_SHOUSHI_RECONSTRUCTION"
DATONG_QUOTED = "XING_1599_QUOTED_DATONG"
OFFICIAL_CIVIL = "MING_1599_OFFICIAL_CIVIL_ALMANAC"
DUNJIA = "DUNJIA_YANYI_1599_EQUINOX"

# Each four-season phase is a sexagenary *day count + fractional day*.
# First vector: vol43 授時-derived analysis; second: vol43 以大統推.
# Not two independent ancient manuscript witnesses.
SEASON_PHASE = {
    SHOUSHI: {"winter": "42.079600", "spring": "10.988750",
              "summer": "44.700700", "autumn": "18.412650"},
    DATONG_QUOTED: {"winter": "42.175000", "spring": "11.084225",
                    "summer": "44.796250", "autumn": "18.508225"},
}
# 大統 section ALSO records a distinct 秋分日辰, not to be confused with 秋正.
DATONG_QIUFEN_PHASE = D("16.106875")
# These are Xing's quotations of rival's numerical model, NOT official raw scans.
RIVAL_MIDNIGHT_ZHEN_DU = D("9.289665")
RIVAL_SOLAR_SPEED_DU_PER_DAY = D("1.00634")
RIVAL_PRINTED_EVENT = "秋正後九日辛卯酉正三刻入辰宮"
XING_BOUNDARY_ZHEN_DU = D("10.0599")
XING_MIDNIGHT_ZHEN_DU = D("9.41244979")
XING_SPEED_DU_PER_DAY = D("1.006979")

@dataclass(frozen=True)
class Witness:
    id: str
    family: str
    supports: str
    does_not_support: str

WITNESSES = (
    Witness("1599_annual_almanac_scan", OFFICIAL_CIVIL,
            "printed 1599 lunar civil calendar, 八月大 and 秋分; exact small day text needs higher-res collation",
            "does not provide independently verified 轸9.289665, 1.00634, or 酉正三刻 solar ingress"),
    Witness("Dunjia_Yanyi_1599_example", DUNJIA,
            "八月初四庚辰日丑時秋分 as a distinct almanac-use textual witness",
            "not a separate true-sky observation or daily solar zodiac ephemeris"),
    Witness("Xing_vol43_Shoushi", "XING_AUTHOR",
            "author model: 壬辰申初一刻, 轸9.41244979; solar ingress calculations",
            "not a blind historical natal chart"),
    Witness("Xing_vol43_Datong", "XING_AUTHOR",
            "author quote of rival: 辛卯酉正三刻, 轸9.289665; 1.00634 per day",
            "not an original independent 大統 daily ephemeris"),
    Witness("Xing_vol65", "XING_AUTHOR",
            "same author's natal example: 巳将→寅 or 辰将→丑",
            "not independent of vol43"),
)

def ganzhi(i):
    return GAN[i % 10] + ZHI[i % 12]

def jdn(y, m, day, calendar="gregorian"):
    """Integer civil Julian Day Number, not an absolute ancient UT epoch."""
    if calendar not in ("gregorian", "julian"):
        raise ValueError("calendar must be explicit")
    a = (14-m)//12
    yy, mm = y+4800-a, m+12*a-3
    base = day + (153*mm+2)//5 + 365*yy + yy//4
    return base - yy//100 + yy//400 - 32045 if calendar == "gregorian" else base - 32083

def civil_ganzhi(y, m, day, calendar="gregorian"):
    return ganzhi((jdn(y,m,day,calendar)+49)%60)

def autumn_clock_diff():
    out={}
    for season in ("winter","spring","summer","autumn"):
        out[season]=str(D(SEASON_PHASE[DATONG_QUOTED][season])-
                        D(SEASON_PHASE[SHOUSHI][season]))
    return {"datong_minus_shoushi_days":out,
            "datong_qiufen_to_datong_autumn_zheng_days":
                str(D(SEASON_PHASE[DATONG_QUOTED]["autumn"])-DATONG_QIUFEN_PHASE),
            "status":"TWO_DIFFERENT_ANCHORS_NOT_INTERCHANGEABLE"}

def anchor_day(label, offset):
    """Only a named source anchor is legal."""
    names={
        "DATONG_QUOTED_QIUFEN":16,
        "DATONG_QUOTED_AUTUMN_ZHENG":18,
        "XING_SHOUSHI_AUTUMN_ZHENG":18,
    }
    if label not in names:
        return {"status":"UNKNOWN_ANCHOR", "day":None}
    i=(names[label]+offset)%60
    return {"status":"CONDITIONAL_SOURCE_ANCHOR",
            "anchor":label,"offset_days":offset,"index":i,"day":ganzhi(i)}

def ingress_from_own_frame(frame):
    """Closed by default. Cannot plug another frame's boundary into Datong."""
    if frame==SHOUSHI:
        return {"status":"IN_BOOK_XING_ONLY",
                "ke":str(D(100)*(XING_BOUNDARY_ZHEN_DU-XING_MIDNIGHT_ZHEN_DU)/XING_SPEED_DU_PER_DAY),
                "event":"壬辰申初一刻入辰宮"}
    if frame==DATONG_QUOTED:
        return {"status":"MISSING_RIVAL_BOUNDARY_IN_INDEPENDENT_PRIMARY",
                "ke":None,"printed_event":RIVAL_PRINTED_EVENT,
                "quoted_midnight_zhendu":str(RIVAL_MIDNIGHT_ZHEN_DU),
                "quoted_speed":str(RIVAL_SOLAR_SPEED_DU_PER_DAY)}
    return {"status":"FRAME_NOT_FOUND","ke":None}

def cross_frame_diagnostic(allow_mixed_frame=False):
    """Counterfactual only: DO NOT turn this into a historical result."""
    if not allow_mixed_frame:
        return {"status":"MIXED_FRAME_BLOCKED","ke":None}
    t=D(100)*(XING_BOUNDARY_ZHEN_DU-RIVAL_MIDNIGHT_ZHEN_DU)/RIVAL_SOLAR_SPEED_DU_PER_DAY
    return {"status":"MIXED_FRAME_COUNTERFACTUAL_NOT_HISTORICAL",
            "ke":str(t),
            "warning":"an assumed shared boundary, no independent Datong 宫界"}

def evidence_gate():
    return {
      "equinox_day_independent_textual_check":"E2_DISTINCT_TEXTUAL_SOURCE_WITH_SHARED_CALENDAR_POSSIBLE",
      "official_annual_almanac_exists":True,
      "official_1599_daily_solar_lodge_ephemeris_seen":False,
      "independent_solar_ingress_accuracy":"BLOCKED_E3",
      "independent_natal_chart":"BLOCKED_E3",
      "source_families":sorted(set(w.family for w in WITNESSES)),
    }

class P98Tests(unittest.TestCase):
    def test_explicit_two_anchors(self):
        self.assertEqual(anchor_day("DATONG_QUOTED_QIUFEN",10)["day"],"庚寅")
        self.assertEqual(anchor_day("XING_SHOUSHI_AUTUMN_ZHENG",10)["day"],"壬辰")
        self.assertEqual(anchor_day("DATONG_QUOTED_AUTUMN_ZHENG",9)["day"],"辛卯")
    def test_separation_240135_days(self):
        self.assertEqual(D(autumn_clock_diff()["datong_qiufen_to_datong_autumn_zheng_days"]),D("2.401350"))
    def test_four_season_differences(self):
        got=autumn_clock_diff()["datong_minus_shoushi_days"]
        self.assertEqual([got[k] for k in ("winter","spring","summer","autumn")],
                         ["0.095400","0.095475","0.095550","0.095575"])
    def test_ganzhi_and_gregorian_dates(self):
        self.assertEqual([civil_ganzhi(1599,9,22),civil_ganzhi(1599,9,24),
                          civil_ganzhi(1599,10,3),civil_ganzhi(1599,10,4)],
                         ["庚辰","壬午","辛卯","壬辰"])
    def test_julian_vs_gregorian_date_control(self):
        self.assertEqual(jdn(1599,10,4,"julian")-jdn(1599,10,4,"gregorian"),10)
        self.assertNotEqual(civil_ganzhi(1599,10,4,"julian"),"壬辰")
    def test_lunar_equinox_to_xing_day_offset(self):
        self.assertEqual((18+10)-(16),12)
    def test_in_book_shoushi_ingress(self):
        t=D(ingress_from_own_frame(SHOUSHI)["ke"])
        self.assertLess(abs(t-D("64.2962")),D("0.0001"))
    def test_rival_ingress_needs_own_boundary(self):
        x=ingress_from_own_frame(DATONG_QUOTED)
        self.assertIsNone(x["ke"])
        self.assertIn("辛卯",x["printed_event"])
    def test_mixed_frame_block(self):
        self.assertEqual(cross_frame_diagnostic()["status"],"MIXED_FRAME_BLOCKED")
        self.assertIn("COUNTERFACTUAL",cross_frame_diagnostic(True)["status"])
    def test_independence_gate(self):
        self.assertEqual(evidence_gate()["independent_solar_ingress_accuracy"],"BLOCKED_E3")
        self.assertEqual(len(set(w.family for w in WITNESSES)),3)
    def test_invalid_anchor(self):
        self.assertEqual(anchor_day("AUTUMN_EQUINOX_WITHOUT_SOURCE",10)["status"],"UNKNOWN_ANCHOR")
    def test_no_natal_prediction(self):
        self.assertEqual(evidence_gate()["independent_natal_chart"],"BLOCKED_E3")

if __name__=="__main__":
    import sys
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        print(json.dumps({"anchors":{x:anchor_day(x,10) for x in (
            "DATONG_QUOTED_QIUFEN","DATONG_QUOTED_AUTUMN_ZHENG",
            "XING_SHOUSHI_AUTUMN_ZHENG")},
            "seasons":autumn_clock_diff(),"xiang":ingress_from_own_frame(SHOUSHI),
            "rival":ingress_from_own_frame(DATONG_QUOTED),
            "gate":evidence_gate(),
            "witnesses":[asdict(w) for w in WITNESSES]},
            ensure_ascii=False,indent=2))
