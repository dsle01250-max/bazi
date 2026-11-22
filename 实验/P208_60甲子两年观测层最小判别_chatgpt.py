#!/usr/bin/env python3
"""P208: projection-based identifiability of four conditional DIGITAL text profiles.

These are NOT four manuscript-verified historical algorithms.
By 'roles', require explicit QY branch positions, HuaJi target name, HuaKe target
name, and ShenZhu star-name annotation; seeing both stars at their ordinary
palace positions does NOT identify their distinct Hua/身主 assignments.
"""
from itertools import combinations
from collections import Counter
import json

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
YEARS = tuple(STEMS[i % 10] + BRANCHES[i % 12] for i in range(60))
PROFILES = {
    "WK3": ("亥戌", "天同", "天府", "文昌"),
    "S7": ("亥酉", "天相", "天府", "文昌"),
    "JIELAN": ("亥酉", "天同", "左辅", "文昌"),
    "KR_SECONDARY": ("亥酉", "天同", "左辅", "文曲"),
}

def observable(profile, year, level="roles"):
    g, b = year
    qy, geng_ji, ren_ke, shen = PROFILES[profile]
    if level == "main14":
        return ("_",)
    if level == "positions_only":
        # All four are assumed to have the same 14 core stars. Role targets do
        # not move those stars. FireBell is NOT admitted until original text checked.
        return (qy if g in "丙丁" else "_",)
    if level not in ("roles", "no_shenzhu"):
        raise ValueError("UNKNOWN_OBSERVATION_LEVEL")
    return (
        qy if g in "丙丁" else "_",
        geng_ji if g == "庚" else "_",
        ren_ke if g == "壬" else "_",
        shen if b in "辰戌" and level == "roles" else "_",
    )

def partition(years, level="roles"):
    result = {
        name: tuple(v for y in years for v in observable(name, y, level))
        for name in PROFILES
    }
    return len(set(result.values())), result

def category(year):
    g, b = year
    main = "Q" if g in "丙丁" else "G" if g == "庚" else "R" if g == "壬" else "O"
    return main + ("S" if b in "辰戌" else "")

def run():
    assert len(YEARS) == len(set(YEARS)) == 60
    assert YEARS[53] == "丁巳" and YEARS[46] == "庚戌" and YEARS[8] == "壬申"
    assert "壬辰" in YEARS
    assert partition(("庚戌","壬辰"))[0] == 4
    assert partition(("丁巳","庚戌"))[0] == 4
    singles = tuple(y for y in YEARS if partition((y,))[0] == 4)
    pairs = tuple((a,b) for a,b in combinations(YEARS,2) if partition((a,b))[0] == 4)
    assert len(singles) == 0 and len(pairs) == 84
    n_unique = {level: partition(YEARS,level)[0] for level in
                ("roles","no_shenzhu","positions_only","main14")}
    assert n_unique == {"roles":4,"no_shenzhu":3,"positions_only":2,"main14":1}
    assert partition(("庚戌","壬辰"),"positions_only")[0] == 1
    pair_types = Counter("/".join(sorted((category(a),category(b)))) for a,b in pairs)
    assert sum(pair_types.values()) == 84
    return {
        "status":"PASS_CONDITIONAL_E1_ONLY",
        "legal_sexagenary_years":len(YEARS),
        "one_year_separators":len(singles),
        "two_year_combinations_total":1770,
        "two_year_four_profile_separators":len(pairs),
        "pair_type_counts":dict(sorted(pair_types.items())),
        "canary":list(("庚戌","壬辰")),
        "canary_role_signatures":partition(("庚戌","壬辰"))[1],
        "max_classes_all_60_years_by_observation_level":n_unique,
        "gates":{
            "S7_shenzhu":"E2_VERIFIED",
            "JIELAN_ming_print_original":"UNREAD",
            "KOREA_shenzhu":"SECONDARY_CANDIDATE_UNREAD_ORIGINAL",
            "NANYANG_geng_original":"UNREAD",
            "ancient_role_annotated_case":"NONE",
            "E3_independent_historical_births":0,
            "E4_historical_adoption":"OPEN",
            "E5_lineage":"OPEN"
        }
    }

if __name__ == "__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
