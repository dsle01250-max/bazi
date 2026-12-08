"""Apply GZ900's fixed one-step models to a new page, not to the old fit cases."""

import argparse
import json
from pathlib import Path


STEMS, BRANCHES = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"


def simulate(case):
    def label(start, delta):
        return STEMS[(STEMS.index(start[0])+delta) % 10] + BRANCHES[(BRANCHES.index(start[1])+delta) % 12]

    female_age, observed = case["female_example"]
    start = case["female_start_sign"]
    male_age, male_start = case["male_start"]
    f = [{"age_origin": a, "direction": direction, "steps": (female_age-a)*direction,
          "predicted": label(start, (female_age-a)*direction)}
         for a in (1, case["written_female_start_age"]) for direction in (-1, 1)]
    m = [{"age": age, "expected": expected, "predicted": label(male_start, age-male_age)}
         for age, expected in case["male_examples"]]
    if [(x["age_origin"], x["direction"]) for x in f if x["predicted"] == observed] != [(1,-1)]:
        raise ValueError("Expected only the fixed age-one backward candidate")
    if not all(x["predicted"] == x["expected"] for x in m):
        raise ValueError("Male controls failed")
    return {"case": case, "calculated_by": "Codex", "female": f, "male": m,
            "scope": "New passage of the same manuscript, not an independent witness; no silent correction of 二 or 壬午."}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("anchors", type=Path)
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    raw = (json.dumps(simulate(json.loads(a.anchors.read_bytes())["age_check"]), ensure_ascii=False, indent=2) + "\n").encode()
    if a.out:
        if not a.out.exists():
            a.out.write_bytes(raw)
        elif a.out.read_bytes() != raw:
            raise ValueError("Refusing to overwrite different raw output")
    print(raw.decode(), end="")
