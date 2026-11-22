#!/usr/bin/env python3
# coding: utf-8
"""P230: independent arithmetic audit of Xingxue Dacheng translation/reflection.
Sources: E2 editions of vols 1,3,6,10,11. Not independently read ancient ink.
The solar/moon natal algorithms are conditional prose formalizations, not an
attested precision ancient ecliptic-ascendant program.
"""
from decimal import Decimal
import json
B="子丑寅卯辰巳午未申酉戌亥"
j=B.index
def T(m,g):return(g+3-m)%12
def K(g):return(3-g)%12
ADD=[("亥","申"),("子","酉"),("丑","戌"),("寅","亥"),
     ("戌","未"),("卯","子"),("酉","午"),("辰","丑"),
     ("申","巳"),("未","辰"),("午","卯"),("巳","寅")]
PASS=[("未","申"),("午","酉"),("巳","戌"),("辰","亥"),
      ("申","未"),("卯","子"),("酉","午"),("寅","丑"),
      ("戌","巳"),("亥","辰"),("子","卯"),("丑","寅")]
assert len(ADD)==len(PASS)==12
assert len({b for _,b in ADD})==12 and len({b for _,b in PASS})==12
assert all(T(0,j(g))==j(u) for u,g in ADD)
assert all(K(j(g))==j(u) for u,g in PASS)
EX={
"卷十命子_子下卯上":("子","子","卯"),
"卷十一命辰_辰下卯上":("辰","辰","卯"),
"卷十一命辰_卯下寅上":("辰","卯","寅"),
"王待制_命辰_寅下丑上":("辰","寅","丑"),
"卷十一命丑_寅下辰上":("丑","寅","辰")}
assert all(T(j(m),j(g))==j(u) for m,g,u in EX.values())
same=[(m,g) for m in range(12) for g in range(12) if T(m,g)==K(g)]
assert len(same)==12
assert sum(T(m,g)!=K(g) for m in range(12) for g in range(12))==132
assert all(K(K(g))==g for g in range(12))
assert all(K(T(0,K(g)))==(g-3)%12 for g in range(12))
def ming(S,H):return(S+3-H)%12
def shen(L,H):return(L+9-H)%12
assert all((shen(L,H)-ming(S,H))%12==(L-S+6)%12
 for S in range(12) for L in range(12) for H in range(12))
actual_sums=2*Decimal("30.4380")+10*Decimal("30.4379")
claimed=Decimal("365.2050")
assert actual_sums==Decimal("365.2550") and actual_sums-claimed==Decimal("0.0500")
print(json.dumps({
"status":"PASS_E1_PUBLISHED_TRANSCRIPTION_ARITHMETIC_NOT_ANCIENT_S1",
"historical_add_table_hits":len(ADD),"historical_tongguan_hits":len(PASS),
"additional_historical_working_examples":len(EX),
"T_vs_K_same_in_144":len(same),"T_vs_K_different_in_144":144-len(same),
"natal_辰_lower_卯":{"T":B[T(j("辰"),j("卯"))],"K":B[K(j("卯"))]},
"Wang_甲申_year_not_fixed":{"natal":"辰","planet":"金","ground":"寅",
 "upper":B[T(j("辰"),j("寅"))]},
"Zheng_壬辰_year_not_fixed":{"natal":"丑","ground":"寅",
 "upper":B[T(j("丑"),j("寅"))]},
"conditional_sun_moon_anchors":{"Sun_to":"卯","Moon_to":"酉",
 "delta_formula":"(shen-ming)%12=(Moon-Sun+6)%12",
 "exhaustive_checks":1728,"historical_authorship_specificity":"UNRESOLVED"},
"historical_centimal_units":{"two_sectors": "30.4380","ten_sectors":"30.4379",
 "sum_ancient_degrees":str(actual_sums),"printed_total":str(claimed),
 "difference_ancient_degrees":str(actual_sums-claimed),
 "possible_20_to_25_fen_glyph":"S1_NOT_READ"},
"identifiability_Xing_full_12_rulers":"OPEN",
"frozen_7_Jiawu_stars":"UNCHANGED_INCONCLUSIVE",
"S1_disputed_ancient_original":0,"E3_true_historical_birth":0,
"E4_true_historical_natal_chart":0,"E5_specific_Xing_Arabic_transmission":"OPEN",
"remote_CI":"NOT_RUN"},ensure_ascii=False,indent=2))
