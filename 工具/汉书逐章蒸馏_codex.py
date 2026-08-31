from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


KEYWORDS = {
    "天文历法": ("天文", "日食", "月食", "日有食", "五星", "彗", "孛", "律历", "太初历", "浑仪"),
    "灾异感应": ("灾异", "五行", "休征", "咎征", "眚", "祥", "天人", "阴阳"),
    "祭祀宗教": ("郊祀", "祭祀", "祠", "封禅", "方士", "神仙", "巫", "谶", "符命"),
    "术数目录": ("阴阳家", "五行家", "蓍龟", "杂占", "形法", "天文家", "历谱"),
    "法律政治": ("律令", "刑法", "诏", "禁", "诛", "大逆", "妖言", "左道"),
}


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(f"cannot decode {path}")


def title_of(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[0] if lines else "（空）"


def section(unit: int) -> tuple[str, str]:
    if unit <= 3:
        return "书志", "简介/目录/版权"
    if unit <= 16:
        return "纪", "帝王纪年与国家事件流水线"
    if unit <= 26:
        return "表", "封爵、官制与人物序列"
    if unit <= 45:
        special = {
            27: "律历志：尺度、音律与历法制度",
            28: "律历志：三统术与推步参数",
            33: "郊祀志：国家祭祀制度与方士活动",
            34: "郊祀志：地方祠祀、神仙与政治采纳",
            35: "天文志：星官、行星、日月食与占候",
            36: "五行志：洪范灾异解释框架",
            37: "五行志：貌言视听思的灾异分类",
            38: "五行志：灾异事例分类",
            39: "五行志：灾异事例分类",
            40: "五行志：日食、分野与政治归因",
            44: "艺文志：国家藏书与学术分类",
            45: "艺文志：诸子、兵书、数术与方技目录",
        }
        return "志", special.get(unit, "制度专题志")
    special = {
        78: "司马迁传：史官与司天职掌谱系",
        82: "东方朔传：方术/政治讽谏语境",
        92: "眭弘京房翼奉李寻传：经术灾异与政治处置",
        102: "谷永杜邺传：灾异奏议与外戚政治",
        104: "扬雄传上：辞赋、历法与思想语境",
        105: "扬雄传下：思想文本与政治语境",
        106: "儒林传：经学制度与官方知识传承",
        119: "元后传：外戚权力与受命叙事",
        120: "王莽传上：符命政治的生成",
        121: "王莽传中：符命、改制与制度工程",
        122: "王莽传下：符命政治及其崩解",
    }
    return "传", special.get(unit, "人物/政事传记")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a complete functional routing index for 汉书.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    paths = sorted(args.source.glob("ch*.txt"))
    rows = []
    for path in paths:
        match = re.fullmatch(r"ch(\d{3})\.txt", path.name)
        if not match:
            continue
        unit = int(match.group(1))
        text = decode(path)
        genre, function = section(unit)
        counts = {name: sum(text.count(word) for word in words) for name, words in KEYWORDS.items()}
        route = ";".join(name for name, count in counts.items() if count) or "通史背景"
        rows.append((path.stem, title_of(text), genre, function, len(text), route, *counts.values()))

    expected = list(range(1, 125))
    units = [int(row[0][2:]) for row in rows]
    assert units == expected, f"coverage mismatch: missing={sorted(set(expected) - set(units))}"
    assert [int(row[0][2:]) for row in rows[:-1]] != expected, "negative canary did not flip"
    assert rows[34][1].startswith("卷二十六 天文志"), "title canary failed for ch035"
    assert rows[44][1].startswith("卷三十 下 艺文志"), "title canary failed for ch045"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("unit", "title", "genre", "function", "chars", "routes", *KEYWORDS.keys()))
        writer.writerows(rows)
    print(f"PASS units={len(rows)} first={rows[0][0]} last={rows[-1][0]}")


if __name__ == "__main__":
    main()
