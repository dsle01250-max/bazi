from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


KEYWORDS = {
    "天文历法": ("天文", "日月", "五星", "二十八宿", "十二辰", "冬至", "夏至", "晦朔", "闰"),
    "阴阳五行": ("阴阳", "五行", "五气", "四时", "八风"),
    "政治秩序": ("天子", "君人", "治国", "法令", "刑罚", "礼义"),
    "神话方术": ("女娲", "羿", "共工", "神仙", "方术", "卜", "占"),
}


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def title(text: str) -> str:
    lines = [line.strip().lstrip("#").strip() for line in text.splitlines() if line.strip()]
    return lines[0] if lines else "（空）"


def routing(unit: int) -> tuple[str, str, str]:
    routes = {
        1: ("书志", "现代前言", "现代研究背景"),
        2: ("书志", "目录", "结构导航"),
        3: ("原道训", "道论", "宇宙本体→无为秩序"),
        4: ("俶真训", "道论", "真人/返本→生命秩序"),
        5: ("天文训", "天文历法", "宇宙生成、日月五星、四时历数"),
        6: ("天文训", "天文历法", "同篇续文/注译"),
        7: ("天文训", "版本注释", "清人补注与译文续页"),
        8: ("地形训", "地理宇宙论", "九州八极、山川物产与空间秩序"),
        9: ("时则训", "月令政治", "十二月天象物候→政令用事"),
        10: ("览冥训", "神话政治", "女娲/羿等神话→治乱论证"),
        11: ("精神训", "生命论", "形神气志→养生与认知"),
        12: ("本经训", "政治哲学", "本性/制度→无为治理"),
        13: ("主术训", "君术", "君主输入→臣下分工→治理输出"),
        14: ("主术训", "君术", "同篇注译续页"),
        15: ("缪称训", "格言论证", "譬喻/反例→德行判断"),
        16: ("齐俗训", "礼俗论", "时地差异→制度因俗制宜"),
        17: ("道应训", "引经案例", "历史故事→《老子》命题验证"),
        18: ("道应训", "引经案例", "同篇案例续页"),
        19: ("氾论训", "历史政治", "古今制度比较→变法原则"),
        20: ("诠言训", "格言论证", "概念辨析→修身治政"),
        21: ("兵略训", "军事工程", "势、地、众、谋→用兵决策"),
        22: ("说山训", "譬喻集", "短例→认知/行为原则"),
        23: ("说林训", "譬喻集", "短例→认知/行为原则"),
        24: ("人间训", "人事因果", "历史案例→祸福转化判断"),
        25: ("人间训", "人事因果", "同篇注译续页"),
        26: ("脩务训", "实践论", "反驳消极无为→学习与行动"),
        27: ("泰族训", "综合政治", "天道人事汇总→治国秩序"),
        28: ("要略", "自序/总纲", "逐篇说明全书设计目的"),
    }
    return routes[unit]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build complete functional routing index for 淮南子.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = []
    for path in sorted(args.source.glob("ch*.txt")):
        match = re.fullmatch(r"ch(\d{3})\.txt", path.name)
        if not match:
            continue
        unit = int(match.group(1))
        text = decode(path)
        work, layer, function = routing(unit)
        counts = {name: sum(text.count(word) for word in words) for name, words in KEYWORDS.items()}
        rows.append((path.stem, title(text), work, layer, function, len(text), *counts.values()))

    expected = list(range(1, 29))
    units = [int(row[0][2:]) for row in rows]
    assert units == expected, f"coverage mismatch: missing={sorted(set(expected) - set(units))}"
    assert [int(row[0][2:]) for row in rows[:-1]] != expected, "negative canary did not flip"
    assert rows[4][2] == "天文训" and rows[6][2] == "天文训", "split-work canary failed"
    assert rows[12][2] == "主术训" and rows[13][2] == "主术训", "split-work canary failed"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("unit", "title", "work", "layer", "function", "chars", *KEYWORDS.keys()))
        writer.writerows(rows)
    print(f"PASS units={len(rows)} first={rows[0][0]} last={rows[-1][0]}")


if __name__ == "__main__":
    main()
