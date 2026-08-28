from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


CRITICIZED_TITLES = {
    "日贵格", "日德格", "魁罡格", "六壬趋艮格", "六甲趋乾格", "勾陈得位格", "从革格",
}


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def title_of(text: str) -> str:
    match = re.search(r"^#\s+(.+?)\s*$", text, re.MULTILINE)
    if not match:
        raise AssertionError("missing title")
    return match.group(1).strip()


def body_of(text: str, title: str) -> str:
    lines = text.splitlines()
    while lines and (not lines[0].strip() or lines[0].lstrip().startswith("#") or lines[0].strip() == title):
        lines.pop(0)
    return "\n".join(lines).strip()


def volume_for(number: int) -> str:
    if number <= 2:
        return "平台与序"
    if number <= 20:
        return "卷1"
    if number <= 69:
        return "卷2"
    if number <= 128:
        return "卷3"
    return "卷4"


def classify(number: int, title: str, body: str) -> str:
    if number == 1:
        return "platform_metadata"
    if number == 2:
        return "authorial_preface"
    if title in {"卷一", "卷二", "卷三", "卷四"}:
        return "volume_opening_or_embedded_treatise"
    if "谬说" in title or title in {"病药说类", "雕枯旺弱四病说类", "损益生长四药说类", "动静说", "盖头说", "六亲说"}:
        return "authorial_framework_or_critique"
    if "格" in title or title in {"伤官食神格", "神趣八法"}:
        return "pattern_rule_or_compilation"
    if title in {"论大运", "论太岁", "起大运法·阳男阴女", "起大运法·阴男阳女", "男命小运定局", "女命小运定局"}:
        return "timing_rule"
    if any(term in title for term in ("吉神", "凶神", "禄", "三刑", "六害")):
        return "shensha_or_auxiliary_rule"
    if any(term in title for term in ("歌", "赋", "篇", "论", "诀", "锦", "咏", "渊源集说")):
        return "received_verse_commentary_or_rule"
    if any(term in body for term in ("楠曰", "神峰子曰", "愚曰", "吾曰")):
        return "authorial_discussion"
    return "reference_table_or_short_rule"


def cited_works(body: str) -> str:
    works = re.findall(r"《([^》]{2,24})》", body)
    seen: list[str] = []
    for work in works:
        if work not in seen:
            seen.append(work)
    return ";".join(seen)


def stance(number: int, title: str, body: str) -> str:
    if number in {4, 6}:
        return "explicit_critique"
    negative = sum(body.count(term) for term in ("不可从", "谬", "妄", "不验", "不足取", "岂可信", "似牵强"))
    positive = sum(body.count(term) for term in ("可从", "可取", "多验", "颇验", "为贵", "为妙"))
    if negative and positive:
        return "mixed_adopt_and_reject"
    if negative:
        return "critical_or_rejecting"
    return "prescriptive_compilation_or_neutral"


def main() -> None:
    parser = argparse.ArgumentParser(description="Distill all 152 chapters of Shenfeng Tongkao.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    assert [path.name for path in files] == [f"ch{n:03d}.txt" for n in range(1, 153)]
    toc = decode(args.source_dir / "_目录.md")
    toc_entries = [int(item) for item in re.findall(r"`ch(\d{3})\.txt`", toc)]
    assert toc_entries == list(range(1, 153))

    rows: list[dict[str, object]] = []
    all_text: list[str] = []
    for number, path in enumerate(files, 1):
        text = decode(path)
        title = title_of(text)
        body = body_of(text, title)
        all_text.append(text)
        rows.append(
            {
                "chapter": f"ch{number:03d}",
                "title": title,
                "volume": volume_for(number),
                "chars": len(body),
                "category": classify(number, title, body),
                "stance": stance(number, title, body),
                "criticized_elsewhere": title in CRITICIZED_TITLES,
                "has_author_voice": any(term in body for term in ("楠曰", "神峰子曰", "愚曰", "吾曰", "愚尝", "吾尝")),
                "has_editorial_note": any(term in body for term in ("补曰", "旧注云", "注释：", "按：")),
                "has_chart_example": bool(re.search(r"[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥][、，, ]+[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]", body)),
                "cited_works": cited_works(body),
                "has_real_astronomy_input": any(term in body for term in ("黄经", "赤经", "行星位置", "五星行度", "入宿度")),
                "huayao_exact_terms": ";".join(term for term in ("化曜", "变曜", "甲火乙孛", "十干化曜") if term in body),
                "preview": re.sub(r"\s+", " ", body)[:140],
            }
        )

    joined = "\n".join(all_text)
    assert "人命见验说" in joined
    assert "详见“见验”类" in joined
    assert not any("见验" in row["title"] for row in rows)
    criticized_rows = [row for row in rows if row["criticized_elsewhere"]]
    assert len(criticized_rows) == 7, [row["title"] for row in criticized_rows]
    assert all(not row["huayao_exact_terms"] for row in rows)
    # Negative canary: platform description cannot become authorial evidence.
    assert rows[0]["category"] == "platform_metadata" and not rows[0]["has_author_voice"]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    volume_counts = {volume: sum(row["volume"] == volume for row in rows) for volume in ("平台与序", "卷1", "卷2", "卷3", "卷4")}
    examples = sum(bool(row["has_chart_example"]) for row in rows)
    authorial = sum(bool(row["has_author_voice"]) for row in rows)
    print(f"PASS chapters=152 volumes={volume_counts} criticized_and_retained=7 chart_chapters={examples} authorial={authorial} missing_jianyan=CONFIRMED huayao_exact=0")


if __name__ == "__main__":
    main()
