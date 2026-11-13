#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J79 audit of historical witness independence and identification gates.

E2 transcriptions:
P.3175 (c. 948 colophon) records 甲申乙酉水 twice in ONE manuscript.
S.612 (978) records 925乙酉木 and 924甲申木 in ONE manuscript.
S.P.6 (877) year table covers 784-877; sex-palace column existence UNVERIFIED.
No actual manuscript glyph is autopsied (E3 OPEN). All scenarios are synthetic.
"""
import json
from math import lcm
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"

def gz(y):
    k=(y-1984)%60
    return STEMS[k%10]+BRANCHES[k%12]

def wrap9(x):return (x-1)%9+1
def h180(y):return wrap9(980-y),wrap9(y-977)
def h60(y):return h180(784+(y-784)%60)

def classify_877(observed_palaces):
    # Never use a model prediction as an "observed" historical manuscript field.
    for y1,y2 in ((804,864),(805,865)):
        if y1 not in observed_palaces or y2 not in observed_palaces:continue
        a=observed_palaces[y1]; b=observed_palaces[y2]
        if not {"male","female","source_page","transcription_basis"} <= set(a):continue
        if not {"male","female","source_page","transcription_basis"} <= set(b):continue
        va=(a["male"],a["female"]); vb=(b["male"],b["female"])
        assert all(1<=x<=9 for x in va+vb)
        diff=((vb[0]-va[0])%9,(vb[1]-va[1])%9)
        return {"tested_pair":[y1,y2],"mod9_difference":diff,
            "classification":("H180" if diff==(3,6) else
                              "H60" if diff==(0,0) else "NEITHER"),
            "quality":"E2/E3 depends on actual source_page and verification"}
    return {"classification":"OPEN","reason":"No paired actual 877 male/female palace rows verified"}

def main():
    assert gz(948)=="戊申" and gz(924)==gz(984)=="甲申"
    assert gz(925)=="乙酉"
    assert lcm(60,9)==180
    assert h180(804)==(5,7) and h180(864)==(8,4)
    assert h60(804)==h60(864)==(5,7)
    assert h180(805)==(4,8) and h180(865)==(7,5)
    assert h60(805)==h60(865)==(4,8)
    assert (h180(864)[0]-h180(804)[0])%9==3
    assert (h180(864)[1]-h180(804)[1])%9==6
    witnesses={
        "P.3175":{"dated_colophon_year":948,"element":"水","occurrences":2},
        "S.612":{"dated_almanac_year":978,"element":"木","years":[924,925]},
        "S.P.6":{"dated_almanac_year":877,"nayin_target_cells":None,
                  "sex_palace_columns_verified":False},
    }
    assert len(witnesses)==3
    assert witnesses["P.3175"]["occurrences"]==2  # one object not 2 independent manuscripts
    assert witnesses["P.3175"]["element"]!=witnesses["S.612"]["element"]
    assert classify_877({})["classification"]=="OPEN"
    # Even 4 observed nakyin values do NOT supply a gender-palace measurement.
    nakyin_only={y:{"nayin":"水"} for y in (804,805,864,865)}
    assert classify_877(nakyin_only)["classification"]=="OPEN"
    def fake(vals):
        return {y:{"male":m,"female":f,"source_page":"SYNTHETIC",
                    "transcription_basis":"SYNTHETIC"} for y,(m,f) in vals.items()}
    assert classify_877(fake({804:h180(804),864:h180(864)}))["classification"]=="H180"
    assert classify_877(fake({804:h60(804),864:h60(864)}))["classification"]=="H60"
    assert classify_877(fake({804:(5,7),864:(4,8)}))["classification"]=="NEITHER"
    print(json.dumps({"E1":"PASS local synthetic controls and manuscript independence accounting",
       "E2_independent_material_witnesses_for_jiashen_yiyou":[
         {"shelfmark":"P.3175","year":948,"recorded":"水","two_occurrences_same_object":True},
         {"shelfmark":"S.612","year":978,"recorded":"木","two_consecutive_annual_rows_same_nayin_pair":True}],
       "E3_original_manuscript_glyphs":"OPEN",
       "S.P.6_877_palace_columns":"UNVERIFIED",
       "S.P.6_actual_palace_observations":0,
       "nayin_only_classification":classify_877(nakyin_only),
       "model_predictions_not_historical_observations":{
           "804_H180":h180(804),"864_H180":h180(864),
           "804_H60":h60(804),"864_H60":h60(864)},
       "S3724v_S6258_second_recension_identity":"UNVERIFIED",
       "constraints":["The 2026 A/B composite is not two independently confirmed originals",
           "948 source attribution P.3175 text E2; year comes from colophon, not UI dynasty tag",
           "H60/H180 cannot be decided without original male/female palace fields"],
       },ensure_ascii=False,indent=2))

if __name__=="__main__": main()
