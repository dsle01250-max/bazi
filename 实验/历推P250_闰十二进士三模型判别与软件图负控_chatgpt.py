#!/usr/bin/env python3
"""P250 evidence-gate audit: model predictions only, not Ming source proof."""
BR = "子丑寅卯辰巳午未申酉戌亥"
ST = "甲乙丙丁戊己庚辛壬癸"
TIGER = {"甲": 2, "己": 2, "乙": 4, "庚": 4,
         "丙": 6, "辛": 6, "丁": 8, "壬": 8, "戊": 0, "癸": 0}
WOOD = {"庚寅", "辛卯"}
GOLD = {"壬寅", "癸卯"}
def predict(y, month, hour="亥"):
    assert y in TIGER and 1 <= month <= 12 and hour in BR
    anchor = 2 + month - 1
    h = BR.index(hour)
    m, b = BR[(anchor-h)%12], BR[(anchor+h)%12]
    stem = ST[(TIGER[y]+BR.index(m)-2)%10]
    stem_branch = stem+m
    zone = "木三" if stem_branch in WOOD else "金四" if stem_branch in GOLD else "OTHER"
    sex = "陽男" if ST.index(y)%2==0 else "陰男"
    return m, b, stem_branch, sex, zone
rows = {"A": ("丙",12), "B": ("丙",1), "C": ("丁",1)}
want = {"A": ("寅","子","庚寅","陽男","木三"),
        "B": ("卯","丑","辛卯","陽男","木三"),
        "C": ("卯","丑","癸卯","陰男","金四")}
assert {k:predict(*v) for k,v in rows.items()} == want
for k,(y,month) in rows.items():
    print(k, "year_stem="+y,"operational_month="+str(month),
          "M/B/cycle=", predict(y,month))
assert predict("丙",12)[-1]==predict("丙",1)[-1]
assert predict("丁",1)[-1]!=predict("丙",1)[-1]
print("P250 E1 PASS: 3/3 prediction vectors. ORIGINAL CHART S1=0; BIRTH E3=0; FULL CHART E4=0; LINEAGE E5=OPEN")
print("Source-gate NEGATIVE CONTROL: 1993 software chart (PDF printed p466) is not historical plate.")
