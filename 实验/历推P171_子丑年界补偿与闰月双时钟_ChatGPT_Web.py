#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P171: boundary reset compensator + conditional leap-month dual counter.
E1 symbolic reconstruction, NOT evidence of an attested ancient leap-month algorithm.
Python 3: python3 实验/历推P171_子丑年界补偿与闰月双时钟_ChatGPT_Web.py
"""
import unittest
from dataclasses import dataclass
STEMS = tuple('寅卯辰巳午未申酉戌亥子丑')
N = 64
def z64(x):
    return x % N  # Z/64Z only; no attestation of naming remainder-zero as 64th gua.
def t_regular(q,m):
    if not 1 <= q <= 64 or not 1 <= m <= 12: raise ValueError("base/month")
    return z64(q+2+m)
def reset_last_two(q,m,delta_annual=0):
    if m not in (11,12):raise ValueError("reset only at 子、丑")
    return z64(q+delta_annual+(m-10))
def boundary_census():
    matches={}
    for delta in range(64):
        n=sum(reset_last_two(q,m,delta)==t_regular(q,m)
              for q in range(1,65) for m in (11,12))
        matches[str(delta)]=n
    return dict(total=64*64*2,full_match_deltas=[d for d,c in matches.items() if c==128],
                no_match_deltas=[d for d,c in matches.items() if c==0],
                zero_base_matches=matches["0"],one_year_base_matches=matches["1"],
                twelve_base_matches=matches["12"])
@dataclass(frozen=True)
class MonthEvent:
    """Lunisolar label is not identical to solar-jie month-branch.
    Phase index is a COUNTER, not proof of historical month建 assignment."""
    slot:int
    regular_month:int
    is_leap:bool
    lunar_label:str
    solar_branch:str|None=None
def events_with_leap_after(k):
    if not isinstance(k,int) or not 1<=k<=12:raise ValueError("leap placement")
    a=[]
    for m in range(1,13):
        a.append(MonthEvent(len(a)+1,m,False,f"{m}月"))
        if m==k:a.append(MonthEvent(len(a)+1,k,True,f"闰{k}月"))
    return a
def leap_counter(event,policy):
    if policy=="REPEAT_NAMED_MONTH":
        return event.regular_month
    if policy=="ADVANCE_EACH_LUNATION":
        return event.slot
    raise ValueError("policy explicit")
def leap_gua(q,event,policy):
    if not isinstance(q,int) or not 1<=q<=64:raise ValueError("base")
    return z64(q+2+leap_counter(event,policy))
def leap_census():
    by_position={};total=same=0
    for k in range(1,13):
        wrong=0
        for q in range(1,65):
            for e in events_with_leap_after(k):
                total+=1
                eq=(leap_gua(q,e,"REPEAT_NAMED_MONTH")==leap_gua(q,e,"ADVANCE_EACH_LUNATION"))
                same+=eq;wrong+=not eq
        by_position[k]=wrong
    return dict(total=total,same=same,different=total-same,by_leap_position=by_position)
def require_historical_calendar(*,leap_policy=None,year_rollover=None,branch_source=None):
    if leap_policy not in ("REPEAT_NAMED_MONTH","ADVANCE_EACH_LUNATION"):
        raise ValueError("leap policy not witnessed")
    if year_rollover not in ("KEEP_BASE","RESET_WITH_EXPLICIT_DELTA"):
        raise ValueError("year boundary not witnessed")
    if branch_source not in ("CALENDAR_MONTH_NAME","SOLAR_JIE"):
        raise ValueError("month branch source not witnessed")
    return True
class TestP171(unittest.TestCase):
    def test_twelve_base_compensates_reset(self):
        self.assertEqual(boundary_census()["full_match_deltas"],["12"])
    def test_zero_or_plus_one_does_not_compensate(self):
        b=boundary_census()
        self.assertEqual((b["zero_base_matches"],b["one_year_base_matches"],b["twelve_base_matches"]),(0,0,128))
    def test_64x12x13_census(self):
        self.assertEqual(leap_census()["total"],9984)
    def test_leap_half_agree(self):
        x=leap_census()
        self.assertEqual((x["same"],x["different"]),(4992,4992))
    def test_leap_position_formula(self):
        self.assertEqual(leap_census()["by_leap_position"],{k:64*(13-k) for k in range(1,13)})
    def test_june_leap_case(self):
        events=events_with_leap_after(6)
        leap=events[6];july=events[7]
        self.assertEqual((leap.lunar_label,july.lunar_label),("闰6月","7月"))
        self.assertEqual((leap_gua(31,leap,"REPEAT_NAMED_MONTH"),leap_gua(31,leap,"ADVANCE_EACH_LUNATION")),(39,40))
        self.assertEqual((leap_gua(31,july,"REPEAT_NAMED_MONTH"),leap_gua(31,july,"ADVANCE_EACH_LUNATION")),(40,41))
    def test_counters_stay_distinct_types(self):
        e=events_with_leap_after(6)[6]
        self.assertEqual((e.regular_month,e.slot,e.solar_branch),(6,7,None))
        self.assertIsNone(e.solar_branch)
    def test_year_end_example(self):
        self.assertEqual((t_regular(31,11),reset_last_two(31,11,0),reset_last_two(31,11,1),reset_last_two(31,11,12)),(44,32,33,44))
    def test_unknown_historical_rules_throw(self):
        with self.assertRaises(ValueError):require_historical_calendar()
        with self.assertRaises(ValueError):require_historical_calendar(leap_policy="ADVANCE_EACH_LUNATION",year_rollover="KEEP_BASE")
        self.assertTrue(require_historical_calendar(leap_policy="REPEAT_NAMED_MONTH",year_rollover="KEEP_BASE",branch_source="SOLAR_JIE"))
    def test_invalid_range(self):
        with self.assertRaises(ValueError):events_with_leap_after(0)
        with self.assertRaises(ValueError):t_regular(1,13)
        with self.assertRaises(ValueError):leap_counter(events_with_leap_after(1)[0],"AUTO")
if __name__=="__main__":
    import json
    print(json.dumps({"boundary":boundary_census(),"leap":leap_census()},ensure_ascii=False,sort_keys=True))
    unittest.main(verbosity=2)
