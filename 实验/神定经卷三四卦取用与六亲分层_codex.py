"""Replay four source examples; do not turn a shared result into a unique algorithm."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def run(doc, model, prior, zhiyi, frozen, ops):
    cfg = model["experiment_inputs"]
    ring, stem_order = cfg["branch_cycle"], "甲乙丙丁戊己庚辛壬癸"
    element = cfg["element_by_branch"] | cfg["element_by_stem"] | {"辛":"金"}
    beats = cfg["overcomes"]
    generates = dict(zip("木火土金水", "火土金水木", strict=True))
    fixed_officer = {o["name"]:o["element"] for o in prior["officers"]}
    pairs = {c["id"]:c["transmission_labels"] for c in [*prior["examples"], prior["separate_reading"]]}
    require(zhiyi["case"]["written_lessons"] == doc["cases"][2]["normalized_lessons"],
            "a normalized reading is not a new glyph claim")

    def kin(key, val):
        if key == val:
            return "兄弟"
        if generates[val] == key:
            return "父母"
        if generates[key] == val:
            return "子孫"
        return "妻財" if beats[key] == val else "官鬼"

    out = []
    for c in doc["cases"]:
        day_stem, day_branch = c["day"]
        board = ops["board_for"](ring, c["general"], c["hour"])
        lessons = ops["four_lessons"](board, day_stem, doc["stem_seats"][day_stem], day_branch)
        low = [[i,u] for i,(u,d) in enumerate(lessons,1) if beats[element[d]] == element[u]]
        high = [[i,u] for i,(u,d) in enumerate(lessons,1) if beats[element[u]] == element[d]]
        candidates = low or high
        like = [u for i,u in candidates if ring.index(u) % 2 == stem_order.index(day_stem) % 2]
        survivors = like if len(candidates) > 1 and like else [u for i,u in candidates]
        require(["".join(x) for x in lessons] == c["normalized_lessons"] and candidates == c["candidates"]
                and survivors == c["survivors"], "four-lesson or selection replay")
        depth = None
        if len(survivors) > 1:
            depth = next(r for r in frozen["rows"] if r["day"] == c["day"] and r["up"] == lessons[0][0]
                         and r["k"] == (ring.index(c["general"]) - ring.index(c["hour"])) % 12)
            require([x["u"] for x in depth["c"]] == survivors, "frozen comparison domain agrees")
            first = depth["z"]["winner"]
        else:
            first = survivors[0]
        three = [first, board[first], board[board[first]]]
        require(three == c["passes"] == [p[0] for p in pairs[c["id"]]], "textual transmissions")
        by_sky = [kin(element[day_stem], element[u]) for u in three]
        by_officer = [kin(element[day_stem], fixed_officer[name]) for _,name in pairs[c["id"]]]
        require(by_sky == c["kin"] and all(x != y for x,y in zip(by_officer,c["kin"],strict=True)),
                "relation carrier can be identified even when officer names are held")
        row = {"id":c["id"], "lessons":c["normalized_lessons"], "lower_over_upper":low, "upper_over_lower":high,
               "survivors":survivors, "selected":first, "three":three, "attested_officers":[name for _,name in pairs[c["id"]]],
               "kin_from_sky":by_sky, "kin_from_officer_negative":by_officer}
        if depth:
            scores = {x["u"]: {"current_earth":x["g"], "including_start":x["inc"], "excluding_start":x["ex"],
                              "meng_shortcut_first":x["g"] in "寅申巳亥", "path":x["steps"]} for x in depth["c"]}
            branch_only = {u:sum(beats[element[h["g"]]] == element[u] for h in info["path"])
                           for u,info in scores.items()}
            winner = max(branch_only, key=branch_only.get)
            require(winner == depth["z"]["winner"] == depth["a"]["winner"] == first
                    and sum(r["meng_shortcut_first"] for r in scores.values()) == 1
                    and scores[first]["meng_shortcut_first"], "three non-identifying alternatives in this source case")
            row["harm_comparison"] = {"frozen_depths":scores, "branch_only_including_start":branch_only,
                                      "four_meng_shortcut":first, "attested_initial":c["passes"][0],
                                      "old_path_detail_is_not_a_native_rule":True}
        out.append(row)
    return {"scope":"Four source examples, per-field replay; no calendar dates, predictions or claimed universal depth formula.",
            "cases":out, "kin_pairs":sum(len(r["three"]) for r in out)}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = load(Path(sys.argv[1]))
    refs = doc["references"]
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    a, b, c, d = (load(root / refs[k]) for k in ("phase","paired_officers","zhiyi_correction","harm_frozen"))
    out = run(doc, a, b, c, d, ops)
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
