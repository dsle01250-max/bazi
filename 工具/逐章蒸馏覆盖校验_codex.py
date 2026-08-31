from __future__ import annotations

import argparse
import re
from pathlib import Path


# Repository source units use lowercase prefixes. Keeping this case-sensitive
# prevents prose priority labels such as P0/P1 from becoming fake chapters.
UNIT_RE = re.compile(r"(?:ch|vol|p)(\d+)")
RANGE_RE = re.compile(r"(?:ch|vol|p)(\d+)\s*[-~–—]\s*(?:(?:ch|vol|p))?(\d+)")


def collect_source_units(source_dir: Path) -> set[int]:
    units: set[int] = set()
    patterns = ("ch*.txt", "vol*.txt", "p*.txt")
    for path in [item for pattern in patterns for item in source_dir.glob(pattern)]:
        match = UNIT_RE.fullmatch(path.stem)
        if match:
            units.add(int(match.group(1)))
    return units


def extract_referenced_units(text: str) -> set[int]:
    units: set[int] = set()
    for start_text, end_text in RANGE_RE.findall(text):
        start, end = int(start_text), int(end_text)
        if end < start:
            start, end = end, start
        units.update(range(start, end + 1))

    text_without_ranges = RANGE_RE.sub("", text)
    units.update(int(value) for value in UNIT_RE.findall(text_without_ranges))
    return units


def judge(source_units: set[int], referenced_units: set[int]) -> tuple[bool, set[int], set[int]]:
    missing = source_units - referenced_units
    extra = referenced_units - source_units
    return not missing and not extra, missing, extra


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Expand chNNN ranges and verify exact source-to-distillation coverage."
    )
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--distill", type=Path, required=True)
    args = parser.parse_args()

    source_units = collect_source_units(args.source_dir)
    referenced_units = extract_referenced_units(args.distill.read_text(encoding="utf-8-sig"))
    passed, missing, extra = judge(source_units, referenced_units)

    assert source_units, "positive canary fixture has no source units"
    positive_passed, _, _ = judge(source_units, set(source_units))
    assert positive_passed, "positive canary did not pass"
    negative_units = set(source_units)
    negative_units.remove(max(negative_units))
    negative_passed, _, _ = judge(source_units, negative_units)
    assert not negative_passed, "negative canary did not flip"
    assert extract_referenced_units("P0 P1 priority labels") == set(), "priority-label canary failed"

    print(
        f"{'PASS' if passed else 'FAIL'} units={len(source_units)} "
        f"referenced={len(referenced_units)} missing={sorted(missing)} extra={sorted(extra)}"
    )
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
