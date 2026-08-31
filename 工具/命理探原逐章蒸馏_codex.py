from __future__ import annotations

import argparse
import csv
import difflib
import re
from pathlib import Path


SOURCE_DIRS = (
    "子平真诠", "命理约言", "神峰通考", "滴天髓", "乾元秘旨",
    "渊海子平（全本）", "五行大义", "御定星历考原",
)


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def normalize(text: str) -> str:
    return re.sub(r"[^0-9A-Za-z\u3400-\u9fff]", "", text)


def canonical_title(text: str) -> str:
    text = re.sub(r"^[一二三四五六七八九十百零〇0-9]+[、．.\s]*", "", text.strip())
    text = re.sub(r"^论", "", text)
    return normalize(text)


def title_of(text: str) -> str:
    match = re.search(r"^#\s+(.+?)\s*$", text, re.MULTILINE)
    if not match:
        raise AssertionError("missing markdown title")
    return match.group(1).strip()


def body_of(text: str, title: str) -> str:
    lines = text.splitlines()
    while lines and (not lines[0].strip() or lines[0].lstrip().startswith("#") or lines[0].strip() == title):
        lines.pop(0)
    return "\n".join(lines).strip()


def section_for(number: int) -> str:
    ranges = (
        (1, 1, "平台简介"),
        (2, 3, "新旧自序与编纂声明"),
        (4, 38, "基础起例与五行历法"),
        (39, 58, "神煞定义"),
        (59, 147, "四柱论法与格局裁决"),
        (148, 152, "源流考与古赋"),
        (153, 183, "补充辨论与时地校正"),
        (184, 194, "润德堂命例"),
        (195, 205, "劝勉与星家伦理"),
        (206, 208, "星命丛谈议论纪事"),
    )
    for start, end, name in ranges:
        if start <= number <= end:
            return name
    raise AssertionError(number)


def classify(title: str, body: str) -> str:
    if title == "简介":
        return "platform_metadata"
    if "自序" in title:
        return "authorial_preface"
    if any(term in title for term in ("天德", "贵人", "文昌", "华盖", "亡神", "天赦", "将星", "驿马", "三奇", "空亡", "天罗", "四废", "转煞", "劫煞", "咸池", "羊刃")):
        return "shensha_rule"
    if any(term in title for term in ("推年", "推月", "推日", "推时", "大运法", "命宫法", "小限法", "流年法", "胎元法", "小运法", "节气", "月建", "日出", "日没", "月出", "月入", "定时")):
        return "calendar_and_chart_generator"
    if any(term in title for term in ("宜忌", "用神", "格", "从局", "化局", "成象", "暗冲", "暗合", "四柱", "命总法", "生年法", "月令法", "日主法", "生时法")):
        return "delineation_and_pattern"
    if any(term in title for term in ("大运吉凶", "行运", "流年吉凶", "太岁", "运岁", "宫限", "小运")):
        return "timing_and_activation"
    if any(term in title for term in ("贵贱", "贫富", "寿夭", "性情", "疾病", "六亲", "妻子", "女命", "小儿", "富贵命", "双生", "平常命", "合婚", "相同之命", "孪生")):
        return "topic_and_case_problem"
    if any(term in title for term in ("甲木", "乙木", "丙火", "丁火", "戊土", "己土", "庚金", "辛金", "壬木", "癸水")):
        return "case_collection"
    if any(term in title for term in ("劝勉", "戒贪", "学问", "常变", "敦品", "警励", "治生", "言语", "济贫", "节义")):
        return "professional_ethics"
    if any(term in title for term in ("源流考", "指迷赋", "元理赋", "六神篇", "明通赋")):
        return "received_text_or_historiography"
    if any(term in title for term in ("议论", "纪事", "星命从谈")):
        return "miscellaneous_discourse"
    if any(term in body for term in ("甲子", "乙丑", "丙寅", "乾造", "坤造")) and len(body) > 500:
        return "technical_rule_or_examples"
    return "basic_concept_or_argument"


def cited_works(body: str) -> str:
    works = re.findall(r"《([^》]{2,20})》", body)
    seen: list[str] = []
    for work in works:
        if work not in seen:
            seen.append(work)
    return ";".join(seen)


def load_comparison_corpus(book_root: Path) -> list[tuple[str, str, str, str]]:
    corpus: list[tuple[str, str, str, str]] = []
    for directory in SOURCE_DIRS:
        root = book_root / directory
        if not root.exists():
            continue
        for path in sorted(root.glob("*.txt")):
            raw = decode(path)
            title_match = re.search(r"^#\s+(.+?)\s*$", raw, re.MULTILINE)
            raw_title = title_match.group(1).strip() if title_match else ""
            norm = normalize(body_of(raw, raw_title)) if raw_title else normalize(raw)
            if norm:
                corpus.append((directory, path.name, canonical_title(raw_title), norm))
    return corpus


def exact_reuse(body: str, corpus: list[tuple[str, str, str, str]]) -> str:
    norm = normalize(body)
    if len(norm) < 80:
        return ""
    matches: list[str] = []
    for directory, filename, _title, other in corpus:
        shorter = min(len(norm), len(other))
        longer = max(len(norm), len(other))
        if shorter / longer < 0.18:
            continue
        if norm in other or other in norm:
            matches.append(f"{directory}/{filename}")
    return ";".join(matches)


def same_title_candidates(title: str, body: str, corpus: list[tuple[str, str, str, str]]) -> str:
    title_norm = canonical_title(title)
    if title_norm in {"简介", "目录", "版权信息页"}:
        return ""
    body_norm = normalize(body)
    candidates: list[tuple[float, str]] = []
    for directory, filename, other_title, other in corpus:
        if not title_norm or title_norm != other_title:
            continue
        ratio = difflib.SequenceMatcher(None, body_norm, other, autojunk=False).ratio()
        candidates.append((ratio, f"{directory}/{filename}"))
    candidates.sort(reverse=True)
    return ";".join(f"{name}|ratio={ratio:.3f}" for ratio, name in candidates[:5])


def main() -> None:
    parser = argparse.ArgumentParser(description="Distill every chapter of Mingli Tanyuan and register strict reuse candidates.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--book-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    numbers = [int(path.stem[2:]) for path in files]
    assert numbers == list(range(1, 209)), (len(files), numbers[:3], numbers[-3:])
    toc = decode(args.source_dir / "_目录.md")
    toc_entries = re.findall(r"`ch(\d{3})\.txt`", toc)
    assert [int(item) for item in toc_entries] == numbers
    assert "ch209.txt" not in toc

    corpus = load_comparison_corpus(args.book_root)
    assert len(corpus) > 400, len(corpus)

    rows: list[dict[str, object]] = []
    for path, number in zip(files, numbers):
        text = decode(path)
        title = title_of(text)
        body = body_of(text, title)
        row = {
            "chapter": f"ch{number:03d}",
            "title": title,
            "section": section_for(number),
            "chars": len(body),
            "category": classify(title, body),
            "cited_works": cited_works(body),
            "has_authorial_voice": any(term in body for term in ("按：", "余按", "余谓", "珊", "树珊", "愚以为", "窃谓")),
            "has_birth_chart": bool(re.search(r"[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥][、，, ]+[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]", body)),
            "has_shensha": any(term in body for term in ("天乙", "贵人", "文昌", "华盖", "亡神", "驿马", "空亡", "羊刃", "劫煞", "咸池")),
            "has_real_astronomy_input": any(term in body for term in ("黄经", "赤经", "纬度", "行星位置", "入宿度", "五星行度")),
            "huayao_exact_terms": ";".join(term for term in ("化曜", "变曜", "甲火乙孛", "十干化曜") if term in body),
            "strict_reuse_candidate": exact_reuse(body, corpus),
            "same_title_candidates": same_title_candidates(title, body, corpus),
            "preview": re.sub(r"\s+", " ", body)[:140],
        }
        rows.append(row)

    assert rows[0]["category"] == "platform_metadata"
    assert rows[1]["category"] == "authorial_preface"
    assert rows[207]["title"] == "纪事二十四则"
    assert all(not row["huayao_exact_terms"] for row in rows)
    # Negative canary: platform metadata is not allowed to become a technical chapter.
    assert rows[0]["section"] == "平台简介" and rows[0]["category"] != "delineation_and_pattern"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    reused = sum(bool(row["strict_reuse_candidate"]) for row in rows)
    same_title = sum(bool(row["same_title_candidates"]) for row in rows)
    authorial = sum(bool(row["has_authorial_voice"]) for row in rows)
    charts = sum(bool(row["has_birth_chart"]) for row in rows)
    print(f"PASS chapters=208 toc=208 comparison_files={len(corpus)} strict_reuse={reused} same_title={same_title} authorial={authorial} chart_chapters={charts} huayao_exact=0")


if __name__ == "__main__":
    main()
