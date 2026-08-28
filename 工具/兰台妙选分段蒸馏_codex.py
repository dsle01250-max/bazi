from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def blocks(text: str) -> list[str]:
    return [re.sub(r"\s+", " ", item).strip() for item in re.split(r"(?:\r?\n){2,}", text) if item.strip()]


def classify(text: str) -> str:
    rules = (
        ("framework", ("三命", "天元", "地元", "人元", "四柱", "格局可据")),
        ("nayin_image", ("纳音", "海中金", "炉中火", "大林木", "剑锋金", "天河水", "大海水")),
        ("seasonal_strength", ("春月", "夏月", "秋月", "冬月", "生旺", "死绝", "四时")),
        ("shensha", ("贵人", "禄马", "羊刃", "劫煞", "亡神", "咸池", "飞廉", "空亡", "三奇")),
        ("kinship_ten_role", ("财官印", "官星", "枭神", "倒食", "父母", "夫妻", "子孙")),
        ("stem_branch_geometry", ("三合", "六合", "相连", "虚拱", "冲刑", "克害", "顺数", "十三位", "八位")),
        ("illness_adversity", ("疾病", "夭折", "贫愚", "伤体", "分尸", "徒流", "淫奔", "穷寒")),
        ("conclusion", ("阴阳之理", "造化之机", "留传后世", "用贻后代", "慎勿轻传")),
    )
    scores = [(name, sum(text.count(term) for term in terms)) for name, terms in rules]
    name, score = max(scores, key=lambda pair: pair[1])
    return name if score else "image_pattern_and_judgment"


def main() -> None:
    parser = argparse.ArgumentParser(description="Distill all textual blocks in Lantai Miaoxuan's three parts.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    assert len(files) == 5, len(files)
    texts = {index: decode(path) for index, path in enumerate(files, 1)}
    assert "简介" in texts[1] and "版权信息页" in texts[2]
    assert "上篇" in texts[3] and "中篇" in texts[4] and "下篇" in texts[5]
    assert "原出琴堂" in texts[3]
    assert "天元，地元，人元谓之三命" in texts[3]
    assert "五星，即五行金木水火土也。即非五星" in texts[3]
    assert "专论恶煞疾病，夭折贫愚之类" in texts[4]
    assert "必三元可据，四柱堪凭" in texts[5]
    assert "人命以财官印为本" in texts[5]

    classical = "\n".join(texts[index] for index in (3, 4, 5))
    assert all(term not in classical for term in ("化曜", "十干化曜", "甲火乙孛"))

    rows: list[dict[str, object]] = []
    part_names = {3: "上篇", 4: "中篇", 5: "下篇"}
    for file_index in (3, 4, 5):
        part_blocks = blocks(texts[file_index])
        for block_index, text in enumerate(part_blocks, 1):
            rows.append(
                {
                    "part": part_names[file_index],
                    "file": files[file_index - 1].name,
                    "block": block_index,
                    "chars": len(text),
                    "category": classify(text),
                    "has_nayin": "纳音" in text,
                    "has_four_pillars": "四柱" in text,
                    "has_shensha": any(term in text for term in ("禄马", "贵人", "羊刃", "劫煞", "亡神", "咸池", "飞廉", "空亡")),
                    "has_real_planet_input": any(term in text for term in ("黄经", "纬度", "行度", "逆行", "留伏", "所在宿度")),
                    "preview": text[:120],
                }
            )

    counts = {part: sum(row["part"] == part for row in rows) for part in part_names.values()}
    assert all(count > 20 for count in counts.values()), counts
    assert not any(bool(row["has_real_planet_input"]) for row in rows)
    # Negative canary: platform metadata cannot pass as one of the three classical parts.
    assert "出版时间" in texts[2] and "出版时间" not in classical

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print(f"PASS files=5 classical_parts=3 blocks={len(rows)} counts={counts} exact_huayao=0")


if __name__ == "__main__":
    main()
