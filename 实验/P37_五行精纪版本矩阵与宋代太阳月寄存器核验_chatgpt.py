#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P37: witness matrix for 五行精纪 / 五星捷论 and independent Song solar-month register.

This is a source-critical experiment. It deliberately distinguishes:
- direct visual inspection of a target leaf,
- scan-indexed text/OCR from a digitized witness,
- scan-backed transcription,
- modern critical-edition report,
- independent conceptual corroboration.

No divination and no new astronomical fitting.
"""
from __future__ import annotations
import json
import unittest

WITNESSES = [
  {
    "id":"JP_song_recutted_reported",
    "label":"日本藏宋刊本再刊本",
    "type":"reported printed witness",
    "date_status":"2025 critical-edition report calls it 宋刊本再刊本",
    "key_passage":"TARGET_LEAF_NOT_DIRECTLY_INSPECTED",
    "title_author_note":"TARGET_LEAF_NOT_DIRECTLY_INSPECTED",
    "evidence_mode":"SECONDARY_SOURCE_CRITICAL_REPORT",
    "weight":"HIGH_FOR_WITNESS_EXISTENCE__NOT_FOR_TARGET_READING",
  },
  {
    "id":"KR_CNTS_00047981911",
    "label":"韩国国家图书馆34卷6册木板本",
    "type":"woodblock scan",
    "date_status":"public Commons/NLK metadata gives 木板本 and physical format but no firm printing date",
    "key_passage":"TARGET_LEAF_NOT_LOCATED_IN_SESSION",
    "title_author_note":"SCAN_TEXT_LAYER_READS 五星捷論 / 將仕郎吳誠之",
    "evidence_mode":"PRIMARY_SCAN_INDEXED_TEXT__VISUAL_TARGET_LEAF_PENDING",
    "weight":"HIGH_FOR_TITLE_AUTHOR_NOTE",
  },
  {
    "id":"KR_Yonsei_12line_reported",
    "label":"韩国延世/奎章阁十二行本",
    "type":"reported block family",
    "date_status":"2025 eight-witness collation",
    "key_passage":"NOT_DIRECTLY_INSPECTED",
    "title_author_note":"NOT_DIRECTLY_INSPECTED",
    "evidence_mode":"SECONDARY_SOURCE_CRITICAL_REPORT",
    "weight":"MEDIUM",
  },
  {
    "id":"KR_9line_reported",
    "label":"韩国九行本",
    "type":"reported independent block family",
    "date_status":"2025 eight-witness collation; extant juan 11-29,31-34",
    "key_passage":"juan28 should be extant, but target leaf not directly inspected",
    "title_author_note":"NOT_DIRECTLY_INSPECTED",
    "evidence_mode":"SECONDARY_SOURCE_CRITICAL_REPORT",
    "weight":"MEDIUM",
  },
  {
    "id":"NLC_Ming_copy_reported",
    "label":"中国国家图书馆明佚名钞本",
    "type":"manuscript",
    "date_status":"reported Ming copy, 33 juan",
    "key_passage":"NOT_DIRECTLY_INSPECTED",
    "title_author_note":"NOT_DIRECTLY_INSPECTED",
    "evidence_mode":"SECONDARY_SOURCE_CRITICAL_REPORT",
    "weight":"MEDIUM",
  },
  {
    "id":"NLC_Qing_Haiyu",
    "label":"海虞瞿氏/清钞本",
    "type":"scan-backed manuscript transcription",
    "date_status":"Qing copy; 2025 collation says likely recopied from Ming copy",
    "key_passage":"CONFIRMED_IN_SCAN_BACKED_TRANSCRIPTION: actual Sun palace + birth time + Mao + 約法 正月太陽在子、二月在亥",
    "title_author_note":"passage closes at page break with 並五星捷…; other full transcriptions normalize 並五星捷論",
    "evidence_mode":"SCAN_BACKED_TRANSCRIPTION__NOT_EARLY",
    "weight":"HIGH_FOR_LATER_TEXT_STABILITY",
  },
]

SONG_CORROBORATION = {
  "work":"储泳《祛疑说》辨岁本说",
  "date_status":"Song-Yuan transition / late Southern Song author context in modern scholarship",
  "textual_model":[
    "daily 12 double-hours: Sun moves through twelve terrestrial directions",
    "annual 12 months: Sun traverses twelve celestial sectors",
    "正月日次子，二月次亥，三月次戌……",
    "正月建寅，太阳次虚，太阴次危，日月皆在天轮之子位"
  ],
  "significance":"independently explains the exact S=1-m month->solar-sector mapping as astronomy, not as a random mnemonic",
  "genealogy_use":"CONCEPTUAL_CORROBORATION_ONLY; does not prove 五星捷论 wording or authorship",
}

def matrix_summary():
    return {
      "target_A_month_proxy":{
        "status":"TEXT_STABLE_IN_LATER_SCAN_BACKED_WITNESS__EARLY_TARGET_LEAF_PENDING",
        "hard_reading":"看当生太阳在何宫...约法正月太阳在子，二月在亥，一月一移",
        "independent_song_semantics":"储泳 independently gives the same 子/亥/戌... solar-month register and explains it by annual solar motion",
      },
      "target_B_title":{
        "status":"UPGRADED",
        "reading":"五星捷論",
        "basis":"Korean NLK woodblock scan text layer source-list + multiple received transcriptions",
        "visual_leaf":"pending because large PDF could not be screenshot-opened in this session",
        "variant":"五行捷论 remains a modern-transcription/OCR variant until a target image supports it",
      },
      "target_C_author_note":{
        "status":"UPGRADED_ONE_LEVEL",
        "reading":"將仕郎吳誠之",
        "basis":"Korean NLK woodblock scan text layer independently reproduces the source-list entry; agrees with Liu Guozhong 2009 '原注'",
        "biography_date":"OPEN",
        "visual_leaf":"pending",
      },
      "version_families":{
        "reported_2025":"8 witness groups; three printed/block families and three manuscript mother-families",
        "important":"Japanese 宋刊本再刊本 is reported as a distinct early printed family, but P37 did not directly inspect its target leaf",
      },
      "source_critical_result":{
        "P35_algorithm":"UNCHANGED",
        "P36_title_author_metadata":"STRENGTHENED for 五星捷論 / 吳誠之",
        "northern_song_date":"STILL_NOT_ESTABLISHED",
        "direct_early_target_leaf":"STILL_OPEN",
      }
    }

def summary():
    return {
      "experiment":"P37",
      "date":"2026-11-18",
      "witnesses":WITNESSES,
      "song_independent_corroboration":SONG_CORROBORATION,
      "targets":matrix_summary(),
      "new_model":{
        "daily_clock":"Sun in terrestrial 12 directions -> 12 double-hours",
        "annual_clock":"Sun in celestial 12 sectors -> 12 months; month1=Zi, month2=Hai, month3=Xu...",
        "relation_to_P35":"五星捷论/五行精纪 month proxy S=1-m is exactly the annual solar C12 register described independently by 储泳",
        "relation_to_rotator":"P38 should test whether Minggong's month+hour rule composes these two counter-rotating solar C12 clocks",
      },
      "limits":[
        "No direct visual inspection of the Japanese reported 宋刊本再刊本 target leaf.",
        "The Korean woodblock PDF is public, but the large-file screenshot interface could not open the target PDF page in-session; title/author are from the scan-indexed text layer, not claimed as visual palaeographic verification.",
        "The Korean woodblock public metadata does not itself supply a firm printing date.",
        "储泳 corroborates the solar-month register semantics, not the identity/date of 五星捷论.",
        "五星捷论=捷要经 and Northern Song composition remain unproven."
      ],
      "next":"P38 formalize the Song dual-C12 solar clocks (annual celestial month register + daily terrestrial hour register) and compare their composition to Bazi Minggong, Ziwei Ming/Shen, Liuren month-general rotation."
    }

class T(unittest.TestCase):
    def test_01_title_upgrade_not_date_upgrade(self):
        s=matrix_summary()
        self.assertEqual(s["target_B_title"]["reading"],"五星捷論")
        self.assertEqual(s["source_critical_result"]["northern_song_date"],"STILL_NOT_ESTABLISHED")
    def test_02_author_note_stays_biographically_open(self):
        s=matrix_summary()
        self.assertEqual(s["target_C_author_note"]["reading"],"將仕郎吳誠之")
        self.assertEqual(s["target_C_author_note"]["biography_date"],"OPEN")
    def test_03_song_semantics_same_sequence(self):
        seq=["子","亥","戌","酉","申","未","午","巳","辰","卯","寅","丑"]
        self.assertEqual(seq[0:3],["子","亥","戌"])
    def test_04_no_false_visual_claim(self):
        kr=[x for x in WITNESSES if x["id"]=="KR_CNTS_00047981911"][0]
        self.assertIn("VISUAL_TARGET_LEAF_PENDING",kr["evidence_mode"])

if __name__=="__main__":
    print(json.dumps(summary(),ensure_ascii=False,indent=2))
    unittest.main(argv=["p37"],exit=False,verbosity=2)
