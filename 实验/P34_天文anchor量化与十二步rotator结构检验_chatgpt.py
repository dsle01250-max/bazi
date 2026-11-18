#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P34: astronomical anchor -> quantizer/register -> 12-step rotator -> C12.

Research-only. No fate interpretation.

This round tests a structural historical hypothesis:
1) older astral texts use Sun/Moon/Ascendant as direct astronomical anchors;
2) later Bazi/Ziwei formulas feed calendar registers into a 12-step rotator;
3) Bazi minggong and reflected Ziwei shengong preserve the same co-rotating
   anchor+time signature, while Ziwei minggong is the counter-rotating conjugate.

Modern 2024-2042 calculations are operator diagnostics only. They are not
premodern ephemerides and are not historical transmission proof.
"""
from __future__ import annotations

import collections
import importlib.util
import json
import math
from pathlib import Path
import sys
import unittest

p33_path=Path(__file__).with_name("P33_真实日期month_register与闰月边界检验_chatgpt.py")
spec=importlib.util.spec_from_file_location("p33_month_register",p33_path)
p33=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=p33
spec.loader.exec_module(p33)

N=12

def bazi_minggong(m:int,h:int)->int:
    return (4-m-h)%12

def ziwei_minggong(m:int,h:int)->int:
    return (m+1-h)%12

def ziwei_shengong(m:int,h:int)->int:
    return (m+1+h)%12

def reflected_ziwei_shengong(m:int,h:int)->int:
    return (5-ziwei_shengong(m,h))%12

def zodiac_to_branch_index(z:int)->int:
    """Historical fixed code from prior P23: Aries->Xu ... Pisces->Hai."""
    return (10-z)%12

def sun_sign(jd:float)->int:
    return int(p33.sun_lon(jd)//30)%12

def moon_sign(jd:float)->int:
    return int(p33.moon_lon(jd)//30)%12

def equal_step_solar_rotator(jd:float,h:int)->int:
    """Idealized equal-step Sun-sign + double-hour rotator.

    This is a topology/signature model, NOT true latitude-dependent Ascendant.
    Forward zodiac sign +1 maps to branch -1 because the historical sign/branch
    code is reversed; a forward double-hour step is treated likewise.
    """
    return zodiac_to_branch_index((sun_sign(jd)+h)%12)

def operator_signature(fn):
    """Return C12 response to +1 month/anchor and +1 double-hour."""
    base=fn(4,5)
    dm=(fn(5,5)-base)%12
    dh=(fn(4,6)-base)%12
    return {"anchor_plus_1":dm,"hour_plus_1":dh}

def contingency_month_sign(kind:str):
    table=[[0]*12 for _ in range(12)]
    for r in p33.modern_control_rows():
        d=__import__("datetime").date.fromisoformat(r["date"])
        jd=p33.local_noon_jd(d)
        m=r["ziwei"]
        z=sun_sign(jd) if kind=="sun" else moon_sign(jd)
        table[m-1][z]+=1
    return table

def information_metrics(kind:str):
    table=contingency_month_sign(kind)
    total=sum(map(sum,table))
    row=[sum(x) for x in table]
    col=[sum(table[i][j] for i in range(12)) for j in range(12)]
    mi=0.0
    for i in range(12):
        for j in range(12):
            n=table[i][j]
            if not n:
                continue
            p=n/total
            px=row[i]/total
            py=col[j]/total
            mi+=p*math.log2(p/(px*py))
    hx=-sum((x/total)*math.log2(x/total) for x in row if x)
    hy=-sum((x/total)*math.log2(x/total) for x in col if x)
    top1=sum(sorted(x,reverse=True)[0] for x in table)
    top2=sum(sum(sorted(x,reverse=True)[:2]) for x in table)

    affine=[]
    for a in (1,-1):
        for c in range(12):
            hits=0
            for i in range(12):
                for j in range(12):
                    if (a*i+c)%12==j:
                        hits+=table[i][j]
            affine.append({"a":a,"c":c,"hits":hits,"n":total})
    affine.sort(key=lambda x:x["hits"],reverse=True)

    return {
        "n":total,
        "mutual_information_bits":mi,
        "normalized_mi_sqrt":mi/math.sqrt(hx*hy),
        "top1_per_month_hits":top1,
        "top1_per_month_pct":100*top1/total,
        "top2_per_month_hits":top2,
        "top2_per_month_pct":100*top2/total,
        "best_fixed_D12_month_to_sign":affine[0],
    }

def fit_output_to_solar_rotator(source:str):
    rows=p33.modern_control_rows()
    fits=[]
    for a in (1,-1):
        for c in range(12):
            hits=0
            n=0
            for r in rows:
                d=__import__("datetime").date.fromisoformat(r["date"])
                jd=p33.local_noon_jd(d)
                for h in range(12):
                    if source=="bazi":
                        x=bazi_minggong(r["jie"],h)
                    elif source=="ziwei_shen":
                        x=ziwei_shengong(r["ziwei"],h)
                    elif source=="ziwei_ming":
                        x=ziwei_minggong(r["ziwei"],h)
                    else:
                        raise ValueError(source)
                    y=equal_step_solar_rotator(jd,h)
                    n+=1
                    if (a*x+c)%12==y:
                        hits+=1
            fits.append({"a":a,"c":c,"hits":hits,"n":n,"pct":100*hits/n})
    fits.sort(key=lambda x:x["hits"],reverse=True)
    return fits

def architecture_graph():
    return [
      {
        "id":"Xitian_Yusi",
        "anchor":"Sun-dwelling zodiac sign",
        "quantizer":"zodiac sign",
        "time_input":"birth double-hours; exact zero partly interpretive in Mak translation",
        "rotator":"celestial wheel against terrestrial/horizon wheel",
        "output":"eastern/Mao ascendant -> 12 places",
        "operator_family":"astronomical_anchor_plus_time",
        "evidence":"E2 text; Mak identifies ecliptic/horizon and Dorotheus parallel",
      },
      {
        "id":"T1308_999_note",
        "anchor":"day: Sun sign; night: Moon sign",
        "quantizer":"zodiac palace",
        "time_input":"birth time",
        "rotator":"12 places dynamically assigned; exact phrase 后卯时上宫 still ambiguous",
        "output":"本命宫 + remaining eleven places",
        "operator_family":"day_night_astronomical_anchor_plus_time",
        "evidence":"E2 received Japanese textual layer",
      },
      {
        "id":"Japan1113",
        "anchor":"true/historical Ascendant and Moon sign",
        "quantizer":"zodiac sign",
        "time_input":"embedded in Ascendant computation",
        "rotator":"direct astronomical selector",
        "output":"Asc->本命宫; Moon->本主宫",
        "operator_family":"direct_astronomical_fields",
        "evidence":"E2 + prior P27 internal Moon discrimination",
      },
      {
        "id":"Japan1268",
        "anchor":"Moon sign",
        "quantizer":"zodiac sign",
        "time_input":"not needed for preserved Moon-selected natal-sign semantic",
        "rotator":"direct selector",
        "output":"本命黄道宫",
        "operator_family":"direct_astronomical_field",
        "evidence":"E2 semantic rule; exact ancient sign glyph still open",
      },
      {
        "id":"Bazi_received_minggong",
        "anchor":"solar-season month register",
        "quantizer":"jie 30-degree sector or source-versioned month register",
        "time_input":"double-hour",
        "rotator":"B=4-m-h",
        "output":"命宫 branch",
        "operator_family":"calendar_proxy_plus_time_co_rotator",
        "evidence":"E2 received text + E1 algebra",
      },
      {
        "id":"Ziwei_shengong",
        "anchor":"lunisolar birth-month number",
        "quantizer":"new-moon month numbering constrained by solar terms/intercalation",
        "time_input":"double-hour",
        "rotator":"ZS=1+m+h; reflection 5-ZS gives 4-m-h",
        "output":"身宫 branch",
        "operator_family":"calendar_proxy_plus_time_co_rotator_after_reflection",
        "evidence":"E2 received text + E1 algebra",
      },
      {
        "id":"Ziwei_minggong",
        "anchor":"lunisolar birth-month number",
        "quantizer":"same month register",
        "time_input":"double-hour",
        "rotator":"ZM=1+m-h",
        "output":"命宫 branch",
        "operator_family":"counter_rotating_conjugate",
        "evidence":"E2 received text + E1 algebra",
      },
    ]

def summary():
    sun=information_metrics("sun")
    moon=information_metrics("moon")
    bfit=fit_output_to_solar_rotator("bazi")[0]
    sfit=fit_output_to_solar_rotator("ziwei_shen")[0]
    mfit=fit_output_to_solar_rotator("ziwei_ming")[0]

    return {
      "experiment":"P34",
      "date":"2026-11-18",
      "historical_text_bridge":{
        "Xitian_Yusi_core":"birth Sun-dwelling sign + birth double-hours -> East/Mao Minggong",
        "Sanming_core":"birth month register + birth double-hour -> Mao Minggong",
        "shared_phrase":"天轮转出地轮上，卯上分明是命宫",
        "same_corpus_bridge":"Wan Minying's Xingxue Dacheng preserves precise solar/horizon Minggong criticism alongside the Yusi/Three-Astral style verse; Sanming Tonghui applies a discrete month-hour rule and cites the same celestial-wheel/Mao sentence.",
        "direct_copy_Yusi_to_Sanming":"NOT_PROVEN; common/intermediate 命宫经 or 三辰论 source remains possible",
      },
      "operator_signatures":{
        "Bazi_B":operator_signature(bazi_minggong),
        "reflected_Ziwei_shengong":operator_signature(reflected_ziwei_shengong),
        "Ziwei_minggong":operator_signature(ziwei_minggong),
        "equal_step_solar_sign_in_reverse_branch_code":{"anchor_plus_1":11,"hour_plus_1":11},
        "interpretation":"Bazi and reflected Ziwei shengong are co-rotating (-1,-1) in the imported reverse sign/branch coordinate. Ziwei minggong is mixed (+1,-1), a conjugate selector."
      },
      "modern_2024_2042_information":{
        "Ziwei_month_vs_Sun_sign":sun,
        "Ziwei_month_vs_Moon_sign":moon,
        "solar_proxy_conclusion":"Ziwei birth-month number is a strong seasonal/Sun-phase proxy but a very weak proxy for instantaneous Moon sign.",
      },
      "equal_step_solar_rotator_fit":{
        "Bazi_to_actual_tropical_Sun_sign_plus_hour":bfit,
        "Ziwei_shengong_to_actual_tropical_Sun_sign_plus_hour":sfit,
        "Ziwei_minggong_to_actual_tropical_Sun_sign_plus_hour":mfit,
        "warning":"This is an equal-step sign rotator, not true latitude-dependent Ascendant. Bazi ~50% against tropical sign is expected because jie sectors are shifted 15 degrees relative to sign boundaries."
      },
      "prior_true_Asc_negative_control":{
        "P19_192":"sidereal Lahiri 133/192 overall; latitude 0N 48/48 vs 55N 16/48",
        "P20_2688":"dynamic Lahiri 1344/2688=50%; fixed 2027 phase control 65.1%; not a global true-Asc identity",
        "meaning":"The discrete rotator can preserve the topology/direction of an Ascendant algorithm while losing latitude and unequal rising-time geometry."
      },
      "architecture_graph":architecture_graph(),
      "historical_model":{
        "supported":"astronomical anchor -> 12-bin quantizer/calendar register -> time rotator -> C12 field",
        "Bazi_interpretation":"Sun-season anchor is explicitly quantized into month register before the rotator.",
        "Ziwei_interpretation":"lunisolar month is not Moon sign; it is a seasonally constrained lunation counter, then fed to the same m+h kernel for shengong under reflection.",
        "transformation_hypothesis":"Sun-sign anchor -> seasonal month proxy is now textually and computationally supported as a functional substitution hypothesis.",
        "genealogy":"Exact direct transmission path remains unresolved; do not label E5."
      },
      "evidence":{
        "E1":"algebra, response signatures, 2024-2042 information metrics",
        "E2":"Yusi/Mak, T1308, Sanming, Ziwei, Xingxue Dacheng received texts",
        "E4":"functional inheritance / anchor-substitution model strongly supported",
        "E5":"direct textual transmission chain not established",
      }
    }

class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=summary()

    def test_01_operator_signature(self):
        self.assertEqual(self.s["operator_signatures"]["Bazi_B"],{"anchor_plus_1":11,"hour_plus_1":11})
        self.assertEqual(self.s["operator_signatures"]["reflected_Ziwei_shengong"],{"anchor_plus_1":11,"hour_plus_1":11})
        self.assertEqual(self.s["operator_signatures"]["Ziwei_minggong"],{"anchor_plus_1":1,"hour_plus_1":11})

    def test_02_ziwei_month_is_solar_season_proxy(self):
        x=self.s["modern_2024_2042_information"]["Ziwei_month_vs_Sun_sign"]
        self.assertEqual(x["n"],6940)
        self.assertEqual(x["top1_per_month_hits"],3775)
        self.assertEqual(x["top2_per_month_hits"],6939)
        self.assertAlmostEqual(x["mutual_information_bits"],2.589120584207693,places=9)

    def test_03_ziwei_month_is_not_moon_sign(self):
        x=self.s["modern_2024_2042_information"]["Ziwei_month_vs_Moon_sign"]
        self.assertEqual(x["top1_per_month_hits"],886)
        self.assertEqual(x["top2_per_month_hits"],1561)
        self.assertAlmostEqual(x["mutual_information_bits"],0.019860373924843373,places=9)

    def test_04_fit_counts(self):
        f=self.s["equal_step_solar_rotator_fit"]
        self.assertEqual(f["Bazi_to_actual_tropical_Sun_sign_plus_hour"]["hits"],41652)
        self.assertEqual(f["Ziwei_shengong_to_actual_tropical_Sun_sign_plus_hour"]["hits"],45300)
        self.assertEqual(f["Ziwei_minggong_to_actual_tropical_Sun_sign_plus_hour"]["hits"],7776)

    def test_05_graph_keeps_direct_and_proxy_fields_separate(self):
        g={x["id"]:x for x in architecture_graph()}
        self.assertEqual(g["Japan1113"]["operator_family"],"direct_astronomical_fields")
        self.assertNotEqual(g["Bazi_received_minggong"]["operator_family"],g["Japan1113"]["operator_family"])

if __name__=="__main__":
    print(json.dumps(summary(),ensure_ascii=False,indent=2,sort_keys=True))
    unittest.main(argv=["p34"],exit=False,verbosity=2)
