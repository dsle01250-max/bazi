#!/usr/bin/env python3
"""Page-level inventory and functional index for Dong Zuobin's Yinli Pu OCR.

The OCR is a locator, not quotation-grade text.  Page boundaries and major
divisions are indexed without attempting to repair oracle-bone glyphs/tables.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK_DIR = ROOT / "书籍" / "殷历谱_董作宾"
SOURCES = {
    "上册扫描": BOOK_DIR / "上_OCR粗文本.txt",
    "下册扫描": BOOK_DIR / "下_OCR粗文本.txt",
}
OUT_PAGES = BOOK_DIR / "蒸馏页级索引_20260830_殷历谱_codex.tsv"
OUT_SECTIONS = BOOK_DIR / "蒸馏卷谱结构审计_20260830_殷历谱_codex.tsv"
OUT_FUNCTIONS = BOOK_DIR / "蒸馏功能接口审计_20260830_殷历谱_codex.tsv"


@dataclass(frozen=True)
class Span:
    scan: str
    start: int
    end: int
    section_id: str
    title: str
    layer: str


# Frozen from visible volume/spectrum headers in the scans.  The upper scan
# continues into 下编卷一、卷二; the lower scan resumes 卷二 rather than being
# a second witness.
SPANS = [
    Span("上册扫描", 1, 24, "F", "前置序跋与总目", "现代编纂前置/书目"),
    Span("上册扫描", 25, 56, "U1", "上编卷一 殷历鸟瞰", "方法与历法总论"),
    Span("上册扫描", 57, 74, "U2", "上编卷二 历法之编制", "方法与历法总论"),
    Span("上册扫描", 75, 114, "U3", "上编卷三 祀与年", "祭祀周期论证"),
    Span("上册扫描", 115, 170, "U4", "上编卷四 殷之年代", "年代框架论证"),
    Span("上册扫描", 171, 270, "D1a", "下编卷一 年历谱（上册部分）", "历谱/材料排比"),
    Span("上册扫描", 271, 345, "D2a", "下编卷二 祀谱（上册部分）", "历谱/材料排比"),
    Span("下册扫描", 1, 105, "D2b", "下编卷二 祀谱（下册续页）", "历谱/材料排比"),
    Span("下册扫描", 106, 179, "D3", "下编卷三 交食谱", "天象历点复原"),
    Span("下册扫描", 180, 193, "D4", "下编卷四 日至谱", "节候历点复原"),
    Span("下册扫描", 194, 241, "D5", "下编卷五 闰谱", "置闰规则复原"),
    Span("下册扫描", 242, 257, "D6", "下编卷六 朔谱", "月首朔日复原"),
    Span("下册扫描", 258, 263, "D7", "下编卷七 月谱", "月序排比"),
    Span("下册扫描", 264, 289, "D8", "下编卷八 旬谱", "旬日排比"),
    Span("下册扫描", 290, 424, "D9", "下编卷九 日谱", "事件日程排比"),
    Span("下册扫描", 425, 428, "D10", "下编卷十 夕谱", "夕时记录排比"),
]

FEATURES = {
    "干支纪日": ["甲子", "乙丑", "丙寅", "丁卯", "戊辰", "己巳", "庚午", "辛未", "壬申", "癸酉", "干支", "日干"],
    "旬与卜旬": ["旬", "卜旬", "一旬", "十日"],
    "月朔大小月": ["朔", "大月", "小月", "月首"],
    "置闰": ["闰", "閏", "開月", "開谱"],
    "祭祀周祭": ["祀", "祭", "翌", "洅", "劦", "彡", "肜", "先王", "先妣"],
    "日月食": ["月食", "日食", "交食", "食既"],
    "日至节候": ["日至", "冬至", "夏至", "节气", "至日"],
    "王年年代": ["武丁", "帝乙", "帝辛", "祖甲", "小乙", "盘庚", "年代", "在位"],
    "甲骨材料": ["甲骨", "卜辞", "卜解", "版", "骨", "贞人"],
    "缀合排谱": ["缀合", "拼合", "排比", "编制", "入谱", "附图", "推定", "考定"],
    "现代天文推算": ["推步", "西法", "天算", "计算", "恒气", "岁实"],
    "天干化曜精确接口": ["化曜", "十干化曜", "乙孛", "变曜"],
    "甲火OCR候选": ["甲火"],
}


def parse_pages(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    matches = list(re.finditer(r"(?m)^=== p(\d{4}) ===\s*$", text))
    pages = []
    for i, match in enumerate(matches):
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        pages.append((int(match.group(1)), text[start:end].strip()))
    return pages


def span_for(scan: str, page: int) -> Span:
    found = [span for span in SPANS if span.scan == scan and span.start <= page <= span.end]
    assert len(found) == 1, f"page span not unique: {scan} p{page:04d} {found}"
    return found[0]


def hit_count(text: str, terms: list[str]) -> int:
    return sum(text.count(term) for term in terms)


def quality_flags(text: str) -> str:
    flags = []
    if len(text) < 40:
        flags.append("近空页/图版页")
    if re.search(r"[A-Za-z0-9./]{10,}", text):
        flags.append("数字/拉丁字符需校")
    if any(token in text for token in ["附圖", "附图", "表", "谱"]):
        flags.append("谱表版式易失真")
    if "<!-- 未校订 OCR" in text:
        flags.append("OCR声明页")
    return "｜".join(flags)


def write_tsv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    page_rows = []
    section_text: dict[str, list[str]] = {span.section_id: [] for span in SPANS}
    source_counts = {}

    for scan, path in SOURCES.items():
        pages = parse_pages(path)
        source_counts[scan] = len(pages)
        expected = 345 if scan == "上册扫描" else 428
        assert len(pages) == expected, f"{scan} pages drifted: {len(pages)}"
        assert [p for p, _ in pages] == list(range(1, expected + 1)), f"{scan} page sequence broken"
        for page, text in pages:
            span = span_for(scan, page)
            section_text[span.section_id].append(text)
            hits = {name: hit_count(text, terms) for name, terms in FEATURES.items()}
            active = [name for name, count in hits.items() if count]
            page_rows.append(
                {
                    "scan": scan,
                    "page": page,
                    "page_key": f"{scan}-p{page:04d}",
                    "section_id": span.section_id,
                    "section_title": span.title,
                    "layer": span.layer,
                    "chars": len(text),
                    "active_features": "｜".join(active),
                    "quality_flags": quality_flags(text),
                    "quotation_status": "只供定位；逐字引文、甲骨字、谱表和数值须回扫描页",
                }
            )

    assert len(page_rows) == 773
    section_rows = []
    for span in SPANS:
        text = "\n".join(section_text[span.section_id])
        section_rows.append(
            {
                "section_id": span.section_id,
                "section_title": span.title,
                "scan": span.scan,
                "page_start": span.start,
                "page_end": span.end,
                "pages": span.end - span.start + 1,
                "layer": span.layer,
                "chars": len(text),
                "dominant_features": "｜".join(
                    name for name, _ in sorted(
                        ((name, hit_count(text, terms)) for name, terms in FEATURES.items()),
                        key=lambda item: item[1], reverse=True
                    )[:5]
                ),
                "functional_contract": contract(span.section_id),
                "evidence_boundary": evidence_boundary(span.section_id),
            }
        )

    full_text = "\n".join(text for values in section_text.values() for text in values)
    function_rows = []
    for name, terms in FEATURES.items():
        function_rows.append(
            {
                "feature": name,
                "terms": "｜".join(terms),
                "hits": hit_count(full_text, terms),
                "role": feature_role(name),
                "limit": "粗OCR词频只用于导航；0可能是未出现，也可能是OCR未识别",
            }
        )

    write_tsv(OUT_PAGES, page_rows, ["scan", "page", "page_key", "section_id", "section_title", "layer", "chars", "active_features", "quality_flags", "quotation_status"])
    write_tsv(OUT_SECTIONS, section_rows, ["section_id", "section_title", "scan", "page_start", "page_end", "pages", "layer", "chars", "dominant_features", "functional_contract", "evidence_boundary"])
    write_tsv(OUT_FUNCTIONS, function_rows, ["feature", "terms", "hits", "role", "limit"])

    print(f"pages={len(page_rows)} upper={source_counts['上册扫描']} lower={source_counts['下册扫描']}")
    print(f"spans={len(section_rows)} span_pages={sum(row['pages'] for row in section_rows)}")
    print("page_sections=" + ", ".join(f"{key}:{value}" for key, value in sorted(Counter(row['section_id'] for row in page_rows).items())))
    print("interfaces=" + ", ".join(f"{row['feature']}:{row['hits']}" for row in function_rows))


def contract(section_id: str) -> str:
    contracts = {
        "F": "序跋/目录/编纂自述→界定著作目标与谱系结构",
        "U1": "卜辞年月日时与天象→纪日纪月历制总览→殷历研究问题",
        "U2": "卜辞历日材料→大小月/置闰/历法组织→历谱编制原则",
        "U3": "五种祀典与先王先妣次序→按旬连续排祭→周祭周期与王年关系",
        "U4": "王世、贞人、字体与历点→分期断代/年代推定→商王年代框架",
        "D1a": "王年与月日干支材料→逐年编排→年历谱",
        "D2a": "祭名/神主/年月日→祭序缀合→祀谱前段",
        "D2b": "祭名/神主/年月日→祭序缀合→祀谱续段",
        "D3": "卜辞日月食记录→候选天象推算与王年安置→交食谱",
        "D4": "日至相关卜辞→节候与回归年解释→日至谱",
        "D5": "月序与年终/月中置闰材料→置闰模型→闰谱",
        "D6": "朔日及月首干支→月首排列→朔谱",
        "D7": "月名/月序/干支材料→逐月排比→月谱",
        "D8": "卜旬与十日周期材料→连续旬排比→旬谱",
        "D9": "事件卜辞与干支日→王年内日程缀联→日谱",
        "D10": "夕时记录→日内时段排列→夕谱",
    }
    return contracts[section_id]


def evidence_boundary(section_id: str) -> str:
    if section_id in {"D3", "D4", "D5", "D6"}:
        return "卜辞记录与董作宾天文/历法安置必须分账；历点和数值待现代复算及高清页校"
    if section_id.startswith("D"):
        return "谱表是作者重建结果，不等于卜辞原有连续历谱；遥缀、拟补和断代须独立审计"
    return "作者方法论与原始甲骨材料分账；粗OCR不可作逐字引文"


def feature_role(name: str) -> str:
    roles = {
        "干支纪日": "基础地址键：将卜辞事件、祭祀和历日放入六十日循环",
        "旬与卜旬": "十日时间窗与贞问单位，连接纪日、祭序和年内排比",
        "月朔大小月": "月序和月长约束，用于连续历谱与月首定位",
        "置闰": "协调月序与岁周的规则层",
        "祭祀周祭": "神主/祀典→祭日角色路由，是宗法礼制时间表",
        "日月食": "可与现代天文反算比较的候选绝对历点",
        "日至节候": "回归年与季节位置候选锚",
        "王年年代": "把相对历日排比投到王世与绝对年代框架",
        "甲骨材料": "原始材料层，但当前只见粗OCR转写和页图位置",
        "缀合排谱": "作者操作层：缀合、遥缀、拟补、排序和入谱",
        "现代天文推算": "数值模型层；参数和可见性须用现代星历重跑",
        "天干化曜精确接口": "直接来源检验；未见完整曜角色表则不构成化曜母本",
        "甲火OCR候选": "三个命中均在年历谱破碎表文，须回页图；无角色语法，不计化曜证据",
    }
    return roles[name]


if __name__ == "__main__":
    main()
