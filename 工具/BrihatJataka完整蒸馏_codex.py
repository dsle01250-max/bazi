from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "Brihat_Jataka_伐罗诃密希罗英译"
SOURCE = BOOK / "ch001.txt"
NAV = BOOK / "_目录.md"
CHAPTER_TSV = BOOK / "章节索引_20260829_BrihatJataka_codex.tsv"
CLUSTER_TSV = BOOK / "功能簇表_20260829_BrihatJataka_codex.tsv"
VERSION_TSV = BOOK / "版本层与缺口审计_20260829_BrihatJataka_codex.tsv"
KEYWORD_TSV = BOOK / "关键词接口审计_20260829_BrihatJataka_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_BrihatJataka1905英译_codex.md"


TITLES = {
    1: "Definitions and Elementary Principles (Zodiacal)",
    2: "Definitions and Elementary Principles (Planetary)",
    3: "Animal and Vegetable Horoscopy",
    4: "Nishekakala or the Time of Conception",
    5: "Matters connected with Birth Time",
    6: "Balarishta or Early Death",
    7: "Ayurdaya or Determination of Length of Life",
    8: "Dasas and Antar-Dasas",
    9: "Ashtaka-Vargas",
    10: "Avocation",
    11: "Raja Yogas or Birth of Kings",
    12: "Nabhasa Yogas",
    13: "Chandra or Lunar Yogas",
    14: "Double Planetary Yogas",
    15: "Ascetic Yogas",
    16: "Nakshatras or Moon in the Asterisms",
    17: "Moon in the Zodiacal Signs",
    18: "Sun, Mars and Other Planets in Zodiacal Signs",
    19: "Planetary Aspects",
    20: "Planets in the Bhavas",
    21: "Planets in Vargas",
    22: "Miscellaneous Yogas",
    23: "Malefic Yogas",
    24: "Horoscopy of Women",
    25: "Death",
    26: "Lost Horoscopes",
    27: "Drekkanas",
    28: "Conclusion",
}

START_PATTERNS = {
    1: r"^CHAPTER\s*\nI\.\s*$",
    2: r"^CHAPTER\s*\nII\.\s*$",
    3: r"^CHAPTER III-\s*$",
    4: r"^CHAPTER IV\.\s*$",
    5: r"^CHAPTER\s*\nV\.\s*$",
    6: r"^CHAPTER VI\.\s*$",
    7: r"^CHAPTER VII\.\s*$",
    8: r"^CHAPTER\s*\nVIII\.\s*$",
    9: r"^CHAPTER IX\.\s*$",
    10: r"^CHAPTER X\.\s*$",
    11: r"^CHAPTER XI\.\s*$",
    12: r"^CHAPTER XII\.\s*$",
    13: r"^=== p178 ===\s*$",
    14: r"^CHAPTER XIV\.\s*$",
    15: r"^CHAPTER XV\.\s*$",
    16: r"^CHAPTER XVI\.\s*$",
    17: r"^CHAPTER XVII\.\s*$",
    18: r"^CHAPTER XVIIL\s*$",
    19: r"^CHAPTER\s*\nXIX\.\s*$",
    20: r"^CHAPTER XX\.\s*$",
    21: r"^CHAPTER XXI\.\s*$",
    22: r"^CHAPTER XXII\.\s*$",
    23: r"^CHAPTER XXIII\.\s*$",
    24: r"^CHAPTER XXIV\.\s*$",
    25: r"^CHAPTER XXV\.\s*$",
    26: r"^CHAPTER\s*\nXXVI\.\s*$",
    27: r"^CHAPTER XXVII\.\s*$",
    28: r"^CHAPTER XXVIII\.\s*$",
}

CLUSTERS = [
    (1, 2, "黄道与行星基础", "十二宫、Lagna、Hora、分度、行星属性与尊贵"),
    (3, 3, "动植物占", "从星位组合映射出生物类别与性状"),
    (4, 5, "受孕与出生", "受孕时、胎儿、出生地点/时间/形体条件"),
    (6, 8, "早夭寿命与时期", "Balarishta、寿命算法、Dasa与Antardasa"),
    (9, 9, "Ashtakavarga", "按行星参照累计宫位吉点"),
    (10, 10, "职业与财富来源", "第十宫及其Navamsa主星路由职业"),
    (11, 15, "王权与Yoga组合", "Raja、Nabhasa、月、双星与出家Yoga"),
    (16, 21, "宿宫相位与分盘落位", "月宿、行星入宫、相位、bhava与varga输出"),
    (22, 23, "杂项与凶性Yoga", "跨宫组合和损害性配置"),
    (24, 24, "女性命盘专章", "把一般规则按性别角色重新筛选"),
    (25, 25, "死亡方式与后续", "第八宫/行星状态路由死因地点与身后状态"),
    (26, 26, "失盘复原", "从形体、事件和提问时刻反推受孕/出生参数"),
    (27, 27, "Drekkana图像", "36个十度分区的图像化角色描述"),
    (28, 28, "结论与文本自述", "作者自列篇目、编者说明28章及后加章"),
]

KEYWORDS = [
    "Lagna", "planet", "Zodiac", "Nakshatra", "Dasa", "Antar-Dasa", "Ashtaka",
    "Yoga", "Navamsa", "Drekkana", "Yavana", "Parasara", "exaltation", "degree",
    "longitude", "latitude", "local time", "king", "wealth", "death", "woman", "Appendix",
]


def cluster_for(ch: int) -> tuple[str, str]:
    for start, end, name, summary in CLUSTERS:
        if start <= ch <= end:
            return name, summary
    raise AssertionError(ch)


def page_at(text: str, pos: int) -> int:
    hits = list(re.finditer(r"^=== p(\d+) ===\s*$", text[:pos], flags=re.M))
    return int(hits[-1].group(1)) if hits else 1


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8-sig")
    nav = NAV.read_text(encoding="utf-8-sig")
    pages = [int(x) for x in re.findall(r"^=== p(\d+) ===\s*$", text, flags=re.M)]
    assert pages == list(range(1, 295)), (len(pages), pages[:3], pages[-3:])
    assert "294页" in nav and "文本层完整" in nav

    starts: dict[int, int] = {}
    for chapter, pattern in START_PATTERNS.items():
        hits = list(re.finditer(pattern, text, flags=re.M))
        assert len(hits) == 1, (chapter, pattern, len(hits))
        starts[chapter] = hits[0].start()
    assert [starts[x] for x in range(1, 29)] == sorted(starts.values())
    appendix = re.search(r"^APPENDIX\.\s*$", text[starts[28] :], flags=re.M)
    assert appendix
    appendix_pos = starts[28] + appendix.start()

    chapter_rows: list[dict[str, object]] = []
    chapter_texts: dict[int, str] = {}
    for ch in range(1, 29):
        start = starts[ch]
        end = starts[ch + 1] if ch < 28 else appendix_pos
        body = text[start:end].strip()
        chapter_texts[ch] = body
        cluster, summary = cluster_for(ch)
        gap = "章题与章首疑未提取，仅由p178页眉定位" if ch == 13 else "无结构性缺口"
        chapter_rows.append(
            {
                "章": ch,
                "目录题名": TITLES[ch],
                "起页": page_at(text, start),
                "止页": page_at(text, end - 1),
                "字符数": len(body),
                "功能簇": cluster,
                "功能摘要": summary,
                "提取状态": gap,
                "Dasa": len(re.findall(r"\bDasas?\b", body, flags=re.I)),
                "Yoga": len(re.findall(r"\bYogas?\b", body, flags=re.I)),
            }
        )
    write_tsv(
        CHAPTER_TSV,
        ["章", "目录题名", "起页", "止页", "字符数", "功能簇", "功能摘要", "提取状态", "Dasa", "Yoga"],
        chapter_rows,
    )

    cluster_rows: list[dict[str, object]] = []
    for start, end, name, summary in CLUSTERS:
        subset = [row for row in chapter_rows if start <= int(row["章"]) <= end]
        cluster_rows.append(
            {
                "功能簇": name,
                "章节": f"{start}-{end}" if start != end else str(start),
                "章数": len(subset),
                "字符数": sum(int(row["字符数"]) for row in subset),
                "摘要": summary,
                "输入": "出生/受孕时地、行星黄道位置、Lagna、宫、宿与分盘",
                "操作": "尊贵、相位、分盘、组合、点数、时期或反推",
                "输出": "寿命、职业、权力、财富、关系、死亡等事项条件判断",
            }
        )
    write_tsv(CLUSTER_TSV, ["功能簇", "章节", "章数", "字符数", "摘要", "输入", "操作", "输出"], cluster_rows)

    version_rows = [
        {"层/缺口": "版本", "定位": "p1-p2", "说明": "1905 Revised and Enlarged Second Edition；译者兄弟序称第一版被修订、部分重写和扩充"},
        {"层/缺口": "目录", "定位": "p3-p4", "说明": "列导论、术语索引、28章及附录表"},
        {"层/缺口": "第13章提取缺口", "定位": "p178-p179", "说明": "仅见页眉CH.XIII，章题与章首未进入文本层；p179已从章中段继续"},
        {"层/缺口": "后加章自述", "定位": "Chapter 28", "说明": "编者说明实际28章，章16/17未列入作者自述篇目，属从作者其他作品加入"},
        {"层/缺口": "未实现增补", "定位": "Preface", "说明": "译者原拟加入更高阶Yoga补章与全书钥解，因去世未完成"},
        {"层/缺口": "附录", "定位": f"p{page_at(text, appendix_pos)}-p294", "说明": "Lagna Sphuta、本地时、斜升、Antardasa、均时差等表，属计算辅助层"},
    ]
    write_tsv(VERSION_TSV, ["层/缺口", "定位", "说明"], version_rows)

    keyword_rows: list[dict[str, object]] = []
    for term in KEYWORDS:
        count = len(re.findall(re.escape(term), text, flags=re.I))
        chapters = [str(ch) for ch, body in chapter_texts.items() if re.search(re.escape(term), body, flags=re.I)]
        keyword_rows.append({"词项": term, "次数": count, "命中章": ",".join(chapters)})
    write_tsv(KEYWORD_TSV, ["词项", "次数", "命中章"], keyword_rows)

    assert len(chapter_rows) == 28
    assert sum(int(row["章数"]) for row in cluster_rows) == 28
    assert "Chapters 16\nand 17 are\nnot enumerated" in chapter_texts[28]
    assert chapter_rows[12]["提取状态"].startswith("章题")
    sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    table = "\n".join(
        f"| {r['功能簇']} | {r['章节']} | {r['章数']} | {r['字符数']} | {r['摘要']} |" for r in cluster_rows
    )
    titles = "\n".join(
        f"| {r['章']} | {r['目录题名']} | {r['起页']}-{r['止页']} | {r['提取状态']} |" for r in chapter_rows
    )

    REPORT.write_text(
        f"""# 《Brihat Jataka》1905年第二版英译完整蒸馏（Codex，2026-08-29）

> 作者：Codex  
> 对象：`书籍/Brihat_Jataka_伐罗诃密希罗英译/ch001.txt`  
> 版本：N. Chidambaram Aiyar英译，1905 Revised and Enlarged Second Edition  
> 关联：Hermes洋侧八锚对验；本批补全文覆盖，不重复计文本见证。

## 一、版本与覆盖审计

- 当前文件SHA-256：`{sha}`；PDF文本层页框 `p1-p294` **294/294连续**。
- 目录列导论、占星术语索引、正文28章及附录；本批以目录目标表与正文标题/页眉双重定位，**28/28章边界闭合**。
- “完整”只指当前1905第二版PDF的结构覆盖。序言明说第一版经修订、部分重写和扩充；译者原拟再加入Yoga补章与全书钥解，但因去世未完成。
- **第13章是明确提取缺口**：p178只见`CH. XIII`页眉，p179已经从章中段继续，章题和章首未进入当前文本层。故可定位该章存在，不能声称逐字完整。
- Chapter 28自述作者原列25章，编者说明实际28章，并称第16、17章由作者其他作品加入。全书不是单一无层积原文，必须区分作者核心、后加章、译注和附录。

## 二、功能簇

| 功能簇 | 章节 | 章数 | 字符数 | 摘要 |
|---|---:|---:|---:|---|
{table}

14簇合计28章，闭合当前目录。

## 三、工程化功能合同

### 3.1 底盘输入

出生或受孕时刻、地点、Lagna、行星黄道位置、星座、宿和分盘构成基础状态。附录进一步提供Lagna Sphuta、本地时、斜升、均时差和Antardasa表，说明文本同时包含判读规则与计算辅助设施。

### 3.2 运算层

系统依次使用尊贵度、分盘、相位、宫位、Yoga组合、Ashtakavarga点数、Dasa/Antardasa时期和强弱条件；第26章甚至从身体特征、既往事件和提问时刻反推丢失的出生参数，属于逆向求解模块。

### 3.3 输出层

输出覆盖寿命、早夭、职业、财富、王权、婚姻、女性角色、出家、死因和失盘复原。它是`real-coupled astronomical base + tabular/semantic significator routing + time-lord activation`的混合系统。

## 四、文本层积对功能复原的影响

- 第16/17章虽然在当前书中可运行，但Chapter 28明示为后加，不能与作者自列核心篇目作同年代证据。
- 1905年译本含大量注释、比较引文与计算说明；可用于理解该英译本的运行方式，逐字历史主张仍需梵文校本和偈号复核。
- 第13章章首缺失意味着月Yoga模块无法在当前提取本上声称逐句闭合；索引保留缺口，不从后文补写。

## 五、与天干化曜的功能比较

《Brihat Jataka》明确具备行星事项角色、宫位、Yoga、Dasa和尊贵度，因此可作为行星significator/time-lord功能源。但其运行键是出生时地、真实/表列星位、Lagna和行星时期，不是中国式年干十键。

- 共享上位功能本身可能是同源、平行或表面相似；须以旺度、公式、昼夜方向、逐位表等任意细节锚裁决。
- Hermes已确认印度旺度与Dorotheus/波斯希腊支在日、木、土三位发生可鉴别分叉。本批登记该版本背景，不重做计票。
- 当前文本没有`年干→十曜→禄暗福耗`转换表，因此“Brihat Jataka直接生成天干化曜”判 **D**。
- 它可作为“真实星位功能框”对照源，但从此框到中国年干重键仍需连续传播/改写文本，判 **GAP**。

## 六、章节索引

| 章 | 目录题名 | 页框 | 提取状态 |
|---:|---|---:|---|
{titles}

## 七、证据分级

- **A-（当前版本结构）**：294页连续，目录28章，正文28章边界闭合。
- **A（功能存在）**：黄道/行星/Lagna/分盘/相位/Ashtakavarga/Dasa/Yoga/失盘复原等模块可定位。
- **B+（整机模型）**：真实天文底盘＋事项角色＋时期激活。
- **D**：本书直接等于或直接生成中国年干化曜。
- **GAP**：第13章章首、梵文逐偈校勘、1905译注与古层精确分界、进入中国化曜的转换链。

## 八、产物

- `章节索引_20260829_BrihatJataka_codex.tsv`
- `功能簇表_20260829_BrihatJataka_codex.tsv`
- `版本层与缺口审计_20260829_BrihatJataka_codex.tsv`
- `关键词接口审计_20260829_BrihatJataka_codex.tsv`
- `工具/BrihatJataka完整蒸馏_codex.py`
""",
        encoding="utf-8",
    )
    print({"pages": len(pages), "chapters": len(chapter_rows), "clusters": len(cluster_rows), "appendix_page": page_at(text, appendix_pos)})


if __name__ == "__main__":
    main()
