"""Reconstruct the local color selector and test competing reference frames."""

import json
from pathlib import Path
import sys


def role_phases(phase, generates, overcomes):
    return {
        "self": phase, "child": generates[phase], "wife": overcomes[phase],
        "ghost": next(key for key, value in overcomes.items() if value == phase),
        "mother": next(key for key, value in generates.items() if value == phase),
    }


def season_readings(data, selector):
    phase = "木"
    phases = role_phases(phase, data["generates"], data["overcomes"])
    rows = []
    for season, state in data["comparison_wood_states"].items():
        role = selector[state]
        colored_phase = phases[role]
        color = data["phase_colors"][colored_phase]
        native = data["native_wood_examples"].get(season)
        rows.append({"season": season, "state_from_comparison": state, "role": role,
                     "colored_phase": colored_phase, "derived_color": color,
                     "text_color": native, "matches": None if native is None else color == native})
    return rows


def matched_seasons(rows):
    return [row["season"] for row in rows if row["matches"] is True]


def compare_pairs(shending, dayi):
    for mapping in (shending, dayi):
        if len({row[0] for row in mapping.values()}) != len(mapping):
            raise ValueError("non-unique affinal pairs")
    dayi_by_pair = {pair: (site, color) for site, (pair, color) in dayi.items()}
    return [
        {"shending_direction": site, "pair": pair, "dayi_direction": dayi_by_pair[pair][0],
         "shending_color": color, "dayi_color_by_pair": dayi_by_pair[pair][1],
         "dayi_color_by_direction": dayi[site][1]}
        for site, (pair, color) in shending.items()
    ]


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def run(data):
    rows = season_readings(data, data["relation_by_state"])
    invariant = season_readings(data, dict.fromkeys(data["relation_by_state"], "self"))
    require(matched_seasons(rows) == ["春", "夏", "季夏"], "three original checks")
    require(matched_seasons(invariant) == ["春"], "fixed-color negative control")
    require([r["season"] for r in rows if r["matches"] is False] == ["冬"],
            "the winter counterexample must survive")

    pairs = compare_pairs(data["shendingjing_wife_pairs_by_direction"],
                          data["dayi_wife_pairs_by_direction"])
    same_site = sum(r["shending_direction"] == r["dayi_direction"] for r in pairs)
    same_color_by_pair = sum(r["shending_color"] == r["dayi_color_by_pair"] for r in pairs)
    same_color_by_site = sum(r["shending_color"] == r["dayi_color_by_direction"] for r in pairs)
    require((same_site, same_color_by_pair, same_color_by_site) == (0, 0, 4),
            "pair-versus-site controls")
    nlc = data["nlc_v01_stem_gloss"]
    lingxia = data["lingxia_v10_stem_colors_provisional_ji_glyph"]
    differences = [{"stem": stem, "nlc_v01": color, "lingxia_v10": lingxia[stem]}
                   for stem, color in nlc.items() if lingxia[stem] != color]
    require([r["stem"] for r in differences] == ["己", "辛"], "separate stem tables")

    return {
        "scope": "source example subroutine and comparison tables; not a full chart",
        "dayi_position_by_same_affinal_pair": pairs,
        "same_affinal_pair_count": len(pairs),
        "same_pair_at_same_direction": same_site,
        "same_color_by_pair": same_color_by_pair,
        "same_color_by_direction": same_color_by_site,
        "stem_table_differences_provisional_ji": differences,
        "native_examples_and_computed_autumn": rows,
        "computed_autumn_used_in_fit": False,
        "state_gate_native_matches": matched_seasons(rows),
        "fixed_color_negative_control_native_matches": matched_seasons(invariant),
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    document = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(run(document["experiment_inputs"]), ensure_ascii=False, indent=2))
