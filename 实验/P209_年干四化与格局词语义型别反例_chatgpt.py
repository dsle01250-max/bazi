#!/usr/bin/env python3
"""P209 semantic gate. An evaluative phrase is not automatically a natal HuaJi operator.

The external woodblock readings are C2 secondary reports and must not be promoted
to S1 firsthand glyph checks or independently verified historical chart usage.
"""
import json
ROLES = ("化祿", "化權", "化科", "化忌")
TABLES = {
    "WK3_E2": {"丁": ("太陰", "天同", "天機", "巨門"), "庚": ("太陽", "武曲", "太陰", "天同")},
    "S7_E2_EXTERNAL": {"丁": ("太陰", "天同", "天機", "巨門"), "庚": ("太陽", "武曲", "天同", "天相")}
}
def role(table, stem, star):
    stars = TABLES[table][stem]
    return ROLES[stars.index(star)] if star in stars else "此年无四化指派"
def check_text(asserted_star, asserted_year, asserted_role, semantic_type):
    if semantic_type not in ("NATAL_YEAR_RULE", "LITERARY_JUDGMENT", "FLOWING_YEAR_LAYER"):
        raise ValueError("UNKNOWN_SEMANTIC_TYPE")
    if semantic_type != "NATAL_YEAR_RULE":
        return "NOT_ELIGIBLE_TO_EQUATE_WITH_NATAL_TRANSFORM"
    return {table: role(table, asserted_year, asserted_star) == asserted_role for table in TABLES}
def run():
    assert role("WK3_E2","丁","天同")==role("S7_E2_EXTERNAL","丁","天同")=="化權"
    assert role("WK3_E2","丁","巨門")==role("S7_E2_EXTERNAL","丁","巨門")=="化忌"
    assert role("WK3_E2","庚","天同")=="化忌"
    assert role("S7_E2_EXTERNAL","庚","天同")=="化科"
    assert role("S7_E2_EXTERNAL","庚","天相")=="化忌"
    forced = check_text("天同","丁","化忌","NATAL_YEAR_RULE")
    assert forced == {"WK3_E2":False,"S7_E2_EXTERNAL":False}
    for typ in ("LITERARY_JUDGMENT","FLOWING_YEAR_LAYER"):
        assert check_text("天同","丁","化忌",typ)=="NOT_ELIGIBLE_TO_EQUATE_WITH_NATAL_TRANSFORM"
    assert "化忌" not in ("庚生人不宜","天同庚生人不宜")
    return {
      "status":"PASS_E1_SEMANTIC_GATES",
      "natal_Ding_Tiantong":"化權",
      "natal_Ding_Jumen":"化忌",
      "natal_Geng_Tiantong":{"WK3_E2":"化忌","S7_E2_external_report":"化科"},
      "forced_Ding_Tiantong_HuaJi_reinterpretation":forced,
      "without_scope_disambiguation":"NOT_ELIGIBLE_TO_EQUATE_WITH_NATAL_TRANSFORM",
      "witness_gate":{
        "Ming_Geng_glyph":"C2_EXTERNAL_PRINT_READING_NOT_OWN_S1",
        "Ming_Xu_Tiantong_glyph":"C2_EXTERNAL_PRINT_READING_NOT_OWN_S1",
        "Korean_original_glyph":"UNREAD",
        "IA_target_page":"NOT_OPENED",
        "original_historic_role_marked_chart":"NOT_FOUND",
        "E3_independent_real_births":0,"E4_historic_usage":"OPEN","E5_lineage":"OPEN"
      }
    }
if __name__ == "__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
