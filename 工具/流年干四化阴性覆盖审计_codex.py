from __future__ import annotations

import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "书籍/_流年干四化阴性覆盖审计_20260830_codex.tsv"

CORPORA = (
    ("续道藏十八飞星三卷", "书籍/紫微斗数", "明万历三十五年1607汇入续道藏；内容层更早未定"),
    ("紫微斗数全书", "书籍/紫微斗数全书", "明序题署；现存刻本更晚，仓库明刊影像已对关键起例"),
    ("星命总括", "书籍/星命总括", "辽统和二年984自题；今本宋元层累"),
    ("星学大成", "书籍/星学大成_新版", "嘉靖四十二年1563序"),
)

EXPLICIT = re.compile(r"(?:流年|太岁).{0,12}(?:天干|年干).{0,20}(?:四化|化禄|化权|化科|化忌)|(?:流年四化|流年干四化|太岁天干四化)")
NEAR = re.compile(r"流年.{0,20}(?:化禄|化权|化科|化忌|化曜|变曜|变星)")


def load(rel: str) -> tuple[list[Path], str]:
    paths = sorted((ROOT / rel).glob("ch*.txt"))
    if not paths:
        paths = sorted((ROOT / rel).glob("vol*.txt"))
    assert paths, rel
    text = "\n".join(path.read_text(encoding="utf-8") for path in paths)
    return paths, text


def samples(pattern: re.Pattern[str], text: str) -> str:
    found = [match.group(0).replace("\n", " ") for match in pattern.finditer(text)]
    return " | ".join(found[:5])


def main() -> None:
    rows = []
    explicit_total = 0
    for name, rel, boundary in CORPORA:
        paths, text = load(rel)
        explicit = list(EXPLICIT.finditer(text))
        near = list(NEAR.finditer(text))
        explicit_total += len(explicit)
        rows.append((name, boundary, len(paths), len(text), len(explicit), len(near), samples(NEAR, text), "零命中只限本语料"))

    early = load("书籍/紫微斗数")[1]
    full = load("书籍/紫微斗数全书")[1]
    total = load("书籍/星命总括")[1]
    dacheng = load("书籍/星学大成_新版")[1]
    assert "八书化曜" in early and "甲廉破武阳" not in early
    assert "甲廉破武阳为伴" in full
    assert "当生变曜，流年变星" in total
    assert "并从冬至日为始" in dacheng
    assert explicit_total == 0

    with OUT.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("语料", "版本边界", "文件数", "字符数", "明确流年干四化命中", "邻近流年变化命中", "邻近样例", "否定边界"))
        writer.writerows(rows)
    print(f"corpora={len(rows)} explicit_flow_stem_four_transform={explicit_total} result=not_attested_in_scanned_corpora")


if __name__ == "__main__":
    main()
