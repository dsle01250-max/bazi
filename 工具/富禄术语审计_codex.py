#!/usr/bin/env python3
"""Audit exact 富禄 attestations without conflating near terms.

The unit is a source file under 书籍/. Derived distillations and indexes are
excluded. The audit separates a token occurrence from an independently
described technique, because a rejected-name list is not a definition.
"""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "书籍"
OUTPUT = ROOT / "备忘" / "富禄术语审计_20260829_codex.tsv"
EXACT = re.compile(r"富[禄祿]")
NEAR = {
    "福禄": re.compile(r"福[禄祿]"),
    "专禄": re.compile(r"[专專][禄祿]"),
    "归禄": re.compile(r"[归歸][禄祿]"),
    "建禄": re.compile(r"建[禄祿]"),
}
DERIVED_MARKERS = ("蒸馏", "索引", "备忘", "报告", "矩阵", "清单")
DEFINITION_CUES = re.compile(r"富[禄祿](?:格)?(?:者|，?谓|，?即|，?以|：|:)")
REJECTION_LIST_CUE = re.compile(r"若夫.{0,120}富[禄祿].{0,120}(?:无理之格|置勿取)", re.S)


@dataclass(frozen=True)
class Hit:
    path: str
    line: int
    category: str
    context: str


def source_files() -> list[Path]:
    result = []
    for path in BOOKS.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {".txt", ".md"}:
            continue
        if any(marker in path.name for marker in DERIVED_MARKERS):
            continue
        result.append(path)
    return sorted(result)


def classify_context(context: str) -> str:
    if REJECTION_LIST_CUE.search(context):
        return "rejected_name_list_not_definition"
    if DEFINITION_CUES.search(context):
        return "independent_technique_definition"
    return "ordinary_compound_or_undetermined"


def audit(files: list[Path]) -> tuple[list[Hit], dict[str, int]]:
    hits: list[Hit] = []
    near_counts = {name: 0 for name in NEAR}
    for path in files:
        text = path.read_text(encoding="utf-8", errors="replace")
        for name, pattern in NEAR.items():
            near_counts[name] += len(pattern.findall(text))
        lines = text.splitlines()
        for index, line in enumerate(lines):
            if not EXACT.search(line):
                continue
            lo = max(0, index - 1)
            hi = min(len(lines), index + 2)
            context = " ".join(part.strip() for part in lines[lo:hi] if part.strip())
            hits.append(
                Hit(
                    path=path.relative_to(ROOT).as_posix(),
                    line=index + 1,
                    category=classify_context(context),
                    context=context,
                )
            )
    return hits, near_counts


def canary() -> None:
    assert classify_context("若夫拱禄、富禄、魁罡之类，一切无理之格，既置勿取") == (
        "rejected_name_list_not_definition"
    )
    assert classify_context("富禄格者，以甲日见某支为用") == "independent_technique_definition"
    assert classify_context("官位富禄有命") == "ordinary_compound_or_undetermined"
    assert not EXACT.search("福禄、专禄、归禄、建禄")


def write_tsv(hits: list[Hit], near_counts: dict[str, int]) -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(["record_type", "term", "count_or_line", "category", "path_or_scope", "context"])
        for hit in hits:
            writer.writerow(["exact_hit", "富禄/富祿", hit.line, hit.category, hit.path, hit.context])
        for name, count in near_counts.items():
            writer.writerow(["near_term_count", name, count, "excluded_from_exact", "书籍原始txt/md", ""])


def main() -> int:
    canary()
    files = source_files()
    hits, near_counts = audit(files)
    write_tsv(hits, near_counts)
    definitions = sum(hit.category == "independent_technique_definition" for hit in hits)
    print(f"source_files={len(files)} exact_hits={len(hits)} independent_definitions={definitions}")
    print("near_counts=" + ",".join(f"{key}:{value}" for key, value in near_counts.items()))
    print(f"output={OUTPUT}")
    return 0 if definitions == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
