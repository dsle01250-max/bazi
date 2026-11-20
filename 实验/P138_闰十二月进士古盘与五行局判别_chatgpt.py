#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P138: Sixteenth-century leap-month chart witness and typed month-stage audit.

Not a verified original-plate reading. P138 E1 code vs S1/S2 secondary
historical witness provenance. Uses Python standard library only.
Do not merge version-7/volume-3 and common version-3/volume-2 texts.
Run: python P138_闰十二月进士古盘与五行局判别_chatgpt.py
"""
import json
import unittest

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
NA_YIN_PAIRS = (
    "海中金","炉中火","大林木","路旁土","剑锋金","山头火",
    "涧下水","城头土","白蜡金","杨柳木","泉中水","屋上土",
    "霹雳火","松柏木","长流水","沙中金","山下火","平地木",
    "壁上土","金箔金","覆灯火","天河水","大驿土","钗钏金",
    "桑柘木","大溪水","沙中土","天上火","石榴木","大海水"
)
NAYIN = {STEMS[i%10]+BRANCHES[i%12]:NA_YIN_PAIRS[i//2] for i in range(60)}
YEAR_TO_YIN_FIRST_STEM = {
    "甲":2,"己":2,"乙":4,"庚":4,"丙":6,"辛":6,
    "丁":8,"壬":8,"戊":0,"癸":0
}
FIVE_GAME = {"水":2,"木":3,"金":4,"土":5,"火":6}
LEAP12_CASES = {
    "calendar_same":("丙",12),             # Year is 丙申 1536, month December.
    "wrap_month_keep_year":("丙",1),        # Counterfactual, NOT an attested policy.
    "wrap_month_roll_year":("丁",1),        # Counterfactual, NOT an attested policy.
}
SOURCE_FIELDS = {
    "printed_witness":"《紫微斗數全書》'進士之命' near chart collection, full plate pending",
    "reported_birth":"丙申年閏十二月初十亥時",
    "reported_original_ming":"寅",
    "reporters":[
        "譚冰 2012《斗數閏月起盤探究》",
        "2024《再談閏月排盤》 secondary article with contradictory 丙寅 in prose"],
    "witness_status":"SECONDARY_READING_ONLY_NOT_ORIGINAL_PLATE",
    "person_identity":"UNKNOWN",
    "birthplace":"UNKNOWN",
    "gregorian":"NOT_ASSIGNED_BY_THIS_TEST",
    "independent_historical_holdout":False
}

def palaces(chart_month, hour_branch):
    if type(chart_month) is not int or not 1 <= chart_month <= 12:
        raise ValueError("explicit effective chart month required in 1..12")
    if hour_branch not in BRANCHES or len(hour_branch)!=1:
        raise ValueError("explicit historic hour branch required")
    h=BRANCHES.index(hour_branch)
    base=2+chart_month-1  # 寅 starts month 1.
    return BRANCHES[(base-h)%12],BRANCHES[(base+h)%12]

def ming_nayin(year_stem, ming_branch):
    if year_stem not in YEAR_TO_YIN_FIRST_STEM:
        raise ValueError("year stem not fixed; cannot guess leap-12 rollover")
    k=(BRANCHES.index(ming_branch)-2)%12
    gz=STEMS[(YEAR_TO_YIN_FIRST_STEM[year_stem]+k)%10]+ming_branch
    key=NAYIN[gz]
    return gz,key,FIVE_GAME[key[-1]]

def chart(year_stem, chart_month, hour_branch):
    ming,shen=palaces(chart_month,hour_branch)
    gz,nayin,game=ming_nayin(year_stem,ming)
    return {"year_stem":year_stem,"effective_month":chart_month,
            "ming":ming,"shen":shen,"ming_ganzhi":gz,
            "nayin":nayin,"five_element_game":game}

def typed_ming_shen_leap12(case):
    if case not in LEAP12_CASES:
        raise ValueError("explicit source-aware leap-12 boundary policy required")
    return chart(*LEAP12_CASES[case], "亥")

def independent_month_star(star, birth_month, leap, star_month_policy=None):
    """Independent 生月-star policy: no automatic inheritance from 安身命."""
    if star not in ("左輔","右弼","天刑","天姚"):
        raise ValueError("unsupported historically source-specific star")
    if type(birth_month) is not int or not 1<=birth_month<=12:
        raise ValueError("source lunar month required")
    if leap and star_month_policy not in ("calendar_same","ming_shen_next"):
        raise ValueError("monthly star uses independent, unresolved leap-month policy")
    effective=birth_month
    if leap and star_month_policy=="ming_shen_next":
        if birth_month==12:
            raise ValueError("star year rollover unspecified for leap December")
        effective+=1
    rule={"左輔":("辰",1),"右弼":("戌",-1),
          "天刑":("酉",1),"天姚":("丑",1)}[star]
    return BRANCHES[(BRANCHES.index(rule[0])+rule[1]*(effective-1))%12]

def report():
    historical={k:typed_ming_shen_leap12(k) for k in LEAP12_CASES}
    year1583 = {
        hour:{"same":chart("癸",2,hour),"next":chart("癸",3,hour)}
        for hour in BRANCHES
    }
    invariant=[h for h,v in year1583.items()
               if v["same"]["five_element_game"]==v["next"]["five_element_game"]]
    distinguish=[h for h in BRANCHES if h not in invariant]
    return {
        "experiment":"P138",
        "historical_candidate":SOURCE_FIELDS,
        "1536_leap12_day10_hai":historical,
        "reported_ming_yin_matches":[k for k,v in historical.items()
                                     if v["ming"]=="寅"],
        "first_half_rule_indistinguishable_from_calendar_same_at_day10":True,
        "1583_leap2_by_hour":year1583,
        "game_unchanged_for_hours":invariant,
        "game_changes_for_hours":distinguish,
        "n_game_same":len(invariant),"n_game_changed":len(distinguish),
        "historical_stage":"S1/S2 SECONDARY_REPORT, not original-glyph / E3",
        "limitation":"1536 chart volume varies across editions; same chart copied into another book is not independent historical case",
        "next":"lock exact scanned leaves, compare plate's labels/stars with typed predictions and text-source editions"
    }

class TestP138(unittest.TestCase):
    def test_historic_prev_month(self):
        self.assertEqual(typed_ming_shen_leap12("calendar_same"),
                         {"year_stem":"丙","effective_month":12,
                          "ming":"寅","shen":"子","ming_ganzhi":"庚寅",
                          "nayin":"松柏木","five_element_game":3})
    def test_same_year_wrap(self):
        x=typed_ming_shen_leap12("wrap_month_keep_year")
        self.assertEqual((x["ming"],x["shen"],x["ming_ganzhi"],x["five_element_game"]),
                         ("卯","丑","辛卯",3))
    def test_year_rollover(self):
        x=typed_ming_shen_leap12("wrap_month_roll_year")
        self.assertEqual((x["ming"],x["shen"],x["ming_ganzhi"],x["five_element_game"]),
                         ("卯","丑","癸卯",4))
    def test_1536_secondary_reading(self):
        self.assertEqual(report()["reported_ming_yin_matches"],["calendar_same"])
    def test_day10_no_same_vs_half_discrimination(self):
        # Both 'all same' and 'first 15 days same' choose 12 for day 10.
        self.assertEqual(palaces(12,"亥"),palaces(12 if 10<=15 else 1,"亥"))
    def test_1583_si_same_game(self):
        self.assertEqual(chart("癸",2,"巳")["nayin"],"大海水")
        self.assertEqual(chart("癸",3,"巳")["nayin"],"大海水")
        self.assertNotEqual(chart("癸",2,"巳")["ming"],chart("癸",3,"巳")["ming"])
    def test_1583_zi_game_change(self):
        self.assertEqual(chart("癸",2,"子")["five_element_game"],2)
        self.assertEqual(chart("癸",3,"子")["five_element_game"],5)
    def test_1583_six_six(self):
        r=report()
        self.assertEqual((r["n_game_same"],r["n_game_changed"]),(6,6))
        self.assertEqual(set(r["game_changes_for_hours"]),set("子寅辰午申戌"))
    def test_ganzhi_yin_start(self):
        self.assertEqual(ming_nayin("癸","寅")[0],"甲寅")
        self.assertEqual(ming_nayin("丙","寅")[0],"庚寅")
        self.assertEqual(ming_nayin("丁","寅")[0],"壬寅")
    def test_all_nayin_60(self):
        self.assertEqual(len(NAYIN),60)
        self.assertEqual(NAYIN["庚寅"],"松柏木")
        self.assertEqual(NAYIN["辛卯"],"松柏木")
        self.assertEqual(NAYIN["癸卯"],"金箔金")
    def test_unspecified_leap12_is_rejected(self):
        with self.assertRaises(ValueError): typed_ming_shen_leap12(None)
    def test_star_not_globalized(self):
        with self.assertRaisesRegex(ValueError,"independent"):
            independent_month_star("左輔",2,True)
    def test_star_optional_policies_diverge(self):
        self.assertEqual(independent_month_star("左輔",2,True,"calendar_same"),"巳")
        self.assertEqual(independent_month_star("左輔",2,True,"ming_shen_next"),"午")
        self.assertEqual(independent_month_star("右弼",2,True,"calendar_same"),"酉")
        self.assertEqual(independent_month_star("右弼",2,True,"ming_shen_next"),"申")
    def test_leap12_star_rollover_rejected(self):
        with self.assertRaisesRegex(ValueError,"rollover"):
            independent_month_star("天刑",12,True,"ming_shen_next")
    def test_invalid_time(self):
        with self.assertRaises(ValueError):chart("丙",12,"22:00")
    def test_invalid_year(self):
        with self.assertRaises(ValueError):chart("A",12,"亥")
if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(TestP138))
    if not result.wasSuccessful():raise SystemExit(1)
    print(json.dumps(report(),ensure_ascii=False,indent=2))
