#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P153: three-family natal placement engine with typed incompatible inputs.
Only the branching synthetic/conditional E1 experiment is implemented.
Run: python3 实验/历推P153_三安命算子_月界时界宿宫强类型门禁_chatgpt.py
No prediction, no actual 1583 Ming Da-tong calendar reconstruction.
"""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, date, timedelta, timezone
from enum import Enum
import unittest

ZHI = "子丑寅卯辰巳午未申酉戌亥"
MOD = 12
UTC = timezone.utc
LMT120 = timezone(timedelta(hours=8))  # mathematical local MEAN solar at longitude 120E
EVENT = "M1583_LEAP2_LAST_DAY_18_LMT120"

class EvidenceMissing(ValueError): pass

class BaziBasis(str, Enum):
    LUNAR_LITERAL = "LUNAR_LITERAL_CANDIDATE"
    LEAP_NEXT = "LUNAR_LEAP_NEXT_CANDIDATE"
    MODERN_JIE = "MODERN_TRUE_SOLAR_JIE_RETROSPECTIVE"
    MODERN_ZHONGQI = "MODERN_TRUE_SOLAR_ZHONGQI_RETROSPECTIVE"
    MING_DAITONG = "HISTORICAL_MING_DAITONG_OFFICIAL_UNOBSERVED"

class ZiweiRule(str, Enum):
    NEXT = "NATAL_LEAP_AS_NEXT_MONTH_ELECTRONIC_TEXT"
    SAME = "NATAL_LEAP_AS_SAME_MONTH_HYPOTHESIS"
    HALF = "NATAL_LEAP_HALF_MONTH_MODERN_COMPETITOR"

@dataclass(frozen=True)
class HourInput:
    branch: str
    event_id: str
    clock: str
    local_hour: int | None = None
    def __post_init__(self):
        if self.branch not in ZHI or not self.event_id or not self.clock:
            raise ValueError("hour branch, clock contract and event identity required")
        if self.clock == "LMT_120E_2H":
            if self.local_hour is None or not (0 <= self.local_hour <= 23):
                raise ValueError("local hour needed for LMT 120E")
            if ZHI[((self.local_hour+1)//2)%12] != self.branch:
                raise ValueError("clock hour inconsistent with claimed double-hour branch")

@dataclass(frozen=True)
class BaziMonth:
    index: int
    basis: BaziBasis
    witness: str
    def __post_init__(self):
        if type(self.index) is not int or not 1 <= self.index <= 12 or not isinstance(self.basis, BaziBasis):
            raise ValueError("invalid bazi month")
        if not self.witness:
            raise ValueError("source provenance required")
        if self.basis == BaziBasis.MING_DAITONG:
            raise EvidenceMissing("1583 MING_DAITONG_ORIGINAL_TERM_UNOBSERVED")

@dataclass(frozen=True)
class ZiweiMonth:
    index: int
    nominal_lunar_month: int
    is_leap: bool
    rule: ZiweiRule
    witness: str
    def __post_init__(self):
        if not all(type(x) is int and 1 <= x <= 12 for x in (self.index,self.nominal_lunar_month)):
            raise ValueError("invalid lunar month")
        if not isinstance(self.rule,ZiweiRule) or not self.witness:
            raise ValueError("ziwei rule and source required")

@dataclass(frozen=True)
class SolarHouse:
    branch: str
    frame: str
    source_status: str
    exact_degree: float | None
    def __post_init__(self):
        if self.branch not in ZHI or not self.frame or not self.source_status:
            raise ValueError("source-frame house required")
        if self.source_status == "HISTORICAL_ORIGINAL_MEASURED" and self.exact_degree is None:
            raise EvidenceMissing("HISTORICAL_SUN_DEGREE_UNOBSERVED")

def leap_month_ziwei(nominal:int, day:int, rule:ZiweiRule) -> ZiweiMonth:
    if not 1 <= nominal <= 12 or not 1 <= day <= 30:
        raise ValueError("lunar month/day out of range")
    if rule == ZiweiRule.NEXT: idx = nominal % 12 + 1
    elif rule == ZiweiRule.SAME: idx = nominal
    elif rule == ZiweiRule.HALF: idx = nominal if day <= 15 else nominal % 12 + 1
    else: raise ValueError("unsupported natal leap rule")
    return ZiweiMonth(idx, nominal, True, rule, "SDZJ0170_TEXT_OR_LATER_COMPETITOR")

def bazi_ming(month:BaziMonth, hour:HourInput)->str:
    if not isinstance(month,BaziMonth) or not isinstance(hour,HourInput):
        raise TypeError("BaziMonth and HourInput required; not ZiweiMonth")
    return ZHI[(4-month.index-ZHI.index(hour.branch))%MOD]

def ziwei_ming_shen(month:ZiweiMonth, hour:HourInput)->tuple[str,str]:
    if not isinstance(month,ZiweiMonth) or not isinstance(hour,HourInput):
        raise TypeError("ZiweiMonth and HourInput required; not BaziMonth")
    m,h=month.index,ZHI.index(hour.branch)
    return ZHI[(m+1-h)%MOD], ZHI[(m+1+h)%MOD]

def solar_ming(house:SolarHouse, hour:HourInput)->str:
    if not isinstance(house,SolarHouse) or not isinstance(hour,HourInput):
        raise TypeError("SolarHouse and HourInput required; no implicit BaziMonth->sun conversion")
    return ZHI[(ZHI.index(house.branch)+3-ZHI.index(hour.branch))%MOD]

def solar_ming_degree(house:SolarHouse, hour:HourInput)->float:
    if not isinstance(house,SolarHouse) or not isinstance(hour,HourInput):
        raise TypeError("wrong input type")
    raise EvidenceMissing("BAIZHONG_JING_TABLE_DEGREE_AND_COORDINATE_UNOBSERVED")

def assure_same_event_clock(a:HourInput,b:HourInput)->None:
    if a.event_id!=b.event_id or a.clock!=b.clock:
        raise ValueError("cannot compare outputs while silently changing event or clock basis")

# Only this narrow, historically anchored date scenario is implemented.
# The crossing times are frozen modern Moshier retrospective results from P145,
# not original Ming Da-tong pingqi, not a complete Gregorian->Ming calendar.
LEAP2_START=date(1583,3,24)
LEAP2_END=date(1583,4,21)
QINGMING_UTC=datetime(1583,4,5,11,16,0,tzinfo=UTC)
GUYU_UTC=datetime(1583,4,20,19,56,56,tzinfo=UTC)

def modern_1583_month(moment:datetime, basis:BaziBasis)->BaziMonth:
    if moment.tzinfo is None:
        raise ValueError("must supply timezone-aware instant")
    local=moment.astimezone(LMT120)
    if not LEAP2_START<=local.date()<=LEAP2_END:
        raise ValueError("only one declared 1583 leap-month window supported")
    utc=moment.astimezone(UTC)
    if basis==BaziBasis.MODERN_JIE:
        return BaziMonth(3 if utc>=QINGMING_UTC else 2,basis,"P143_RETROSPECTIVE_LAMBDA15")
    if basis==BaziBasis.MODERN_ZHONGQI:
        return BaziMonth(4 if utc>=GUYU_UTC else 3,basis,"P145_RETROSPECTIVE_LAMBDA30")
    raise ValueError("requires an explicit MODERN_JIE or MODERN_ZHONGQI selector")

def monthly_candidates_at_1583_late_leap()->tuple[BaziMonth,...]:
    instant=datetime(1583,4,21,18,0,tzinfo=LMT120)
    return (
        BaziMonth(2,BaziBasis.LUNAR_LITERAL,"P136_LUNAR_LEAP_2_LITERAL"),
        BaziMonth(3,BaziBasis.LEAP_NEXT,"HYPOTHETICAL_BAZI_LEAP_NEXT_NOT_ATTESTED"),
        modern_1583_month(instant,BaziBasis.MODERN_JIE),
        modern_1583_month(instant,BaziBasis.MODERN_ZHONGQI),
    )

def mirror_residue(bazi:str, shen:str)->int:
    return (ZHI.index(bazi)+ZHI.index(shen)-5)%MOD

class P153Tests(unittest.TestCase):
    def setUp(self):
        self.h=HourInput("酉",EVENT,"LMT_120E_2H",18)
        self.z=leap_month_ziwei(2,29,ZiweiRule.NEXT)
    def test_input_class_and_provenance_refusal(self):
        with self.assertRaises(TypeError): bazi_ming(self.z,self.h)
        with self.assertRaises(TypeError): ziwei_ming_shen(monthly_candidates_at_1583_late_leap()[0],self.h)
        with self.assertRaises(TypeError): solar_ming(self.z,self.h)
        with self.assertRaises(EvidenceMissing):
            BaziMonth(3,BaziBasis.MING_DAITONG,"hypothetical estimate")
    def test_time_branch_validation(self):
        with self.assertRaises(ValueError):HourInput("酉",EVENT,"LMT_120E_2H",12)
        with self.assertRaises(ValueError):assure_same_event_clock(self.h,HourInput("酉",EVENT,"UNSPECIFIED_TEXTUAL_HOUR"))
        assure_same_event_clock(self.h,self.h)
    def test_correct_frozen_instant_and_solar_boundary(self):
        instant=datetime(1583,4,21,18,0,tzinfo=LMT120)
        self.assertEqual(instant.astimezone(UTC),datetime(1583,4,21,10,0,tzinfo=UTC))
        self.assertGreater(instant.astimezone(UTC),GUYU_UTC)
        self.assertEqual([m.index for m in monthly_candidates_at_1583_late_leap()],[2,3,3,4])
        self.assertEqual(modern_1583_month(datetime(1583,4,20,18,tzinfo=LMT120),BaziBasis.MODERN_ZHONGQI).index,3)
        with self.assertRaises(ValueError):modern_1583_month(datetime(1583,4,21,10),BaziBasis.MODERN_JIE)
    def test_1583_four_bazi_selectors_vs_ziwei(self):
        m,s=ziwei_ming_shen(self.z,self.h)
        self.assertEqual((m,s),("未","丑"))
        b=[bazi_ming(x,self.h) for x in monthly_candidates_at_1583_late_leap()]
        self.assertEqual(b,["巳","辰","辰","卯"])
        self.assertEqual([mirror_residue(x,s) for x in b],[1,0,0,11])
    def test_solar_house_not_derived_from_calendar(self):
        self.assertEqual(solar_ming(SolarHouse("戌","UNSPECIFIED_TRADITION","SYNTHETIC",None),self.h),"辰")
        self.assertEqual(solar_ming(SolarHouse("酉","UNSPECIFIED_TRADITION","SYNTHETIC",None),self.h),"卯")
        with self.assertRaises(EvidenceMissing):solar_ming_degree(SolarHouse("酉","UNKNOWN","SYNTHETIC",None),self.h)
        with self.assertRaises(EvidenceMissing):SolarHouse("酉","UNKNOWN","HISTORICAL_ORIGINAL_MEASURED",None)
    def test_same_input_parity_exclusion_entire_grid(self):
        for m in range(1,13):
            for h in ZHI:
                hour=HourInput(h,"SYMBOLIC_GRID","NOMINAL_TEXTUAL_HOUR")
                b=bazi_ming(BaziMonth(m,BaziBasis.LUNAR_LITERAL,"GRID"),hour)
                z,s=ziwei_ming_shen(ZiweiMonth(m,m,False,ZiweiRule.SAME,"GRID"),hour)
                self.assertNotEqual(b,z)
                self.assertNotEqual(b,s)
                self.assertEqual(mirror_residue(b,s),0)
                self.assertEqual((ZHI.index(b)-ZHI.index(z))%2,1)
                self.assertEqual((ZHI.index(b)-ZHI.index(s))%2,1)
    def test_solar_symbolic_alignment_is_conditional_only(self):
        for m in range(1,13):
            for h in ZHI:
                hour=HourInput(h,"GRID","NOMINAL_TEXTUAL_HOUR")
                s=ZHI[(1-m)%MOD]
                b=bazi_ming(BaziMonth(m,BaziBasis.LUNAR_LITERAL,"SYNTHETIC_GRID"),hour)
                u=solar_ming(SolarHouse(s,"SYMBOLIC_MAPPING_ONLY","SYNTHETIC",None),hour)
                self.assertEqual(b,u)
    def test_ziwei_leap_same_and_half_are_rival_hypotheses(self):
        self.assertEqual(leap_month_ziwei(2,10,ZiweiRule.HALF).index,2)
        self.assertEqual(leap_month_ziwei(2,29,ZiweiRule.HALF).index,3)
        self.assertEqual(leap_month_ziwei(2,10,ZiweiRule.NEXT).index,3)
        self.assertEqual(leap_month_ziwei(2,29,ZiweiRule.SAME).index,2)
    def test_ziwei_ming_and_shen_coincide_only_zi_wu(self):
        same=[]
        for h in ZHI:
            hour=HourInput(h,"GRID","NOMINAL")
            z,s=ziwei_ming_shen(ZiweiMonth(3,3,False,ZiweiRule.SAME,"GRID"),hour)
            if z==s:same.append(h)
        self.assertEqual(same,["子","午"])
    def test_perturbation_signatures_exhaustive_144(self):
        # Two orthogonal interventions: hold all other typed inputs fixed.
        # An hourly one-branch advance and a one-month advance have
        # different signed responses, a falsifiable functional fingerprint.
        for m in range(1,13):
            for hi in range(12):
                h=HourInput(ZHI[hi],"PERTURBATION","NOMINAL_BRANCH")
                h2=HourInput(ZHI[(hi+1)%12],"PERTURBATION","NOMINAL_BRANCH")
                bm=BaziMonth(m,BaziBasis.LUNAR_LITERAL,"SYNTHETIC_ONLY")
                bm2=BaziMonth(m%12+1,BaziBasis.LUNAR_LITERAL,"SYNTHETIC_ONLY")
                zm=ZiweiMonth(m,m,False,ZiweiRule.SAME,"SYNTHETIC_ONLY")
                zm2=ZiweiMonth(m%12+1,m%12+1,False,ZiweiRule.SAME,"SYNTHETIC_ONLY")
                def delta(x,y):
                    return (ZHI.index(x)-ZHI.index(y))%12
                self.assertEqual(delta(bazi_ming(bm,h2),bazi_ming(bm,h)),11)
                self.assertEqual(delta(bazi_ming(bm2,h),bazi_ming(bm,h)),11)
                z1,s1=ziwei_ming_shen(zm,h)
                z2,s2=ziwei_ming_shen(zm,h2)
                z3,s3=ziwei_ming_shen(zm2,h)
                self.assertEqual(delta(z2,z1),11)
                self.assertEqual(delta(s2,s1),1)
                self.assertEqual(delta(z3,z1),1)
                self.assertEqual(delta(s3,s1),1)
                sr=SolarHouse(ZHI[hi],"UNSPECIFIED_ZODIAC","SYNTHETIC",None)
                sr2=SolarHouse(ZHI[(hi+1)%12],"UNSPECIFIED_ZODIAC","SYNTHETIC",None)
                self.assertEqual(delta(solar_ming(sr,h2),solar_ming(sr,h)),11)
                self.assertEqual(delta(solar_ming(sr2,h),solar_ming(sr,h)),1)
    def test_comparison_refuses_unequal_birth_events(self):
        with self.assertRaises(ValueError):
            assure_same_event_clock(
                self.h,HourInput("酉","OTHER_EVENT","LMT_120E_2H",18))
    def test_minimum_two_date_probes_separate_four_month_selectors(self):
        # Strictly synthetic probe instants, not observed births:
        # Apr 5 18:00 LMT120 is BEFORE modern Qingming at local 19:16.
        # Apr21 18:00 LMT120 is AFTER modern Guyu at local 03:56.
        # These two signatures separate four competing monthly interfaces.
        days=[5,6,21]  # middle day is a Jie-transition positive control
        probes=[datetime(1583,4,d,18,0,tzinfo=LMT120) for d in days]
        m_literal=[2,2,2]
        m_next=[3,3,3]
        m_jie=[modern_1583_month(t,BaziBasis.MODERN_JIE).index for t in probes]
        m_zhongqi=[modern_1583_month(t,BaziBasis.MODERN_ZHONGQI).index for t in probes]
        self.assertEqual(m_jie,[2,3,3])
        self.assertEqual(m_zhongqi,[3,3,4])
        selectors=[m_literal,m_next,m_jie,m_zhongqi]
        hour=HourInput("酉","SYNTHETIC_PROBE","NOMINAL_BRANCH")
        signatures=[
            [bazi_ming(BaziMonth(m,BaziBasis.LUNAR_LITERAL,"SYNTHETIC_SELECTOR"),hour)
             for m in selector] for selector in selectors
        ]
        self.assertEqual(signatures,[
            ["巳","巳","巳"],["辰","辰","辰"],
            ["巳","辰","辰"],["辰","辰","卯"]
        ])
        self.assertEqual(len({(s[0],s[-1]) for s in signatures}),4)
        # One instant cannot have more than 3 distinct branch outcomes here.
        self.assertLess(len({s[0] for s in signatures}),4)
    def test_no_historically_measured_1583_bazi_month(self):
        self.assertNotIn(BaziBasis.MING_DAITONG,[m.basis for m in monthly_candidates_at_1583_late_leap()])
if __name__=="__main__":
    unittest.main(verbosity=2)
    print("E1 typed bridge: no Ming official month or historical solar degree fabricated.")
