#!/usr/bin/env python3
"""J153: strict negative control on seven exceptional Futian calendar months.
Source: Takesako, 'Futian rekiho no fukugen', Mathematical History 223,
printed p29 table 13. This is a check of the author's TRANSCRIPTION,
NOT re-computation of either historical calendar from primary constants.
"""
TABLE=[
(1018,10,"己丑","庚寅","四大"),
(1026,9,"癸卯","甲辰","四大"),
(1030,1,"甲寅","乙卯",""),
(1034,8,"丁巳","戊午","四大"),
(1037,4,"癸卯","甲辰",""),
(1063,10,"戊辰","己巳",""),
(1082,5,"辛巳","壬午","")]
stems="甲乙丙丁戊己庚辛壬癸"
branches="子丑寅卯辰巳午未申酉戌亥"
cycle=[stems[i%10]+branches[i%12] for i in range(60)]
assert len(cycle)==len(set(cycle))==60
assert len(TABLE)==7
for year,month,old,new,reason in TABLE:
    assert (cycle.index(new)-cycle.index(old))%60==1,(year,month)
assert sum(reason=="四大" for *_,reason in TABLE)==3
# Published sample counts, not independently reconstructed ancient dates.
published_differing_998_1020=8
published_shomyo_selected_998_1020=8
published_differing_950_1300=404
published_futian_selected_950_1300=7
assert published_shomyo_selected_998_1020==published_differing_998_1020
assert published_futian_selected_950_1300==len(TABLE)
print("7/7 listed Futian month-stems are +1 day from Senmyo stems")
print("3/7 rows annotated to avoid four consecutive large months")
print("8/8 differing months in 998–1020 sample selected Senmyo per article")
print("404 differing months in 950–1300, only 7 adjudicated Futian in 1992 reference")
print("ALL stats are author-sourced secondary data: manuscript/algorithm audit OPEN")
