#!/usr/bin/env python3
"""J158: cross-paper concordance and ambiguous adoption flags.
Source A: Ogawa Kiyohiko, Tenmon Geppo 35(8), 1942 p94 Table B.
Source B: Takesako Shinobu, Futian Rekihou no Fukugen, p29 Table 13.
B does not prove A's historical anomalies arose from Futian.
"""
from dataclasses import dataclass

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
cycle=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]
@dataclass(frozen=True)
class Row:
    year:int
    month:int
    old:str
    late:str
    in_1942:bool
    # Which 1942 reference TABLE B columns gave the later +1 date?
    # 1018: Kowa Tsureki, Sansei Soran, Benran;
    # four other 1942 matching entries: Benran only.
    later_columns:tuple[str,...]
rows=[
 Row(1018,10,"己丑","庚寅",True,("通暦","三正","便覧")),
 Row(1026,9,"癸卯","甲辰",True,("便覧",)),
 Row(1030,1,"甲寅","乙卯",True,("便覧",)),
 Row(1034,8,"丁巳","戊午",True,("便覧",)),
 Row(1037,4,"癸卯","甲辰",True,("便覧",)),
 Row(1063,10,"戊辰","己巳",False,()),
 Row(1082,5,"辛巳","壬午",False,()),
]
assert len(rows)==7
assert sum(x.in_1942 for x in rows)==5
assert sum(x.in_1942 and x.later_columns==("便覧",) for x in rows)==4
assert [x.year for x in rows if x.in_1942 and "通暦" in x.later_columns]==[1018]
assert all((cycle.index(x.late)-cycle.index(x.old))%60==1 for x in rows)
for row in rows: print(row.year,row.month,row.old,row.late,"1942 table:",row.later_columns if row.in_1942 else "NO MATCH")
print("H1/Futian and H2/calendar-rule-adjustment can BOTH yield +1 day.")
print("Observed +1 dates DO NOT uniquely identify mechanism or nationwide enactment.")
print("Historical manuscript execution, monthly lengths, and new-moon times still OPEN.")
