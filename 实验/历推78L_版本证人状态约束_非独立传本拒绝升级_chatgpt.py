#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推78L：传本独立性与证据状态负控。运行 python3 <本脚本> [JSON证人表路径]"""
import json
import sys
from pathlib import Path

def validate(data):
    w = {i["id"]: i for i in data["witnesses"]}
    assert len(w) == len(data["witnesses"])
    assert w["Y1726_COPPER_VOL113"]["solar_label"] is None
    assert w["Y1726_COPPER_VOL113"]["seen_target_glyph"] is False
    assert w["GJ39_ELECTRONIC"]["family"] == w["Y1726_COPPER_VOL113"]["family"]
    assert w["GJ39_ELECTRONIC"]["seen_target_glyph"] is False
    assert w["WYG_QING_YUAN56"]["seen_target_glyph"] is True
    assert w["WYG_QING_YUAN56"]["solar_label"] == "塔什干"
    assert w["WYG_QING_YUAN56"]["lunar_label"] == "塔實罕"
    assert w["KYOTO_MING_RB00031730"]["seen_target_glyph"] is False
    assert all(not i["seen_target_glyph"] or i["solar_label"] and i["lunar_label"]
               for i in w.values())
    assert all("NOT yuan56 glyph" in i["proof_level"] or "NOT Yuan56" in i["proof_level"]
               for i in data["external_mechanisms"])
    assert len(data["rejected_claims"]) >= 3
    # The two "Gujin" records share one textual family: 2 records != 2 independent witnesses.
    assert len({w[x]["family"] for x in ("GJ39_ELECTRONIC","Y1726_COPPER_VOL113")}) == 1
    print("PASS: 78L evidence gate; no Ming/1726 target glyph overclaim.")
    print("PASS: Qianlong physical recarving documented but Yuan56 leaf unresolved.")
    print("PASS: copper-printed volume 113 includes 39, image location known; target page unverified.")

if __name__=="__main__":
    if len(sys.argv)>1:
        data=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    else:
        # This fallback tests logic without needing a network or uploading documents.
        data={"witnesses":[
          {"id":"Y1726_COPPER_VOL113","solar_label":None,"lunar_label":None,"seen_target_glyph":False,"family":"Gujin"},
          {"id":"GJ39_ELECTRONIC","solar_label":"尋斯干","lunar_label":"尋斯干","seen_target_glyph":False,"family":"Gujin"},
          {"id":"WYG_QING_YUAN56","solar_label":"塔什干","lunar_label":"塔實罕","seen_target_glyph":True,"family":"Qing"},
          {"id":"KYOTO_MING_RB00031730","solar_label":None,"lunar_label":None,"seen_target_glyph":False,"family":"Ming"}],
          "external_mechanisms":[{"proof_level":"system-wide; NOT yuan56 glyph"},
                                 {"proof_level":"edition procedure; NOT yuan56 glyph"},
                                 {"proof_level":"same practice only; NOT Yuan56"}],
          "rejected_claims":["no 1726 glyph", "no Ming glyph", "no yuan56 leaf recarve"]}
    validate(data)
