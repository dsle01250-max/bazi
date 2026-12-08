"""Test deterministic label loss and the three-palace wine comparison."""

from collections import Counter, defaultdict
import json
from pathlib import Path
import sys


def classify(branch_groups, cycle):
    result = {}
    for label, group in branch_groups.items():
        for branch in group:
            if branch in result:
                raise ValueError(f"duplicate branch in partition: {branch}")
            result[branch] = label
    if set(result) != set(cycle):
        raise ValueError("partition does not cover the branch cycle")
    return result


def emotion_analysis(data):
    cycle = data["branch_cycle"]
    native = classify(data["six_emotion_pairs"], cycle)
    hanshu = classify(data["hanshu_pairs"], cycle)
    by_phase = defaultdict(Counter)
    for branch in cycle:
        by_phase[data["branch_phase"][branch]][native[branch]] += 1
    stages = data["huainan_three_stages"]
    phase_model = {emotion: stages[phase][:2]
                   for phase, emotion in data["phase_to_born_and_robust_emotion"].items()}
    phase_model.update({emotion: "".join(stages[p][2] for p in phases)
                        for emotion, phases in data["terminal_groups"].items()})
    reconstructed = classify(phase_model, cycle)
    model_agreements = sum(reconstructed[b] == native[b] for b in cycle)
    hanshu_agreements = sum(hanshu[b] == native[b] for b in cycle)
    best = sum(max(c.values()) for c in by_phase.values())
    return {"branch_to_emotion":native, "emotion_counts_by_fixed_phase":dict(by_phase),
            "fixed_phase_only_best_matching_branches":best,
            "four_triads_reconstruction_matches":model_agreements,
            "hanshu_six_pair_matches":hanshu_agreements,
            "huainanzi_earth_triad_not_consumed":stages["土"]}


def palace_wine_analysis(data):
    cycle = data["branch_cycle"]
    positions = classify(data["position_classes"], cycle)

    def at(index):
        return cycle[index % len(cycle)]

    groups = {palace:[] for palace in data["palace_anchor"]}
    for d in range(len(cycle)):
        matches = [(palace, at(cycle.index(anchor) - d))
                   for palace, anchor in data["palace_anchor"].items()
                   if positions[at(cycle.index(anchor) - d)] == "仲"]
        if len(matches) != 1:
            raise ValueError("the three native palace gates must partition the rotation set")
        palace, palace_ground = matches[0]
        marker = cycle.index(data["wine_marker"])
        ground = at(marker - d)
        ph = data["branch_phase"][ground]
        wrong_sky = at(marker + d)
        groups[palace].append({
            "offset":d, "palace_ground":palace_ground,
            "congkui_ground":ground, "ground_class":positions[ground], "ground_phase":ph,
            "xinjing_ripeness":data["xinjing_ripeness"][positions[ground]],
            "yinhe_taste":data["yinhe_wine_taste"][ph],
            "wrong_forward_read_branch":wrong_sky,
            "wrong_forward_read_class":positions[wrong_sky],
        })
    return groups


def require(condition, title):
    if not condition:
        raise RuntimeError(title)


def main(data):
    emotions = emotion_analysis(data)
    groups = palace_wine_analysis(data)
    yutang = groups["玉堂"]
    acid = data["manuscript_wine_lines"]["玉堂"]["taste"]
    inverse_acid = [row["offset"] for row in yutang if row["yinhe_taste"] == acid]
    stage_sets = {palace: sorted({r["ground_class"] for r in rows})
                  for palace, rows in groups.items()}
    require(emotions["fixed_phase_only_best_matching_branches"] == 6, "element-only ceiling")
    require(emotions["four_triads_reconstruction_matches"] == 12, "triad check")
    require(emotions["hanshu_six_pair_matches"] == 12, "source concordance")
    require(all(len(rows) == 4 for rows in groups.values()), "four rotations per palace")
    require(stage_sets == {"絳宮":["季"], "明堂":["仲"], "玉堂":["孟"]}, "inverse stage")
    require([r["wrong_forward_read_class"] for r in yutang] == ["季"] * 4,
            "reversed layer control")
    require(len(inverse_acid) == 1 and len({r["yinhe_taste"] for r in yutang}) == 4,
            "palace alone must not force a taste")
    return {
        "scope":"source tables and conditional comparison on a shared twelve-branch rotation",
        "historical_chart_count":0,
        "six_emotion_analysis":emotions,
        "palace_groups":groups,
        "ripeness_and_taste_as_written_in_manuscript":data["manuscript_wine_lines"],
        "congkui_ground_classes":stage_sets,
        "acid_offsets_only_if_adopting_yinhe_selector":inverse_acid,
        "palace_overlay_ripeness_status":{
            "絳宮":"conflict: 未熟 vs 無", "明堂":"compatible: 美熟 vs 已熟",
            "玉堂":"uncompared: manuscript specifies quantity and taste only",
        },
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    document = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(main(document["experiment_inputs"]), ensure_ascii=False, indent=2))
