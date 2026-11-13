#!/usr/bin/env python3
# -*- coding:utf-8 -*-
"""J81 provenance and independent-witness controls (Python stdlib only).
E2: Nishida Ai 2017 Kyoto University, S.3724 + S.11415 conjoin.
E2: Zhang Xiaoyan 2025 Fudan, P.3175 vs S.3724Va 庚午辛未土 line.
E2: P.3175 948 甲申乙酉水, S.612 978 甲申乙酉木.
E3 manuscript autopsy and target S3724/S6258甲申乙酉 still OPEN.
"""
import json
from collections import defaultdict

CATALOGUE={
  "I":["P.3175","S.3287e","P.2255Vc","P.4711","P.2572b",
       "P.3277Ve","P.3416a","S.1815Va","S.5739Vc"],
  "II":["S.3724Va","S.3724Vc","S.11415V"],
  "III":["S.6258c"],
}

def pressmark(x):
    a,b=x.split(".")
    digits=""
    for c in b:
        if c.isdigit(): digits+=c
        else:break
    return a+"."+digits

def build_components():
    names=sorted({pressmark(x) for sections in CATALOGUE.values() for x in sections})
    parent={n:n for n in names}
    def root(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    def union(x,y):
        parent[root(y)]=root(x)
    union("S.3724","S.11415") # CONFIRMED join in Nishida 2017, p135
    components=defaultdict(list)
    for x in names:
        components[root(x)].append(x)
    assert len(names)==12 and len(components)==11
    assert sorted(components[root("S.3724")])==["S.11415","S.3724"]
    assert len(CATALOGUE["II"])==3 # 3 section sigla, but only 1 joined original unit
    assert len({root(pressmark(x)) for x in CATALOGUE["II"]})==1
    return names,dict(components)

def main():
    names,units=build_components()
    P="庚午辛未土灶中土不畏事熟谨煞夫" # Zhang 2025 quoting Guan 2019 p1323
    S="庚午辛未土灶忠土不畏事熟谨煞夫" # Zhang 2025 quoting Guan 2019 p1327
    assert len(P)==len(S)
    differences=[{"pos_1based":i+1,"P3175":a,"S3724Va":b}
                 for i,(a,b) in enumerate(zip(P,S)) if a!=b]
    assert len(differences)==1 and differences[0]["P3175"]=="中"
    assert differences[0]["S3724Va"]=="忠"
    assert S.replace("灶忠","灶中")==P
    # Distinguish actual recorded row: 庚午辛未土 from *unread* target 甲申乙酉.
    parallel_row="庚午辛未"
    target_row="甲申乙酉"
    assert parallel_row!=target_row
    actual_target_E2={"P.3175":"水","S.612":"木"}
    unknown_target_sigla=["S.3724Va","S.3724Vc","S.11415V","S.6258c"]
    assert len(actual_target_E2)==2
    assert all(pressmark(x) not in actual_target_E2 for x in unknown_target_sigla)
    assert len({pressmark(x) for x in unknown_target_sigla})==3
    print(json.dumps({
      "status":"PASS: local manuscript-provenance graph and parallel-line tests",
      "section_sigla_count":sum(map(len,CATALOGUE.values())),
      "unique_catalogue_shelfmarks":len(names),
      "reconstructed_units_after_confirmed_join_only":len(units),
      "other_joins_exist":"UNKNOWN: 11 is upper bound after known conjoin",
      "confirmed_joined_unit":["S.3724","S.11415"],
      "P3175_S3724Va_parallel_row":parallel_row,
      "parallel_normalized_single_character_difference":differences,
      "reading_of_甲申乙酉_in_independent_E2_objects":actual_target_E2,
      "reading_of_甲申乙酉_in_new_joined_or_group_III":"UNKNOWN",
      "missing_target_row_segments":unknown_target_sigla,
      "E3_glyphs_autopsied":0,
      "877_S_P6_male_female_palace_field":"UNKNOWN",
      "limits":["The P3175/S3724Va parallel row is 庚午辛未, NOT 甲申乙酉",
                "One hand/collation argument does not prove direct text copying",
                "A confirmed codicological join converts two shelfmarks into one original manuscript",
                "Four catalogue segments cannot count as four independently read target fields",
                "E4 technology transmission / E5 common global ancestor remain unproven"]},
      ensure_ascii=False,indent=2))

if __name__=="__main__":main()
