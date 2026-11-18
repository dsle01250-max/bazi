#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P38: dual-C12 solar clocks and the canonical rotating-disk operator.

Research-only reconstruction; no fate interpretation.

Canonical received-text ingredients:
- 储泳: annual solar celestial register runs 子,亥,戌... by month;
          daily terrestrial/hour register runs 子,丑,寅...
- 五星捷论/五行精纪: actual Sun palace + birth hour; count to Mao;
          approximation 正月太阳在子、二月在亥、一月一移.
- 命理探原: for Minggong, after the month's zhongqi use the next month.
- 六壬指南: 月将即日宿太阳; put month-general on divination hour,
          distribute forward around twelve earth branches.
- 紫微斗数全书: lunar birth month + hour, reverse for Ming and forward for Shen.

The goal is operator decomposition, not genealogy.
"""
from __future__ import annotations
import json
import unittest

BRANCHES=tuple("子丑寅卯辰巳午未申酉戌亥")
E_MAO=3

def br(x:int)->str:
    return BRANCHES[x%12]

def annual_solar_month_anchor(m:int)->int:
    """储泳/五星捷论 month approximation:
    month1 Zi, month2 Hai, month3 Xu...
    """
    if not 1<=m<=12:
        raise ValueError
    return (1-m)%12

def disk_minus(R:int,H:int,e:int)->int:
    """Place heavenly register R over terrestrial hour H.
    Read the heavenly label over earth position e.
    This is the 六壬 '月将加占时' group action.
    """
    return (R+e-H)%12

def disk_plus(R:int,H:int,e:int)->int:
    """Counter-time conjugate used only as canonical comparison."""
    return (R+e+H)%12

def sanming_received(m:int,h:int)->int:
    return (4-m-h)%12

def tanyuan_anchor(m:int,after_zhongqi:bool)->int:
    """命理探原 Minggong-specific rule:
    before zhongqi use current month; after zhongqi use next month.
    """
    m_eff=((m-1)+(1 if after_zhongqi else 0))%12+1
    return annual_solar_month_anchor(m_eff)

def tanyuan_minggong(m:int,h:int,after_zhongqi:bool)->int:
    return disk_minus(tanyuan_anchor(m,after_zhongqi),h,E_MAO)

def liuren_month_general_nominal(m:int,after_zhongqi:bool)->int:
    """Normalize the received twelve month-general list to nominal month m.

    In month m BEFORE its own zhongqi, the month-general is still the one
    installed after the previous month's zhongqi:
      J_pre = 1-m.
    AFTER current zhongqi:
      J_post = -m.
    Therefore J = 1-m-q where q is 0/1.
    """
    if not 1<=m<=12:
        raise ValueError
    return (1-m-(1 if after_zhongqi else 0))%12

def liuren_sky_on_earth(J:int,h:int,e:int)->int:
    return disk_minus(J,h,e)

def ziwei_ming(m:int,h:int)->int:
    return (m+1-h)%12

def ziwei_shen(m:int,h:int)->int:
    return (m+1+h)%12

def compare_month_anchor(m:int)->int:
    """E1 comparison coordinate only:
    encode Ziwei lunar month number in the same reverse annual C12 orientation.
    This does NOT claim lunar month == actual Sun sector.
    """
    return (1-m)%12

def reflect5(x:int)->int:
    return (5-x)%12

def operator_table():
    return [
      {
        "system":"五星捷论/三命通会命宫",
        "canonical":"D_-(A,H,卯)",
        "anchor":"A = annual solar month approximation 子,亥,戌...",
        "time_sign":-1,
        "earth_readout":"卯",
        "output_transform":"identity",
      },
      {
        "system":"命理探原中气命宫",
        "canonical":"D_-(Q,H,卯)",
        "anchor":"Q = current-month A before zhongqi; next-month A after zhongqi",
        "time_sign":-1,
        "earth_readout":"卯",
        "output_transform":"identity",
      },
      {
        "system":"六壬天盘",
        "canonical":"D_-(J,H,e)",
        "anchor":"J = month-general = 日宿太阳, changed at zhongqi",
        "time_sign":-1,
        "earth_readout":"any earth branch e",
        "output_transform":"identity",
      },
      {
        "system":"紫微身宫",
        "canonical":"reflect5(ZS) = D_-(L,H,卯)",
        "anchor":"L = reverse-oriented comparison encoding of lunar month number",
        "time_sign":-1,
        "earth_readout":"卯 after output reflection",
        "output_transform":"x -> 5-x",
      },
      {
        "system":"紫微命宫",
        "canonical":"reflect5(ZM) = D_+(L,H,卯)",
        "anchor":"L = reverse-oriented comparison encoding of lunar month number",
        "time_sign":+1,
        "earth_readout":"卯 after output reflection",
        "output_transform":"x -> 5-x",
      },
    ]

def summary():
    # A. Wuxing/Sanming is exactly disk readout at Mao.
    raw_hits=sum(
        sanming_received(m,h)==disk_minus(annual_solar_month_anchor(m),h,E_MAO)
        for m in range(1,13) for h in range(12)
    )
    earth_readout_hits={
        br(e):sum(
            sanming_received(m,h)==disk_minus(annual_solar_month_anchor(m),h,e)
            for m in range(1,13) for h in range(12)
        )
        for e in range(12)
    }

    # B. Zhongqi Minggong anchor is exactly Liuren month-general
    # in all 12 months x pre/post zhongqi states.
    anchor_rows=[]
    zhongqi_anchor_hits=0
    zhongqi_output_hits=0
    for m in range(1,13):
        for q in (False,True):
            Q=tanyuan_anchor(m,q)
            J=liuren_month_general_nominal(m,q)
            same=Q==J
            zhongqi_anchor_hits+=same
            out_hits=sum(
                tanyuan_minggong(m,h,q)==liuren_sky_on_earth(J,h,E_MAO)
                for h in range(12)
            )
            zhongqi_output_hits+=out_hits
            anchor_rows.append({
                "month":m,
                "phase":"after_zhongqi" if q else "before_zhongqi",
                "tanyuan_anchor":br(Q),
                "liuren_general":br(J),
                "anchor_equal":same,
                "12_hours_equal":out_hits,
            })

    # C. Ziwei canonicalization.
    ziwei_shen_hits=0
    ziwei_ming_hits=0
    for m in range(1,13):
        L=compare_month_anchor(m)
        for h in range(12):
            ziwei_shen_hits += reflect5(ziwei_shen(m,h))==disk_minus(L,h,E_MAO)
            ziwei_ming_hits += reflect5(ziwei_ming(m,h))==disk_plus(L,h,E_MAO)

    # D. generic residual theorem.
    residual_ok=True
    residual_n=0
    for R1 in range(12):
        for R2 in range(12):
            for h in range(12):
                for e in range(12):
                    residual_n+=1
                    if (disk_minus(R1,h,e)-disk_minus(R2,h,e))%12 != (R1-R2)%12:
                        residual_ok=False

    # E. Liuren received example: Hai general on Wu hour => Hai over Wu,
    # Zi over Wei.
    example={
      "J":"亥","H":"午",
      "sky_over_午":br(liuren_sky_on_earth(11,6,6)),
      "sky_over_未":br(liuren_sky_on_earth(11,6,7)),
      "sky_over_卯":br(liuren_sky_on_earth(11,6,3)),
    }

    return {
      "experiment":"P38",
      "date":"2026-11-18",
      "canonical_operator":{
        "D_minus":"D_-(R,H,e)=R+e-H mod12",
        "meaning":"place heavenly C12 anchor R on terrestrial hour H, then read sky label over earth position e",
        "D_plus":"D_+(R,H,e)=R+e+H mod12",
        "meaning_plus":"counter-time conjugate used to normalize Ziwei Minggong",
      },
      "wuxing_sanming":{
        "identity":"B = D_-(A,H,卯), A=1-m",
        "hits":raw_hits,
        "n":144,
        "earth_readout_hits":earth_readout_hits,
        "unique_zero_shift_readout":"卯",
        "interpretation":"卯 is not post-hoc fitted; only earth-Mao gives the received Minggong formula with zero extra phase.",
      },
      "tanyuan_liuren":{
        "identity":"Q(m,pre/post zhongqi) == J_liuren(m,pre/post zhongqi)",
        "anchor_hits":zhongqi_anchor_hits,
        "anchor_n":24,
        "output_identity":"命理探原中气命宫 == 六壬天盘在地盘卯位的读数",
        "output_hits":zhongqi_output_hits,
        "output_n":288,
        "rows":anchor_rows,
        "critical_interpretation":"The 'after zhongqi use next month' Minggong rule is exactly the register update needed to track the Liuren solar month-general. This is specific to the Minggong rule, not the standard Bazi month-pillar jie boundary.",
      },
      "ziwei":{
        "comparison_register":"L=1-m is an E1 coordinate transform of Ziwei lunar month number, not an assertion that lunar month equals actual Sun sector.",
        "reflected_shen":"5-ZS = D_-(L,H,卯)",
        "reflected_shen_hits":ziwei_shen_hits,
        "reflected_shen_n":144,
        "reflected_ming":"5-ZM = D_+(L,H,卯)",
        "reflected_ming_hits":ziwei_ming_hits,
        "reflected_ming_n":144,
        "interpretation":"After one fixed output reflection, Ziwei Shen is the same -H disk orientation as Bazi/Liuren; Ziwei Ming is its +H time-conjugate. The anchor binding remains different.",
      },
      "residual_theorem":{
        "identity":"D_-(R1,H,e)-D_-(R2,H,e)=R1-R2 mod12",
        "verified":residual_ok,
        "n":residual_n,
        "meaning":"For systems sharing the same rotator and earth readout, all output disagreement is exactly anchor-register disagreement; hour cancels.",
      },
      "liuren_source_example":example,
      "operator_table":operator_table(),
      "historical_model":{
        "supported_operator_level":"annual/heavenly C12 anchor + daily/hour C12 register -> rotating-disk action -> fixed earth readout",
        "strongest_new_bridge":"命理探原 zhongqi-adjusted Minggong and Liuren month-general are the same piecewise annual solar register; at earth Mao their outputs are exactly identical.",
        "module_hypothesis":"This strongly supports treating Minggong as a retained star-calendar/rotating-disk module inside later Bazi literature, rather than deriving it from the four pillars themselves.",
        "genealogy_limit":"operator identity and textual semantics do not by themselves prove a direct Liuren -> Bazi historical transmission chain.",
      },
      "evidence":{
        "E1":"Z12 algebra, 144/144, 24/24 anchor states, 288/288 zhongqi-hour states, generic residual theorem",
        "E2":"储泳, 五行精纪/五星捷论, 命理探原, 六壬指南, 三命通会, 紫微斗数全书 received texts",
        "E4_plus_candidate":"shared Chinese rotating-disk module / functional inheritance",
        "E5":"direct genealogy still open",
      },
      "next":"P39 test historical layering: whether pre-/Song Minggong sources preserve the Liuren-style zhongqi register and whether standard four-pillar jie-month is a later parallel register, using dated texts only."
    }

class T(unittest.TestCase):
    def test_01_sanming_is_mao_readout(self):
        for m in range(1,13):
            for h in range(12):
                self.assertEqual(sanming_received(m,h),disk_minus(annual_solar_month_anchor(m),h,E_MAO))
    def test_02_mao_is_unique_zero_shift_readout(self):
        hits=[]
        for e in range(12):
            n=sum(sanming_received(m,h)==disk_minus(annual_solar_month_anchor(m),h,e)
                  for m in range(1,13) for h in range(12))
            if n==144:
                hits.append(e)
        self.assertEqual(hits,[E_MAO])
    def test_03_tanyuan_anchor_equals_liuren(self):
        for m in range(1,13):
            for q in (False,True):
                self.assertEqual(tanyuan_anchor(m,q),liuren_month_general_nominal(m,q))
    def test_04_tanyuan_minggong_is_liuren_mao_288(self):
        n=0
        for m in range(1,13):
            for q in (False,True):
                J=liuren_month_general_nominal(m,q)
                for h in range(12):
                    n+=1
                    self.assertEqual(tanyuan_minggong(m,h,q),liuren_sky_on_earth(J,h,E_MAO))
        self.assertEqual(n,288)
    def test_05_liuren_example(self):
        self.assertEqual(br(liuren_sky_on_earth(11,6,6)),"亥")
        self.assertEqual(br(liuren_sky_on_earth(11,6,7)),"子")
    def test_06_ziwei_reflected_pair(self):
        for m in range(1,13):
            L=compare_month_anchor(m)
            for h in range(12):
                self.assertEqual(reflect5(ziwei_shen(m,h)),disk_minus(L,h,E_MAO))
                self.assertEqual(reflect5(ziwei_ming(m,h)),disk_plus(L,h,E_MAO))
    def test_07_residual_theorem(self):
        for r1 in range(12):
            for r2 in range(12):
                for h in range(12):
                    for e in range(12):
                        self.assertEqual(
                            (disk_minus(r1,h,e)-disk_minus(r2,h,e))%12,
                            (r1-r2)%12
                        )

if __name__=="__main__":
    print(json.dumps(summary(),ensure_ascii=False,indent=2,sort_keys=True))
    unittest.main(argv=["p38"],exit=False,verbosity=2)
