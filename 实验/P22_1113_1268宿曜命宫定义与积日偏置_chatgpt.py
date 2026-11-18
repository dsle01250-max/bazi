#!/usr/bin/env python3
"""P22: 1113/1268日本宿曜禄命材料的命宫定义与符天历积日偏置。"""
import json,unittest,swisseph as swe
CASES=[("1113",1113,1,15,165428),("1268",1268,8,6,222245)]
EPOCHS=[("Futian_rainwater_candidate",660,2,18),("record_year_newyear_candidate",660,2,11)]
def jd(y,m,d): return swe.julday(y,m,d,0)
def calc():
    out={}
    for name,y,m,d,n in CASES:
        out[name]={}
        for en,ey,em,ed in EPOCHS:
            delta=jd(y,m,d)-jd(ey,em,ed)
            out[name][en]={"modern_elapsed_days":delta,"record_minus_elapsed":n-delta,
                           "mod7":(n-delta)%7,"mod28":(n-delta)%28}
    return out
class T(unittest.TestCase):
    def test_both_plus7_from_rainwater_epoch(self):
        x=calc()
        self.assertEqual(x["1113"]["Futian_rainwater_candidate"]["record_minus_elapsed"],7)
        self.assertEqual(x["1268"]["Futian_rainwater_candidate"]["record_minus_elapsed"],7)
    def test_both_exact_from_660_02_11_candidate(self):
        x=calc()
        self.assertEqual(x["1113"]["record_year_newyear_candidate"]["record_minus_elapsed"],0)
        self.assertEqual(x["1268"]["record_year_newyear_candidate"]["record_minus_elapsed"],0)
if __name__=="__main__":
    s={"experiment":"P22","date":"2026-11-18","evidence_level":"E2 source convergence + E1 arithmetic",
       "accumulated_day_arithmetic":calc(),
       "interpretation":{"key":"1113/1268 are Futian-li based Sukuyodo horoscopes, not direct BaZi命宫 specimens.",
                         "seven_epoch":"P.4071 scholarship explicitly finds its 命宫日 concept different from a Western ascendant and linked to the Seven-Epoch day-count system.",
                         "month_anchor":"Futian li is described as beginning its solar month/year system at Yushui (雨水).",
                         "offset":"Both Japanese accumulated-day figures are exactly 7 days above a simple elapsed-day count from 660-02-18, while both exactly match a 660-02-11 candidate epoch. This is a reproducible epoch-label discrepancy candidate, not yet an explanation."}}
    print(json.dumps(s,ensure_ascii=False,indent=2)); unittest.main(argv=["p22"],exit=False)
