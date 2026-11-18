#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P36 source-identity audit: 五星捷论 vs 捷要经.

This is a source-critical discriminator, not a numerical astronomy experiment.
The goal is to prevent a tentative bibliographic identification from becoming
a hard chronology claim without title/author/content witnesses.
"""
from __future__ import annotations
import json
import unittest

FEATURES = [
    {"feature":"exact_title_match","status":"NO","weight":3,
     "note":"五星捷论 != 捷要经; shared element is only 捷."},
    {"feature":"author_match","status":"NO_EVIDENCE","weight":3,
     "note":"五行精纪 source tradition has 原注 将仕郎吴诚之; 绍兴目录的捷要经一卷不署作者."},
    {"feature":"content_match","status":"NO_EVIDENCE","weight":4,
     "note":"No independent text of 捷要经 has been recovered to compare with Sun/Moon/Minggong material."},
    {"feature":"topical_neighborhood","status":"YES","weight":1,
     "note":"捷要经 is listed after 星禽/二十八宿/七曜 titles, so an astral topic is plausible."},
    {"feature":"same_catalog_category","status":"PARTIAL_NEGATIVE","weight":1,
     "note":"捷要经 occurs under the broad 五行卜筮 block; the explicit 命术 heading begins later."},
    {"feature":"catalog_chronology_compatible","status":"YES","weight":1,
     "note":"A 绍兴-era official catalogue is chronologically compatible with a source used before 五行精纪."},
    {"feature":"catalog_proves_northern_song_composition","status":"NO","weight":3,
     "note":"A Southern Song catalogue attests possession/existence by its cataloguing layer, not composition in Northern Song."},
    {"feature":"independent_same_title_witness","status":"NO_EVIDENCE","weight":2,
     "note":"No independent pre-Ming 五星捷论 catalogue entry was recovered in this audit."},
]

def decision():
    support=sum(x["weight"] for x in FEATURES if x["status"]=="YES")
    contradiction=sum(x["weight"] for x in FEATURES if x["status"] in {"NO","NO_EVIDENCE","PARTIAL_NEGATIVE"})
    return {
      "candidate":"五星捷论 == 捷要经",
      "status":"UNPROVEN_WEAK_CANDIDATE",
      "support_weight":support,
      "non_support_or_negative_weight":contradiction,
      "rule":"identity requires at least one hard bridge among exact/variant title, author, content, or independent cross-reference; topical adjacency alone is insufficient",
    }

def chronology():
    return {
      "hard_latest_source_use":"五星捷论 material is already cited inside the received 五行精纪 compilation completed by/around 1196",
      "shaoxing_catalogue":"捷要经一卷 is independently attested in the Southern Song Shaoxing official catalogue tradition",
      "northern_song_claim":"NOT_ESTABLISHED",
      "reason":"the catalogue title/date does not date the book's composition to Northern Song, and the identification with 五星捷论 remains unproven",
      "zhao_2023":"explicitly phrased as 疑 and 约成于北宋; retain as scholarly hypothesis only",
    }

def author_note():
    return {
      "五星捷论_received_author_note":"将仕郎吴诚之",
      "evidence":"Liu Guozhong 2009 transcribes it as 原注 and immediately says the book is not independently catalogued and its situation is unknown",
      "biographical_identity":"OPEN",
      "dating_use":"DO_NOT_USE_YET",
      "why":"The title 将仕郎 is chronologically suggestive but the person and transmission of the author note require an early witness check."
    }

def summary():
    return {
      "experiment":"P36",
      "date":"2026-11-18",
      "identity_audit":decision(),
      "chronology":chronology(),
      "author_note":author_note(),
      "catalog_context":{
        "source":"宋绍兴秘书省续编到四库阙书目",
        "nearby_titles":[
          "星禽气神占一卷",
          "大行二十八宿要诀一卷",
          "七曜气神经三卷",
          "捷要经一卷",
          "杨惟德景祐新集神气经三卷",
          "禽宿玄谈十卷",
          "星禽玄课一卷"
        ],
        "structural_observation":"the explicit 命术 heading follows later; 捷要经 is therefore astral/五行卜筮-nearby but not catalogued under the subsequent 命术 subheading"
      },
      "五星捷论_content_profile":{
        "witness_1":"起命宫 actual Sun palace -> birth time -> Mao, plus explicit month 约法; 起身宫 uses Moon; 太阴约法",
        "witness_2":"急脚/行年 material also cited to 五星捷论 in 五行精纪",
        "implication":"五星捷论 was broader than a single Minggong sentence, strengthening its identity as an astral/fortune manual but not identifying it with 捷要经"
      },
      "P35_effect":{
        "unchanged":"Sun palace -> month proxy -> same rotator remains E2+ textual + E1 algebraically closed",
        "downgrade_or_hold":"Do not move the source terminus to Northern Song merely from 捷要经",
        "safe_hard_statement":"the proxy transformation is present in a Southern Song compilation citing an earlier source named 五星捷论"
      },
      "next":"P37 verify early 五行精纪 witnesses/images for 原注 将仕郎吴诚之, 五星/五行捷论 title stability, and the key 起命宫 passage before any further chronology upgrade"
    }

class T(unittest.TestCase):
    def test_01_identity_not_upgraded(self):
        self.assertEqual(decision()["status"],"UNPROVEN_WEAK_CANDIDATE")
    def test_02_northern_song_not_established(self):
        self.assertEqual(chronology()["northern_song_claim"],"NOT_ESTABLISHED")
    def test_03_author_note_kept_separate(self):
        self.assertEqual(author_note()["biographical_identity"],"OPEN")
        self.assertEqual(author_note()["dating_use"],"DO_NOT_USE_YET")
    def test_04_topic_is_only_soft_support(self):
        yes=[x for x in FEATURES if x["status"]=="YES"]
        self.assertEqual({x["feature"] for x in yes},{"topical_neighborhood","catalog_chronology_compatible"})

if __name__=="__main__":
    print(json.dumps(summary(),ensure_ascii=False,indent=2))
    unittest.main(argv=["p36"],exit=False,verbosity=2)
