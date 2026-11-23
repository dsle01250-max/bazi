#!/usr/bin/env python3
"""P253: joint great/small decade fingerprint of ITEM-A "Jinshi zhi ming".
All outputs are CONDITIONAL E1, not a Ming plate verification.
Source transcriptions are E2; the original plate and its identity are NOT seen.
"""
ST = "甲乙丙丁戊己庚辛壬癸"
BR = "子丑寅卯辰巳午未申酉戌亥"
NAYIN30 = (
    "海中金","炉中火","大林木","路旁土","剑锋金","山头火","涧下水","城头土",
    "白蜡金","杨柳木","泉中水","屋上土","霹雳火","松柏木","长流水",
    "沙中金","山下火","平地木","壁上土","金箔金","覆灯火","天河水",
    "大驿土","钗钏金","桑柘木","大溪水","沙中土","天上火","石榴木","大海水"
)
assert len(NAYIN30) == 30
JIAZI = [ST[i % 10] + BR[i % 12] for i in range(60)]
NAYIN = {jz: NAYIN30[i // 2] for i, jz in enumerate(JIAZI)}
TIGER = {"甲":"丙", "己":"丙", "乙":"戊", "庚":"戊",
         "丙":"庚", "辛":"庚", "丁":"壬", "壬":"壬",
         "戊":"甲", "癸":"甲"}
SMALL_START = {"寅":"辰","午":"辰","戌":"辰",
               "申":"戌","子":"戌","辰":"戌",
               "巳":"未","酉":"未","丑":"未",
               "亥":"丑","卯":"丑","未":"丑"}
def advance(branch, steps):
    return BR[(BR.index(branch) + steps) % 12]
def palace_pillar(year_stem, ming_branch):
    # Five-Tiger stems advance +11 positions from 寅 to 丑, NOT -1.
    delta = (BR.index(ming_branch) - BR.index("寅")) % 12
    s = ST[(ST.index(TIGER[year_stem]) + delta) % 10]
    return s + ming_branch
def wood3(year_stem, ming_branch):
    return NAYIN[palace_pillar(year_stem, ming_branch)].endswith("木")
def small_pair(y_branch, direction=1, age0=1):
    s = SMALL_START[y_branch]
    return (advance(s,direction*(29-age0)),
            advance(s,direction*(30-age0)))
def allowed(large_shift=0, small_direction=1, age0=1):
    results = []
    big_only = []
    for y in JIAZI:
        stem, branch = y
        if ST.index(stem) % 2:  # E2 ITEM-A says 阳男
            continue
        for ming in BR:
            if not wood3(stem,ming):
                continue
            # Wood-3 first decade 3-12; ages 29 and 30 both third decade.
            if advance(ming, large_shift + 2) != "辰":
                continue
            big_only.append((y, ming))
            if small_pair(branch, small_direction, age0) == ("寅","卯"):
                results.append((y, ming))
    return big_only, results
print("P253 E1 conditional | source says 阳男木三局 29/30大限辰 小限寅卯")
for label,shift in (("R0-M-first",0),("R1-parent-first",1),("NEG-brother-first",-1)):
    big, both = allowed(shift)
    print(label, "big_only",len(big),"both",len(both),both)
    if label == "R0-M-first":
        assert both == [("丙子","寅"),("丙申","寅"),("丙辰","寅")]
    elif label == "R1-parent-first":
        assert both == [("壬申","丑"),("壬辰","丑"),("壬子","丑")]
    else:
        assert both == [("丙子","卯"),("丙申","卯"),("丙辰","卯")]
assert small_pair("申") == ("寅","卯")
print("SMALL 申-year starting 戌: 29/30 ->", small_pair("申"))
assert all(small_pair(b, -1) != ("寅","卯") for b in BR)
print("NEG small reverse 29寅->30卯: 0/12 branch groups; reversed pair possible at 巳酉丑 only")
assert {b for b in BR if small_pair(b,-1) == ("卯","寅")} == set("巳酉丑")
assert palace_pillar("壬","丑") == "癸丑" and NAYIN["癸丑"] == "桑柘木"
assert palace_pillar("丙","寅") == "庚寅" and NAYIN["庚寅"] == "松柏木"
assert palace_pillar("丙","丑") == "辛丑" and NAYIN["辛丑"] == "壁上土"
for first_age in (0, 1, 2):
    _, survivors = allowed(large_shift=0,small_direction=1,age0=first_age)
    print("SENSITIVITY first_age=",first_age,"R0-both",len(survivors))
    assert len(survivors) == (3 if first_age==1 else 0)
print("E1 PASS: 60-JIAZI x 12 Ming; conditional R0 and R1 each 3 survivors at small-first-age=1.")
print("E2: ITEM-A identity with Tan Bing 1536 leap-12 NOT VERIFIED.")
print("S1(original Jinshi plate)=0 E3(birth)=0 E4(full ancient chart)=0 E5(lineage)=OPEN")
