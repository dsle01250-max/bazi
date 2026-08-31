from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

EVIDENCE = [
    ("命理探原", "书籍/命理探原/ch083.txt", "格局先取当令，次取得势", "月令是首层先验，但须继续检查全局势"),
    ("命理探原", "书籍/命理探原/ch083.txt", "或党多援众，则秋木亦旺。势孤克众，则春木亦弱", "季节不直接等于最终强弱"),
    ("命理探原", "书籍/命理探原/ch083.txt", "丙戊中有一透干成象者，则亦取之", "藏干透出后进入显性关系层"),
    ("命理探原", "书籍/命理探原/ch084.txt", "必以本支为主，而后及其所藏", "本气与所藏有优先级，不要求固定日数"),
    ("神峰通考", "书籍/神峰通考/ch008.txt", "伤官藏在内，尚不足畏，如天干透出此伤官", "藏与透的作用级别不同"),
    ("神峰通考", "书籍/神峰通考/ch011.txt", "弱而有根，则官星虽弱而可致其旺", "有根使弱态保留转强能力"),
    ("命理约言", "书籍/命理约言/ch006.txt", "干通根于支，支逢生扶则干之根坚", "通根还要经过扶抑、冲克修正"),
    ("子平真诠", "书籍/子平真诠/ch006.txt", "即月令休囚，而年日时中, 得长生禄旺，便不为弱", "长生根位可修正月令，但不是另一份季节票"),
]


@dataclass(frozen=True)
class Signal:
    source_key: str
    state: str


def unique_signal_count(signals: list[Signal]) -> int:
    """同一底层来源只计一次，状态标签不能复制出新证据。"""
    return len({signal.source_key for signal in signals})


def component_state(*, contained: bool, rooted: bool, exposed: bool, networked: bool) -> str:
    if not contained:
        return "absent"
    if networked and exposed and rooted:
        return "active_networked"
    if exposed and rooted:
        return "active_rooted"
    if exposed:
        return "exposed_unrooted"
    if rooted:
        return "latent_rooted"
    return "latent"


def scheduler_compare(base_components: tuple[str, ...], leaders: tuple[str, ...]) -> tuple[bool, tuple[str, ...]]:
    """司令表只改优先者，不得改写支内成分；异表翻转须标敏感。"""
    return len(set(leaders)) > 1, base_components


def locate(path: Path, needle: str) -> tuple[int, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    compact_needle = "".join(needle.split())
    for number, line in enumerate(lines, 1):
        if compact_needle in "".join(line.split()):
            return number, line.strip()
    raise AssertionError(f"未找到证据：{path} :: {needle}")


def run_canaries() -> None:
    seasonal = Signal("month-season:寅", "旺")
    duplicated = [seasonal, Signal("month-season:寅", "得令"), Signal("month-season:寅", "月令本气")]
    assert unique_signal_count([seasonal]) == 1
    assert unique_signal_count(duplicated) == 1, "同一月令被旺相、本气、得令重复加票"

    assert component_state(contained=True, rooted=False, exposed=False, networked=False) == "latent"
    assert component_state(contained=True, rooted=True, exposed=False, networked=False) == "latent_rooted"
    assert component_state(contained=True, rooted=True, exposed=True, networked=True) == "active_networked"

    base = ("甲", "丙", "戊")
    sensitive, after = scheduler_compare(base, ("甲", "丙"))
    assert sensitive is True
    assert after == base, "司令异表不得改写寅中甲丙戊的成分集合"


def main() -> None:
    run_canaries()
    rows = []
    for book, relpath, needle, meaning in EVIDENCE:
        line_no, excerpt = locate(ROOT / relpath, needle)
        rows.append((book, relpath, str(line_no), excerpt, meaning))
    output = ROOT / "书籍/_月令力量去重判定证据_20260830_codex.tsv"
    with output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("书名", "原文路径", "行号", "原文行", "合同含义"))
        writer.writerows(rows)
    print(f"evidence_rows={len(rows)} canaries=3 PASS")


if __name__ == "__main__":
    main()
