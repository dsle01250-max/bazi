#!/usr/bin/env python3
# -*- coding:utf-8 -*-
"""J80: source-sensitive genealogy registry and visibility-window negative control.
E2 catalogues are *not* independently autopsied E3 manuscript readings.
Sources Guan Changlong 2019 contents; national NOPSS 2015 review; Songshi 996.
"""
import json
from math import lcm
CATALOG={
 "Guan2019_I":["P.3175","S.3287e","P.2255Vc","P.4711","P.2572b",
              "P.3277Ve","P.3416a","S.1815Va","S.5739Vc"],
 "Guan2019_II":["S.3724Va","S.3724Vc","S.11415V"],
 "Guan2019_III":["S.6258c"],
}
FUNCTION_LAYERS={
 "base_nayin":{"input":"sexagenary ganzhi","output":"five-element nayin"},
 "nayin_xingxing":{"input":"sexagenary ganzhi / nayin",
                   "output":"personality/behavioral formula"},
 "nayin_wuhe_wuli":{"input":"sexagenary ganzhi / nayin + day-selection condition",
                    "output":"five-unions/five-separations selection rules"},
}
# Preserve segments so that S.3724Va and S.3724Vc do not become two artefacts.
def physical_shelfmark(segment):
    name=segment.split(".")
    assert name[0] in ("S","P")
    digits=""
    for char in name[1]:
        if char.isdigit():digits+=char
        else:break
    return f"{name[0]}.{digits}"

def main():
    names={g:{physical_shelfmark(x) for x in seq} for g,seq in CATALOG.items()}
    assert [len(names[x]) for x in CATALOG]==[9,2,1],names
    all_sigla=set().union(*names.values())
    assert len(all_sigla)==12
    assert len(CATALOG["Guan2019_II"])==3 and len(names["Guan2019_II"])==2
    assert physical_shelfmark("S.3724Va")==physical_shelfmark("S.3724Vc")
    assert len(FUNCTION_LAYERS)==3 and len(CATALOG)==3
    # Editorial groups and functionality classes are different type spaces, not positional aliases!
    assert "Guan2019_I" not in FUNCTION_LAYERS
    # Only source-linked E2 *readings*, not all edited pressmarks, are historical observations.
    historical_readings=[
       {"source":"P.3175","text_element":"水","year_colophon":948,
        "same_object_occurrences":2,"evidence":"E2-transcription"},
       {"source":"S.612","text_element":"木","calendar_year":978,
        "same_object_adjacent_year_pair":True,"evidence":"E2-transcription"},
    ]
    assert len({x["source"] for x in historical_readings})==2
    assert sum(x["text_element"]=="水" for x in historical_readings)==1
    assert sum(x["text_element"]=="木" for x in historical_readings)==1
    # A year-table *printing window* length does not determine a code's joint period.
    # Historical publication widths: 877 (784..877 inclusive), 978=60, 996 decree=120.
    windows={"Tang877_imprint":877-784+1,"Song978_transcript":60,
             "Song996_edict":120}
    assert windows=={"Tang877_imprint":94,"Song978_transcript":60,
                     "Song996_edict":120}
    period=lcm(60,9)
    assert period==180 and all(n!=period for n in windows.values())
    assert all(1<=n<=period for n in windows.values())
    # H180 vs H60 cannot be distinguished by an observed same-ganzhi nayin alone.
    predicted={"804甲申":"水","864甲申":"水","805乙酉":"水","865乙酉":"水"}
    assert len(set(predicted.values()))==1
    # S.P.6 gender-palace field presence remains UNKNOWN, not 'False/absent'.
    gate={"field_known":False,"field_status":"UNVERIFIED","observed_cells":0}
    assert gate["observed_cells"]==0 and gate["field_status"]=="UNVERIFIED"
    print(json.dumps({"local_arithmetic":"PASS (catalog registry + negative controls)",
      "catalogue_textual_groups":len(CATALOG),
      "raw_section_labels":sum(len(x) for x in CATALOG.values()),
      "unique_physical_pressmarks_in_catalogue":len(all_sigla),
      "shelfmarks_by_catalogue_group":{k:sorted(v) for k,v in names.items()},
      "2015_functional_layers":FUNCTION_LAYERS,
      "E2_readings_two_independent_material_objects":historical_readings,
      "E3_verified_original_glyphs":0,
      "historical_publication_windows":windows,
      "theoretical_LCM_of_60_year_code_and_9_year_palace":period,
      "877_H60_H180_discriminator_gate":gate,
      "classification":"OPEN: Cannot infer historical H60/H180 from four predicted 水",
      "limits":["Pressmark appearances are not twelve independently read 甲申乙酉 cells",
       "2019 editorial 3 groups != NOPSS 2015 functional 3 categories",
       "S.3724Va and S.3724Vc refer to different sections of same physical manuscript",
       "P.3175 twice 水 = 1 physical object; S.612 two 木 = 1 object",
       "Print-year reach 94/60/120 != 180-year joint mathematical period",
       "Original 877 male/female palace column not confirmed",
       "2026 popular webpage '乙本' not mapped to a proven physical shelfmark"]},
      ensure_ascii=False,indent=2))
if __name__=="__main__":main()
