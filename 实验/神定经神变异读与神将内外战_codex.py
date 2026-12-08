"""Check ordered relations without inferring the outcome of any historical event."""

from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def run(doc, phases, numbers, registered):
    rules = phases["experiment_inputs"]
    element = rules["element_by_branch"]
    beats = rules["overcomes"]
    generates = dict(zip("木火土金水", "火土金水木", strict=True))
    officers = {row["name"]: row["element"] for row in registered["officers"]}

    def relation(a, b):
        if a == b:
            return "同類"
        if beats[a] == b:
            return "前克後"
        if beats[b] == a:
            return "後克前"
        return "前生後" if generates[a] == b else "後生前"

    data = doc["shenbian"]
    change = {v: [{"ordered_pair": pair, "relation": relation(*pair), "topic": topic}
                  for pair, topic in zip(data[f"first_five_{v}"], data["first_five_topics"], strict=True)]
              for v in ("ms", "print")}
    other = [relation(*row) for row in data["other_saying"]]
    require(all(row["relation"] == "同類" for row in change["ms"])
            and change["print"][-1]["relation"] == "前生後"
            and change["ms"][-1]["topic"] == change["print"][-1]["topic"],
            "water variant changes operation type, not the attached topic")
    require(all(x == "前克後" for x in other)
            and all(relation(*row[::-1]) == "後克前" for row in data["other_saying"]), "ordered other-saying edges")

    def battle(sky, officer):
        e = [element[sky], officers[officer]]
        label = {"前克後": "內戰", "後克前": "外戰"}.get(relation(*e), "不入克戰")
        return {"sky": sky, "officer": officer, "elements":e, "relation":relation(*e), "result":label}

    checks = [{"locus":row["id"], **battle(row["sky"], row["officer"])} for row in doc["battle_checks"]]
    require([x["result"] for x in checks] == [x["expected"] for x in doc["battle_checks"]], "both stated battle directions")
    pairs = [{"case": c["id"], **battle(*p)} for c in registered["examples"] for p in c["transmission_labels"]]
    counter = doc["same_sky_control"]
    measured = [x for x in pairs if x["sky"] == counter["sky"] and x["case"] in counter["attested"]]
    synthetic = battle(counter["sky"], counter["synthetic_officer"])
    require({x["result"] for x in measured} == {"內戰", "不入克戰"} and synthetic["result"] == "外戰",
            "same sky label does not determine the relationship")

    weights = {branch: value for pair, value in numbers["experiment_inputs"]["branch_number"].items() for branch in pair}
    time = doc["time_product"]
    a, b, days = time["upper"], time["lower"], time["expected_product"]
    matches = [[x, y] for x, y in product(rules["branch_cycle"], repeat=2) if weights[x] * weights[y] == days]
    require([a,b] in matches and [b,a] in matches and len(matches) == 8, "40-day product is not an oriented address")

    return {"scope":"Relative textual classifications only, no forecast, no new selection of the initial transmission.",
            "divine_change":change, "other_saying_relations":other, "explicit_battle_checks":checks,
            "archived_passes":{"pair_count":len(pairs), "derived_battle_counts":dict(Counter(x["result"] for x in pairs)),
                               "pair_labels":pairs},
            "same_sky_held_fixed":{"attested":measured, "synthetic_swap_only":synthetic},
            "timing_product":{"addresses":[a,b], "factors":[weights[a],weights[b]], "product":days,
                              "indistinguishable_ordered_address_pairs":matches}}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = load(Path(sys.argv[1]))
    src = doc["references"]
    out = run(doc, *(load(root / src[k]) for k in ("five_phase", "numbers", "registered_officers")))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
