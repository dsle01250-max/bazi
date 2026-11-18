#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P35: textual stemma and exact algebraic bridge from solar-anchor Minggong
to the received Sanming month+hour formula.

Research only. No fate interpretation.

Key received Southern Song witness (Wuxing Jingji, juan 28, attributed there
to Wuxing Jielun / 五星捷论):
  direct: determine the Sun's natal palace; add birth hour; count forward to Mao.
  approx: first month Sun in Zi, second month in Hai, then one palace per month.

The "approx" lookup is tested against the received Sanming Tonghui formula.
"""
from __future__ import annotations
import json
import unittest

BRANCHES=("子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥")
MAO=3

def branch(i:int)->str:
    return BRANCHES[i%12]

def wuxing_proxy_sun(month:int)->int:
    """五星捷论约法 as transmitted in 五行精纪:
    正月太阳在子，二月在亥，一月一移。
    month=1..12, branch index 子=0..亥=11.
    """
    if not 1<=month<=12:
        raise ValueError(month)
    return (1-month)%12

def wuxing_proxy_minggong(month:int,hour:int)->int:
    """Place natal hour h on the Sun palace, advance until hour label Mao."""
    if not 0<=hour<12:
        raise ValueError(hour)
    s=wuxing_proxy_sun(month)
    return (s + (MAO-hour))%12

def sanming_minggong(month:int,hour:int)->int:
    """P32 received Sanming formula."""
    if not 1<=month<=12 or not 0<=hour<12:
        raise ValueError
    return (4-month-hour)%12

def phrase_stemma():
    return [
      {
        "id":"Lingtai_Zitang_Dulijing",
        "date_layer":"Tang-Song; extant received Lingtai Jing, catalog tradition reaches Southern Song",
        "anchor":"actual Sun palace/sign; day/night layer also uses Sun/Moon",
        "time":"birth time",
        "east_mao":"都例经: 天轮初出地平际，卯上星辰为命宫",
        "transformation":"astronomical anchor + time -> eastern/Mao natal palace",
        "status":"EARLY_ASTRONOMICAL_NODE",
      },
      {
        "id":"Wuxing_Jingji_Wuxing_Jielun",
        "date_layer":"Southern Song compilation; Wuxing Jingji completed by 1196 or earlier in received bibliographic tradition",
        "anchor_direct":"看当生太阳在何宫",
        "time":"以本生时加太阳，顺数见卯为命宫",
        "proxy":"约法：正月太阳在子，二月在亥，一月一移",
        "source_label":"passage closes with 并五星捷论",
        "transformation":"DIRECT SUN ANCHOR -> EXPLICIT MONTH LOOKUP PROXY -> SAME ROTATOR",
        "status":"DECISIVE_BRIDGE",
      },
      {
        "id":"Xitian_Yusi_ThreeAstra",
        "date_layer":"older astral material preserved in Ming Xingxue Dacheng; exact pre-Ming textual stemma remains source-critical",
        "anchor":"日宿宫 / 当生日看在何宫",
        "time":"时辰 / 元时",
        "east_mao":"天轮转出地轮上，卯上分明是命宫 / 三辰论 variant",
        "transformation":"Sun/zodiac anchor + time -> east/Mao",
        "status":"PARALLEL_ASTRAL_FORMULA_FAMILY",
      },
      {
        "id":"Sanming_Tonghui",
        "date_layer":"Ming, Wan Minying received text",
        "anchor_proxy":"birth month lookup: 子上正月、亥上二月、戌上三月...",
        "time":"birth double-hour",
        "east_mao":"逢卯即安命宫",
        "citation":"经云：天轮转出地轮上，卯上分明是命宫",
        "transformation":"MONTH LOOKUP PROXY + SAME ROTATOR",
        "status":"LATER_RECEIVED_PROXY_FORM",
      },
      {
        "id":"Gujin_Tushu_Jicheng_Minggongjing",
        "date_layer":"Qing compilation quoting the Sanming passage",
        "source_label":"《命宫经》云",
        "transformation":"late explicit naming of the cited jing",
        "status":"LATE_SOURCE_LABEL_ONLY",
        "warning":"does not by itself prove an independently surviving pre-Ming 命宫经",
      },
      {
        "id":"Xingping_Huihai_Yanqin_Tongzuan",
        "date_layer":"anonymous Ming compilations / uncertain internal layers",
        "anchor_proxy":"month + hour",
        "transformation":"same discrete proxy rule diffused across star-ping / yanqin compilations",
        "status":"DIFFUSION_WITNESS_NOT_EARLY_TERMINUS",
      },
    ]

def summary():
    rows=[]
    for m in range(1,13):
        for h in range(12):
            w=wuxing_proxy_minggong(m,h)
            s=sanming_minggong(m,h)
            rows.append({
                "month":m,
                "hour_index":h,
                "hour_branch":branch(h),
                "proxy_sun_branch":branch(wuxing_proxy_sun(m)),
                "wuxing_proxy_minggong":branch(w),
                "sanming_minggong":branch(s),
                "equal":w==s,
            })
    mism=[r for r in rows if not r["equal"]]
    return {
      "experiment":"P35",
      "date":"2026-11-18",
      "core_derivation":{
        "Wuxing_proxy_sun":"S = 1 - m (mod12), because month1=Zi, month2=Hai...",
        "Wuxing_proxy_minggong":"M = S + (Mao - h) = (1-m)+(3-h) = 4-m-h",
        "Sanming_minggong":"B = 4-m-h",
        "identity":"Wuxing proxy Minggong == Sanming Minggong",
        "hits":144-len(mism),
        "n":144,
        "mismatches":len(mism),
      },
      "historical_result":{
        "anchor_substitution":"TEXTUALLY_ATTESTED_IN_SOUTHERN_SONG_RECEIVED_TRADITION",
        "meaning":"The same rule first names the actual Sun palace, then explicitly marks a month-by-month Sun-palace lookup as 约法. The later Sanming month+hour formula is exactly that proxy specialization.",
        "upgrade":"P34 strong E4 functional hypothesis -> E2+/E1 closed transformation at the Chinese received-text level",
        "cross_cultural_genealogy":"OPEN; Yusi/Dorotheus -> Lingtai/Wuxing Jielun -> Sanming is not yet a uniquely proven transmission chain",
      },
      "phrase_stemma":phrase_stemma(),
      "source_critical_notes":{
        "Wuxing_Jielun":"Received Wuxing Jingji attributes the direct+approx passage to 五星捷论. Independent identity/date of 五星捷论 still requires source-critical audit.",
        "Jieyaojing_hypothesis":"A 2023 scholarly article tentatively suggests 五星捷论 may be the 捷要经 in a Northern Song lost-book catalogue; this remains a conjecture, not adopted as fact.",
        "Minggongjing":"The Qing Gujin Tushu Jicheng version calls the cited source 命宫经, while common Sanming witnesses say only 经云. Treat as late attribution until an earlier witness is found.",
        "received_text_warning":"Extant Wuxing Jingji witnesses are later transmissions; dating the compilation and dating every transmitted sentence are separate questions."
      },
      "next":"P36 source-critical audit of 五星捷论/捷要经/吴诚之 and early witnesses; no new calendar expansion",
      "evidence":"E1 algebra + E2/E2+ received-text bridge; ultimate E5 cross-cultural genealogy open",
    }

class T(unittest.TestCase):
    def test_01_month_lookup(self):
        self.assertEqual([branch(wuxing_proxy_sun(m)) for m in range(1,13)],
                         list("子亥戌酉申未午巳辰卯寅丑"))

    def test_02_exact_144(self):
        for m in range(1,13):
            for h in range(12):
                self.assertEqual(wuxing_proxy_minggong(m,h),sanming_minggong(m,h))

    def test_03_example_month3_xu(self):
        # month3 proxy Sun = Xu; placing Xu-hour there and advancing to Mao gives Mao.
        self.assertEqual(branch(wuxing_proxy_sun(3)),"戌")
        self.assertEqual(branch(wuxing_proxy_minggong(3,10)),"卯")

    def test_04_stemma_contains_decisive_bridge(self):
        g={x["id"]:x for x in phrase_stemma()}
        self.assertEqual(g["Wuxing_Jingji_Wuxing_Jielun"]["status"],"DECISIVE_BRIDGE")
        self.assertEqual(g["Gujin_Tushu_Jicheng_Minggongjing"]["status"],"LATE_SOURCE_LABEL_ONLY")

if __name__=="__main__":
    print(json.dumps(summary(),ensure_ascii=False,indent=2,sort_keys=True))
    unittest.main(argv=["p35"],exit=False,verbosity=2)
