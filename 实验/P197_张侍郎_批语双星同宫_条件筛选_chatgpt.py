#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P197: Zhang-shilang same-source E2 *structural* filter.
This is RETROSPECTIVE source-internal consistency, NOT independent S1 ancient-ink
transcription, NOT a blind test, and NOT historical birth verification (E3).
"""
import json

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
NA_PAIR = ("金","火","木","土","金","火","水","土","金","木",
           "水","土","火","木","水","金","火","木","土","金",
           "火","水","土","金","木","水","土","火","木","水")
FIRST_STEM = {"甲":"丙","己":"丙","乙":"戊","庚":"戊",
              "丙":"庚","辛":"庚","丁":"壬","壬":"壬","戊":"甲","癸":"甲"}
NAYIN = {STEMS[i % 10] + BRANCHES[i % 12]: NA_PAIR[i // 2] for i in range(60)}
BUREAU = {"水": 2, "木": 3, "金": 4, "土": 5, "火": 6}
YIN_STEMS = set("乙丁己辛癸")

def model(year_stem, month_index, hour_index, lunar_day):
    if year_stem not in STEMS or not (type(month_index) is int and 1 <= month_index <= 12):
        raise ValueError("Invalid year stem / summer named month")
    if not (type(hour_index) is int and 0 <= hour_index < 12):
        raise ValueError("Invalid hour index")
    if not (type(lunar_day) is int and 1 <= lunar_day <= 30):
        raise ValueError("Invalid lunar day")
    mi = (month_index + 1 - hour_index) % 12
    si = (month_index + 1 + hour_index) % 12
    gz = STEMS[(STEMS.index(FIRST_STEM[year_stem]) + (mi - 2) % 12) % 10] + BRANCHES[mi]
    k = BUREAU[NAYIN[gz]]
    borrow = (-lunar_day) % k
    q = (lunar_day + borrow) // k
    z = (2 + q - 1 + (borrow if borrow % 2 == 0 else -borrow)) % 12
    f = (4 - z) % 12
    stars = {"紫微": BRANCHES[z], "天府": BRANCHES[f],
             "太阳": BRANCHES[(z-3)%12], "太阴": BRANCHES[(f+1)%12]}
    spouse = (mi - 2) % 12
    career = (mi - 8) % 12
    chang = (10 - hour_index) % 12  # 子时戌起逆行
    qu = (4 + hour_index) % 12      # 子时辰起顺行
    wife_clause = ((f+1)%12 == chang == spouse)
    career_clause = ((z-3)%12 == qu == career)
    return {"year_stem":year_stem, "named_month":month_index,
            "hour_branch":BRANCHES[hour_index], "day":lunar_day,
            "ming":BRANCHES[mi], "shen":BRANCHES[si],
            "ming_ganzhi":gz, "bureau":k, "stars":stars,
            "wife_palace":BRANCHES[spouse], "career_palace":BRANCHES[career],
            "wenchang":BRANCHES[chang], "wenqu":BRANCHES[qu],
            "wife_clause":wife_clause, "career_clause":career_clause}

def enumerate_candidates():
    counts = {"gui_gold4_total": 0, "gui_wife_clause": 0,
              "gui_career_clause": 0}
    both = []
    for y in STEMS:
        for month in range(1,13):
            for hour in range(12):
                for day in range(1,31):
                    r = model(y,month,hour,day)
                    if r["bureau"] != 4:
                        continue
                    if y == "癸":
                        counts["gui_gold4_total"] += 1
                        counts["gui_wife_clause"] += int(r["wife_clause"])
                        counts["gui_career_clause"] += int(r["career_clause"])
                    if r["wife_clause"] and r["career_clause"]:
                        both.append(r)
    by_stem = {s: sum(1 for v in both if v["year_stem"] == s) for s in STEMS}
    yin = [c for c in both if c["year_stem"] in YIN_STEMS]
    gui = [c for c in yin if c["year_stem"] == "癸"]
    return counts, by_stem, both, yin, gui

def run():
    assert len(NAYIN) == 60
    for gz, el in [("庚戌","金"), ("壬子","木"), ("丙辰","土"), ("戊午","火"), ("庚申","木")]:
        assert NAYIN[gz] == el
    assert model("癸",11,0,14)["ming"] == "子"
    assert model("癸",11,11,14)["ming"] == "丑"
    for month in range(1,13):
        for h in range(12):
            r = model("癸",month,h,14)
            assert (BRANCHES.index(r["shen"])-BRANCHES.index(r["ming"]))%12 == 2*h%12
    a = model("癸",11,0,14)
    b = model("癸",11,11,14)
    assert a["stars"] == b["stars"] == {"紫微":"未","天府":"酉","太阳":"辰","太阴":"戌"}
    assert (a["wife_palace"],a["wenchang"],a["career_palace"],a["wenqu"]) == ("戌","戌","辰","辰")
    assert (b["wife_palace"],b["wenchang"],b["career_palace"],b["wenqu"]) == ("亥","亥","巳","卯")
    assert a["wife_clause"] and a["career_clause"] and b["wife_clause"] is False and b["career_clause"] is False

    counts, by_stem, both, yin, gui = enumerate_candidates()
    assert counts == {"gui_gold4_total":720, "gui_wife_clause":7, "gui_career_clause":5}
    assert by_stem == {"甲":0,"乙":0,"丙":2,"丁":0,"戊":3,"己":0,"庚":0,"辛":2,"壬":0,"癸":3}
    assert (len(both),len(yin),len(gui)) == (10,5,3)
    assert [(r["named_month"],r["hour_branch"],r["day"],r["ming"],r["shen"])
            for r in gui] == [(11,"子",d,"子","子") for d in (14,24,27)]
    assert [(r["year_stem"],r["named_month"],r["hour_branch"],r["day"])
            for r in yin if r["year_stem"]=="辛"] == [("辛",11,"午",3),("辛",11,"午",9)]
    return {
        "status":"E1_ARITHMETIC_AND_SAME_SOURCE_E2_RETROSPECTIVE_CONSTRAINT",
        "source_label_ink_visible":["张侍郎命","阴男","金四局"],
        "source_e2_clauses":["太陰文昌於妻宮","太陽文曲於官祿","癸生人會巨門"],
        "unrestricted_year_stems_after_two_clauses_count":len(both),
        "unrestricted_year_stems_counts":by_stem,
        "with_yin_male_count":len(yin),
        "with_same_source_gui_clause_count":len(gui),
        "fixed_gui_gold4_candidate_count":counts["gui_gold4_total"],
        "fixed_gui_wife_clause_count":counts["gui_wife_clause"],
        "fixed_gui_career_clause_count":counts["gui_career_clause"],
        "gui_candidates":[{"named_month":r["named_month"],"hour":r["hour_branch"],
                           "lunar_day":r["day"],"ming":r["ming"],"shen":r["shen"],
                           "ziwei":r["stars"]["紫微"]} for r in gui],
        "date_text_ink_high_resolution_verified":False,
        "fourteen_star_absolute_original_ink_verified":False,
        "source_is_independent_birth_record":False,
        "blind_test":False,
        "observation_gate":"S1_STAR_BRANCH_UNREAD",
        "next":"High-resolution double transcription of birthday and 命/身/文昌/文曲 labels"
    }

if __name__ == "__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
