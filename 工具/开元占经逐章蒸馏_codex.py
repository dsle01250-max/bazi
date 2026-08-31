from __future__ import annotations

import argparse
import csv
import re
from collections import Counter
from pathlib import Path


RULES = (
    ("非原典", ("简介", "版权"), "书志", "不作原典证据"),
    ("印度历法/九执", ("九执", "天竺"), "历元/积日→印度算法→日月五星交点位置", "real-coupled"),
    ("历法推步/仪器", ("历", "晷", "漏刻", "浑仪", "璇玑", "岁差", "行度", "盈缩"), "日期/历元→推步或测量→位置/时刻", "real-coupled"),
    ("太阳", ("日占", "太阳", "日蚀", "日食"), "太阳现象/位置→分类与占候→日象", "现象real/断语D"),
    ("月亮", ("月占", "太阴", "月蚀", "月食"), "月相/月行/月象→分类与占候→月象", "现象real/断语D"),
    ("五星", ("岁星", "荧惑", "填星", "镇星", "太白", "辰星", "五星"), "行星位置/状态→入宫宿/交会/留逆→行星状态", "real+占断"),
    ("彗客流星", ("彗", "客星", "流星", "星陨"), "暂现天象→方向/形态/宿次分类→占候", "现象real/断语D"),
    ("恒星星官", ("石氏", "甘氏", "巫咸", "中官", "外官", "二十八宿", "列宿", "北斗", "南斗"), "星官/宿坐标→命名/距度/占辞→星表或占候", "坐标real/配义D"),
    ("气象", ("云气", "风占", "雨", "雷", "虹", "霓", "雾", "霜", "雪", "雹"), "气象现象→形色方位分类→占候", "现象real/断语D"),
    ("地象", ("地占", "地动", "地震", "地裂", "地陷"), "地表现象→分类→占候", "现象real/断语D"),
    ("天体总论", ("天地名体", "论天", "天占", "天数"), "天地模型→名体/数理说明→宇宙结构", "混合"),
)


def classify(title: str) -> tuple[str, str, str]:
    for category, terms, function, coupling in RULES:
        if any(term in title for term in terms):
            return category, function, coupling
    return "其他占候", "现象/星官→家派占辞→军国灾祥", "多为decoupled"


def parse_toc(path: Path) -> list[dict[str, str]]:
    rows = []
    pattern = re.compile(r"`(ch\d+\.txt)`\s+—\s+(.+?)（约\s*(\d+)\s*字）")
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        match = pattern.search(line)
        if not match:
            continue
        filename, title, chars = match.groups()
        category, function, coupling = classify(title)
        close = "是" if category in {"印度历法/九执", "历法推步/仪器", "恒星星官"} else "否"
        rows.append({"单元": Path(filename).stem, "标题": title, "字数": chars, "功能类": category,
                     "输入→运算→输出": function, "耦合初判": coupling, "需定向精读": close})
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--toc", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = parse_toc(args.toc)
    assert len(rows) == 2227, f"expected 2227 units, got {len(rows)}"
    assert rows[0]["单元"] == "ch001" and rows[-1]["单元"] == "ch2227"
    assert len({row["单元"] for row in rows}) == len(rows)
    # Negative canary: duplicate one unit must break uniqueness.
    bad = rows + [rows[-1]]
    assert len({row["单元"] for row in bad}) != len(bad)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader(); writer.writerows(rows)
    print(f"rows={len(rows)} categories={dict(Counter(row['功能类'] for row in rows))}")


if __name__ == "__main__":
    main()
