from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}
KAN_RE = re.compile(r"^看.*法[一二三四五六七八九十]*$")


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def cn2int(text: str) -> int:
    if text == "十":
        return 10
    if "十" in text:
        left, _, right = text.partition("十")
        return CN_NUM.get(left, 1) * 10 + CN_NUM.get(right, 0)
    return CN_NUM[text]


def claimed_count(title: str) -> int:
    match = re.search(r"([一二三四五六七八九十]+)(?:篇|则)", title)
    if not match:
        raise AssertionError(title)
    return cn2int(match.group(1))


def headings(text: str, volume: int) -> list[str]:
    lines = text.splitlines()
    volume_title = lines[0].lstrip("# ").strip()
    drop = {volume_title, volume_title.replace(" ", "")}
    result: list[str] = []
    for line in lines[1:]:
        item = line.strip()
        if not item or len(item) > 12 or item in drop or item.replace(" ", "") in drop:
            continue
        if volume == 1 and not KAN_RE.match(item):
            continue
        result.append(item)
    return result


def split_by_headings(text: str, heads: list[str]) -> list[tuple[str, str]]:
    matches: list[tuple[str, int, int]] = []
    cursor = 0
    for head in heads:
        match = re.search(rf"(?m)^{re.escape(head)}\s*$", text[cursor:])
        if not match:
            raise AssertionError((head, cursor))
        start = cursor + match.start()
        body_start = cursor + match.end()
        matches.append((head, start, body_start))
        cursor = body_start
    units: list[tuple[str, str]] = []
    for index, (head, _start, body_start) in enumerate(matches):
        end = matches[index + 1][1] if index + 1 < len(matches) else len(text)
        units.append((head, text[body_start:end].strip()))
    return units


def classify(title: str, body: str) -> str:
    if any(term in title for term in ("序", "跋", "简介", "版权")):
        return "editorial_or_metadata"
    if title.endswith("赋"):
        return "versified_rule_with_editor_notes"
    if any(term in title for term in ("天干", "地支", "干合", "干冲", "三合", "六合", "支方", "支冲", "支刑", "支害", "旺相休囚", "生旺墓", "覆载")):
        return "stem_branch_and_strength_theory"
    if any(term in title for term in ("神煞", "太岁", "月煞", "天月二德", "贵人", "月将", "驿马", "空亡", "劫煞", "三奇", "十恶大败", "学堂学馆")):
        return "shensha_critique_or_rule"
    if any(term in title for term in ("纳音", "八法", "小运", "支属", "字形", "胎元")):
        return "auxiliary_method_critique"
    if any(term in title for term in ("格", "从局", "化局", "一行得气", "两神成象", "暗冲", "暗合", "拱夹", "墓库")):
        return "pattern_admission_or_rejection"
    if any(term in title for term in ("运法", "流年", "官", "印", "财", "食神", "伤官", "比劫", "禄刃", "用神", "月令", "日主", "生时")):
        return "core_delineation_method"
    if any(term in title for term in ("六亲", "贵贱", "贫富", "吉凶", "寿夭", "科第", "性情", "疾病", "女命", "小儿")):
        return "topic_delineation"
    if title.startswith("杂论"):
        return "miscellaneous_argument"
    if title.startswith("附张神峰"):
        return "declared_source_appendix"
    return "general_method"


def stance(title: str, body: str) -> str:
    if title.startswith("附张神峰"):
        return "declared_reprint"
    negative = sum(body.count(term) for term in ("不可从", "妄说", "谬", "不必", "不足取", "当辟", "不可用", "不可信"))
    positive = sum(body.count(term) for term in ("宜", "当用", "可取", "为妙", "为佳", "取用"))
    if negative and positive:
        return "mixed_adopt_and_reject"
    if negative:
        return "critical_or_rejecting"
    return "prescriptive_or_descriptive"


def add_row(rows: list[dict[str, object]], unit_id: str, source_file: str, volume: str, title: str, body: str) -> None:
    rows.append(
        {
            "unit_id": unit_id,
            "source_file": source_file,
            "volume": volume,
            "title": title,
            "chars": len(body),
            "category": classify(title, body),
            "stance": stance(title, body),
            "has_author_editor_note": any(term in body for term in ("余", "按", "韦按", "千里按", "原本", "疑有误")),
            "has_shensha": any(term in body for term in ("神煞", "天乙", "贵人", "驿马", "空亡", "劫煞", "桃花", "华盖")),
            "has_real_astronomy_input": any(term in body for term in ("黄经", "赤经", "行星位置", "五星行度", "入宿度")),
            "huayao_exact_terms": ";".join(term for term in ("化曜", "变曜", "甲火乙孛", "十干化曜") if term in body),
            "preview": re.sub(r"\s+", " ", body)[:140],
        }
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Distill every article and miscellany unit in Jingxuan Mingli Yueyan.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    assert [path.name for path in files] == [f"ch{n:03d}.txt" for n in range(1, 9)]
    texts = {n: decode(args.source_dir / f"ch{n:03d}.txt") for n in range(1, 9)}

    rows: list[dict[str, object]] = []
    add_row(rows, "meta-001", "ch001.txt", "平台层", "简介", texts[1])
    add_row(rows, "meta-002", "ch002.txt", "平台层", "版权信息页", texts[2])

    preface_heads = ["袁序", "蒋序", "韦序"]
    for index, (title, body) in enumerate(split_by_headings(texts[3], preface_heads), 1):
        add_row(rows, f"preface-{index:02d}", "ch003.txt", "序", title, body)

    expected = {1: 48, 2: 20, 3: 48}
    for volume, chapter in ((1, 4), (2, 5), (3, 6)):
        title = texts[chapter].splitlines()[0].lstrip("# ").strip()
        heads = headings(texts[chapter], volume)
        assert len(heads) == claimed_count(title) == expected[volume]
        for index, (head, body) in enumerate(split_by_headings(texts[chapter], heads), 1):
            add_row(rows, f"v{volume}-{index:02d}", f"ch{chapter:03d}.txt", f"卷{volume}", head, body)

    # Volume four states twenty-four miscellanies but gives no individual headings.
    appendix_title = "附张神峰辟五行诸谬"
    main, appendix = texts[7].split(appendix_title, 1)
    paragraphs = [item.strip() for item in re.split(r"(?:\r?\n){2,}", main) if item.strip()]
    miscellanies = paragraphs[3:]
    assert len(miscellanies) == 24, len(miscellanies)
    for index, body in enumerate(miscellanies, 1):
        add_row(rows, f"v4-misc-{index:02d}", "ch007.txt", "卷4", f"杂论第{index}则", body)
    add_row(rows, "v4-appendix", "ch007.txt", "卷4", appendix_title, appendix.strip())
    add_row(rows, "postface", "ch008.txt", "跋", "跋", texts[8])

    assert len(rows) == 147, len(rows)
    food = [row for row in rows if row["title"] == "看食神法"]
    assert len(food) == 2 and food[0]["preview"] != food[1]["preview"]
    assert all(not row["huayao_exact_terms"] for row in rows)
    assert next(row for row in rows if row["unit_id"] == "v4-appendix")["stance"] == "declared_reprint"
    # Negative canary: platform copyright must not be classified as a technical rule.
    assert rows[1]["category"] == "editorial_or_metadata"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    counts = {volume: sum(row["volume"] == volume for row in rows) for volume in ("卷1", "卷2", "卷3", "卷4")}
    critical = sum(row["stance"] in {"critical_or_rejecting", "mixed_adopt_and_reject"} for row in rows)
    print(f"PASS units={len(rows)} volumes={counts} miscellanies=24 duplicate_food_titles=2 critical_or_mixed={critical} huayao_exact=0")


if __name__ == "__main__":
    main()
