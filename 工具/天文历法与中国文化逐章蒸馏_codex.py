from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


KEYWORDS = {
    "太阳历": ("太阳历", "十月历", "二十四节气", "冬至", "夏至", "春分", "秋分"),
    "图书八卦": ("河图", "洛书", "八卦", "阴阳", "五行", "太极"),
    "文化源流": ("源头", "起源", "产生", "决定", "同源", "根本"),
    "现代应用": ("地震", "中医", "内经", "物理", "法律", "音律", "天灾"),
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


def route(unit: int) -> tuple[str, str, str]:
    routes = {
        1: ("书志", "元数据", "简介"),
        2: ("书志", "元数据", "版权"),
        3: ("书志", "图像层", "书前插图目录"),
        4: ("序言", "他序", "以天文历法解释传统文化的方法评价"),
        5: ("序言", "他序", "作者学术路径与文化评价"),
        6: ("节气与灾害", "现代假说", "日地/月地几何→二十四节气与天灾"),
        7: ("节气与灾害", "现代假说", "回归线/赤道四点→天气与天灾"),
        8: ("彝族图书", "比较材料", "彝族河图洛书材料→文化解释"),
        9: ("两种太阳历", "复原模型", "河图洛书→两种太阳历"),
        10: ("宇宙论", "作者解释", "彝族材料→阴阳五行/图书八卦宇宙论"),
        11: ("十月太阳历", "现代应用", "十月历模型→当代难题解释"),
        12: ("文化源流", "作者解释", "太阳历→中华文化活水之源"),
        13: ("文化源流", "现代应用", "太阳历→当代重大难题"),
        14: ("阴阳五行", "作者解释", "太阳历→阴阳五行结构"),
        15: ("文化源流", "作者解释", "日地两点两线→中华文化"),
        16: ("天人合一", "概念分析", "天人合一五重含义"),
        17: ("天文与人文", "综合解释", "历法→人文结构"),
        18: ("尚象制器", "技术史解释", "天文/象数→器具与发明"),
        19: ("中医", "作者解释", "日地结构→中医文化"),
        20: ("中医", "文本重读", "十月太阳历→《素问》解释"),
        21: ("中医", "阅读史", "《内经》读法后记"),
        22: ("中医", "文本重读", "天文历法→《灵枢》解释"),
        23: ("中医", "阅读史", "《素问》导读后记"),
        24: ("中医", "阅读史", "《灵枢》导读后记"),
        25: ("文化总论", "综合解释", "天文历法→中华文化百花园"),
        26: ("百科源流", "作者解释", "太阳历→人文与百科共同基础"),
        27: ("地震", "现代假说", "天文规定性→地震规定性"),
        28: ("文艺", "文化解释", "天文历法→文艺百家"),
        29: ("物理", "现代假说", "太极智慧→物理学重建"),
        30: ("法律", "词源/文化解释", "天文历法→法、律与人文法"),
        31: ("音律", "文化解释", "日影/历法→音律与数学"),
    }
    return routes[unit]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build complete functional routing index for 天文历法与中国文化.")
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
        topic, layer, function = route(unit)
        counts = {name: sum(text.count(word) for word in words) for name, words in KEYWORDS.items()}
        rows.append((path.stem, title(text), topic, layer, function, len(text), *counts.values()))

    expected = list(range(1, 32))
    units = [int(row[0][2:]) for row in rows]
    assert units == expected, f"coverage mismatch: missing={sorted(set(expected) - set(units))}"
    assert [int(row[0][2:]) for row in rows[:-1]] != expected, "negative canary did not flip"
    assert rows[2][2] == "书志" and rows[2][3] == "图像层", "image-layer canary failed"
    assert rows[26][2] == "地震" and rows[26][3] == "现代假说", "modern-hypothesis canary failed"
    assert rows[29][2] == "法律" and rows[30][2] == "音律", "tail routing canary failed"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("unit", "title", "topic", "evidence_layer", "function", "chars", *KEYWORDS.keys()))
        writer.writerows(rows)
    print("PASS units=31 essays=26 metadata_or_preface=5")


if __name__ == "__main__":
    main()
