from __future__ import annotations

import csv
import hashlib
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "楚辞_天问"
SOURCE = BOOK / "ch001.txt"
NAV = BOOK / "_目录.md"
INDEX = BOOK / "逐行索引_20260829_楚辞天问_codex.tsv"
SECTIONS = BOOK / "主题段落表_20260829_楚辞天问_codex.tsv"
AUDIT = BOOK / "关键词接口审计_20260829_楚辞天问_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_楚辞天问全文_codex.md"


SECTION_RULES = [
    (1, 22, "宇宙生成与日月星辰", "天地未形、阴阳、九天十二分、日月列星、昼夜月相与角宿"),
    (23, 39, "鲧禹洪水与大地尺度", "鲧禹治水、九州川谷、四方尺度与东南倾"),
    (40, 56, "昆仑异域与太阳神话", "昆仑、方门、烛龙羲和、异兽不死与羿射日"),
    (57, 88, "夏代谱系与羿浞少康", "禹启益、夷羿寒浞、鲧化黄熊、少康复国等层积叙事"),
    (89, 105, "尧舜夏桀与商汤革命", "汤桀、尧舜、女娲、伊尹与夏商易代"),
    (106, 134, "商族起源至武王伐纣", "简狄玄鸟、商先公先王、成汤伊尹、纣亡与周兴"),
    (135, 166, "周王史事与天命政治", "昭穆幽王、齐桓、纣臣、后稷西伯、武王伐殷与天命反侧"),
    (167, 187, "古人杂事与楚史收束", "伊尹彭铿、伯夷叔齐、楚吴史事及诗人自我申说"),
]

KEYWORDS = [
    "天", "日", "月", "列星", "角宿", "十二", "阴阳", "羲和", "羿", "乌",
    "洪水", "鲧", "禹", "九州", "昆仑", "天命", "上帝", "帝", "夏", "商", "周",
    "天干", "地支", "干支", "十日", "化曜", "十干化曜", "甲火", "乙孛", "七政", "五星",
]


def read_nonempty(path: Path) -> list[str]:
    return [line.strip() for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]


def classify_section(body_no: int) -> tuple[str, str]:
    for start, end, name, summary in SECTION_RULES:
        if start <= body_no <= end:
            return name, summary
    raise AssertionError(body_no)


def sentence_type(text: str) -> str:
    return "问句" if "？" in text or "?" in text else "陈述/叙事桥句"


def write_tsv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    lines = read_nonempty(SOURCE)
    assert lines[:6] == ["# (全文)", "楚辞 · 天问", "屈原", "屈原", "[周]", "曰：遂古之初，谁传道之？"]
    body = lines[5:]
    assert len(lines) == 192
    assert len(body) == 187
    assert body[-1] == "何试上自予，忠名弥彰？"

    rows: list[dict[str, object]] = []
    for i, text in enumerate(body, 1):
        section, _ = classify_section(i)
        rows.append(
            {
                "正文序号": i,
                "原文件非空行号": i + 5,
                "主题段": section,
                "句式": sentence_type(text),
                "文本": text,
            }
        )
    write_tsv(INDEX, ["正文序号", "原文件非空行号", "主题段", "句式", "文本"], rows)

    section_rows: list[dict[str, object]] = []
    for start, end, name, summary in SECTION_RULES:
        part = body[start - 1 : end]
        section_rows.append(
            {
                "主题段": name,
                "正文范围": f"{start}-{end}",
                "行数": len(part),
                "问句数": sum(sentence_type(x) == "问句" for x in part),
                "陈述桥句数": sum(sentence_type(x) != "问句" for x in part),
                "功能摘要": summary,
                "输入": "神话、谱系、天象、地理与王朝史事记忆",
                "操作": "连续设问、反诘、并置矛盾与追问因果",
                "输出": "对宇宙秩序、神意裁判、天命与政治正当性的质询",
            }
        )
    write_tsv(
        SECTIONS,
        ["主题段", "正文范围", "行数", "问句数", "陈述桥句数", "功能摘要", "输入", "操作", "输出"],
        section_rows,
    )

    text = "\n".join(body)
    audit_rows = []
    for term in KEYWORDS:
        audit_rows.append({"词项": term, "精确出现次数": text.count(term), "是否可直接支持算法": "否"})
    write_tsv(AUDIT, ["词项", "精确出现次数", "是否可直接支持算法"], audit_rows)

    counts = Counter(sentence_type(x) for x in body)
    sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    nav_text = NAV.read_text(encoding="utf-8-sig")
    assert "ch001.txt" in nav_text and "约 2340 字" in nav_text
    assert sum(int(row["行数"]) for row in section_rows) == 187
    assert sum(int(row["问句数"]) for row in section_rows) == counts["问句"]
    assert text.count("化曜") == 0 and text.count("十干化曜") == 0
    assert text.count("天干") == 0 and text.count("地支") == 0 and text.count("干支") == 0
    assert "羿焉彃日？乌焉解羽？" in body
    assert "天何所沓？十二焉分？" in body

    table = "\n".join(
        f"| {r['主题段']} | {r['正文范围']} | {r['行数']} | {r['问句数']} | {r['陈述桥句数']} | {r['功能摘要']} |"
        for r in section_rows
    )
    exact = {term: text.count(term) for term in KEYWORDS}
    REPORT.write_text(
        f"""# 《楚辞·天问》全文标准化蒸馏（Codex，2026-08-29）

> 作者：Codex  
> 对象：`书籍/楚辞_天问/ch001.txt` 与 `_目录.md`  
> 关联：`备忘/增量备忘_20260826_楚辞天问羿射日深读_hermes.md`  
> 定位：补全篇覆盖，不改写 Hermes 的羿射日专题，不把两份分析计作两份文本见证。

## 一、版本与覆盖审计

- 当前目录只有导航与一个正文文件。正文 SHA-256：`{sha}`。
- `_目录.md` 将 `ch001.txt` 标作“全文、约2340字”；当前文件无底本、卷页、校勘记和影印链接，因此“全文”仅指平台当前电子单篇完整，不等于可靠校本。
- 文件前五个非空行是平台标题、重复作者和时代标签；去除后正文 **187行**，本批 **187/187 全索引**。
- 句式分为 **{counts['问句']} 个带问号问句**与 **{counts['陈述/叙事桥句']} 个陈述/叙事桥句**。后者承担谱系与故事承接，不能因无问号而漏读。

## 二、全篇主题路由

| 主题段 | 正文范围 | 行数 | 问句 | 陈述桥句 | 功能摘要 |
|---|---:|---:|---:|---:|---|
{table}

八段行数合计187，闭合正文。此分段是本批的检索/功能索引，不宣称恢复古本章法。

## 三、功能化解构

### 3.1 输入

文本消费的不是一张可计算星盘，而是一组共享文化材料：宇宙生成说、日月星宿、洪水与地理尺度、神人异物、夏商周谱系、王朝兴亡和天命叙事。

### 3.2 操作

核心算子是“连续设问”：把相邻材料并置，追问起源、尺度、位置、行为动机、神意赏罚和王朝正当性。陈述桥句负责装载故事状态，问句再对因果或价值裁判施压。

### 3.3 输出

输出不是历法参数或占验表，而是对既有宇宙—神话—政治知识的系统质询。它保存早期天文神话词汇和历史记忆，但没有把这些材料编译成可执行排盘术。

## 四、天文与历法接口

- 文本确有“十二焉分”“日月安属”“列星安陈”“角宿未旦”“羲和之未扬”“羿焉彃日”等天文/神话接口。
- 这些句子最多提供宇宙分区、日月运行、恒星时标和太阳神话的**文本见证**；没有度数、历元、周期表、观测时地、推步公式或从出生键到事项角色的转换表。
- 因此本篇在功能分类上是 `cosmological-mythic / political-interrogative`，不是 `real-coupled astronomical algorithm`，也不是完整 `calendar-schematic divination engine`。

## 五、羿射日专题与十日/天干边界

Hermes 已逐句分出神话羿与夏史夷羿，并指出《天问》只写“羿焉彃日”，**没有写十日并出之数**。本批复核该边界：`十日`、`天干`、`地支`、`干支`精确命中均为0。故本篇可作为射日神话早期文本层，却不能单独证明“十日神话=十干起源”；后者仍需《山海经》《淮南子》和甲骨旬制等独立材料，沿用既有B+线而不升级。

## 六、化曜与功能隐藏主线

精确审计：`化曜={exact['化曜']}`、`十干化曜={exact['十干化曜']}`、`甲火={exact['甲火']}`、`乙孛={exact['乙孛']}`、`七政={exact['七政']}`、`五星={exact['五星']}`。

- 本篇没有年干→曜→禄暗福耗的键、角色册、曜序或逐位表，作为直接化曜母本判 **D**。
- 它能支持的是更早的上位背景：自然与天命材料可被政治化、神话化地组织；这属于本土文化 substrate，不能反推宋代一定发生了特定工程化隐藏。
- 从战国诗篇到宋代化曜之间缺法条、行为改变、转换表和连续技术文本，宋禁→隐藏化曜链仍判 **GAP**。

## 七、证据分级

- **A-（当前电子文本内部）**：187行全覆盖；日月、列星、角宿、十二分、羲和、羿射日等句存在。
- **B（功能分析）**：连续设问把宇宙神话和王朝史事组织为对知识/天命政治的质询。
- **D**：直接化曜母本；精确接口全0。
- **GAP**：可靠底本页码、古本章法、宋禁导致功能隐藏的连续因果链。

## 八、产物

- `逐行索引_20260829_楚辞天问_codex.tsv`：187行全覆盖。
- `主题段落表_20260829_楚辞天问_codex.tsv`：八段输入→操作→输出。
- `关键词接口审计_20260829_楚辞天问_codex.tsv`：天文、历法、天干与化曜精确词项。
- `工具/楚辞天问完整蒸馏_codex.py`：可复现生成及闭合断言。
""",
        encoding="utf-8",
    )
    print(
        {
            "source_nonempty": len(lines),
            "body_lines": len(body),
            "questions": counts["问句"],
            "bridges": counts["陈述/叙事桥句"],
            "sections": len(section_rows),
            "exact": exact,
        }
    )


if __name__ == "__main__":
    main()
