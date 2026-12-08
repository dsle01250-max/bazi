"""Reproduce only the branch rotation of an image-attested native case."""

import argparse
import json
from pathlib import Path


BR = "子丑寅卯辰巳午未申酉戌亥"


def simulate(case):
    general, hour, target = (BR.index(case[key]) for key in ("month_general", "hour", "day_branch"))
    obs = dict(case["pairs_ground_sky"])
    if len(obs) != 10 or obs[BR[target]] != case["expected_house_upper"]:
        raise ValueError("Invalid observed anchors")
    result = {}
    for name, shift in {"general_on_hour": general-hour, "reversed_alignment": hour-general, "no_rotation": 0}.items():
        pairs = {g: BR[(BR.index(g)+shift) % 12] for g in BR}
        result[name] = {"offset": shift % 12, "house": pairs[BR[target]], "matches": sum(pairs[g] == s for g,s in obs.items()),
                        "rows": [{"ground": g, "predicted_sky": pairs[g], "read_from_image": obs.get(g)} for g in BR]}
    if [v["matches"] for v in result.values()] != [10, 0, 0]:
        raise ValueError("Native hypothesis and negative controls were not separated")
    return {"source": case["locus"], "calculated_by":"Codex", "input": case,
            "comparison": result, "limits":"Explicit anchors, no fit. Compartments in one figure are linked, not ten independent cases. Does not verify the twelve guest table or infer which method any other chapter uses."}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("anchors", type=Path)
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    rendered = json.dumps(simulate(json.loads(a.anchors.read_bytes())["case"]), ensure_ascii=False, indent=2) + "\n"
    if a.out:
        if a.out.exists() and a.out.read_bytes() != rendered.encode():
            raise ValueError("Refusing to overwrite a different observed result")
        if not a.out.exists():
            a.out.write_bytes(rendered.encode())
    print(rendered, end="")
