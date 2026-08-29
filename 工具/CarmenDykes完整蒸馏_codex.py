from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "Carmen_Astrologicum_Dorotheus英译Dykes"
SOURCE = BOOK / "ch001.txt"
NAV = BOOK / "_目录.md"
CHAPTER_TSV = BOOK / "五卷章节索引_20260830_CarmenDykes_codex.tsv"
CLUSTER_TSV = BOOK / "功能簇表_20260830_CarmenDykes_codex.tsv"
VERSION_TSV = BOOK / "版本附录分层审计_20260830_CarmenDykes_codex.tsv"
KEYWORD_TSV = BOOK / "关键词接口审计_20260830_CarmenDykes_codex.tsv"
REPORT = BOOK / "蒸馏_20260830_CarmenAstrologicum_Dykes英译_codex.md"

BOOK_COUNTS = {1: 30, 2: 37, 3: 2, 4: 5, 5: 44}
CLUSTERS = [
    (1, 1, 6, "本命基础与星体力量", "三方主、旺度、出生难易、好坏宫与七曜力量"),
    (1, 7, 12, "成长自由与生活状态", "抚育、性别时刻、自由奴役、生活方式"),
    (1, 13, 23, "父母兄弟与诸点", "父母、父母之点、继承、同胞和兄弟之点"),
    (1, 24, 30, "财富地位与星座分类", "财富资产、三方主时期、地位升降及阴阳昼夜星座"),
    (2, 1, 7, "婚姻与婚姻诸点", "婚姻、男女婚姻点、婚次及性关系"),
    (2, 8, 13, "子女与性别", "子女数量、子女之点、男女比例"),
    (2, 14, 17, "相位结构", "三方、刑、冲、六合及其事项效果"),
    (2, 18, 23, "行星会合", "土木火日金水分别与七曜会合"),
    (2, 24, 37, "行星落宫与互容", "日月五星落十二处及进入他星宫位"),
    (3, 1, 2, "寿主与释放法", "releaser、house-master、寿限与分配"),
    (4, 1, 1, "年返照与行年", "逐宫一年profection、年主、返照与过运"),
    (4, 2, 5, "疾病死亡与年度触发", "疾病、死亡、行星相遇和四角在年度盘中的触发"),
    (5, 1, 6, "问占择时基础", "升度快慢、变动双体、昼夜星座和月亮损伤"),
    (5, 7, 16, "建筑交易与请求", "建毁、租赁、买卖土地奴仆牲畜、请托和通信"),
    (5, 17, 21, "婚孕合伙与债务", "婚姻、争执、胎死、合伙、借贷偿还"),
    (5, 22, 29, "旅行船舶消息与结果", "旅行折返、船舶、书信、拘禁和愿望结果"),
    (5, 30, 42, "疾病诉讼失窃与治疗", "病人、诉讼、盗失、逃亡、灵体、医疗和关键日"),
    (5, 43, 44, "遗嘱与月相市场", "遗嘱及月相交点用于买卖贵贱"),
]
KEYWORDS = [
    "triplicity", "exaltation", "preferable", "Lot of fathers", "Lot of the mother",
    "Lot of wedding", "Lot of children", "Part of Fortune", "releaser", "house-master",
    "distribution", "profection", "lord of the year", "revolution", "transit", "aspect",
    "opposition", "sextile", "square", "Ascendant", "inception", "question", "election",
    "Head of the Dragon", "Tail", "day", "night", "Hephaistion", "Valens", "al-Biruni",
]


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def page_at(text: str, pos: int) -> int:
    hits = list(re.finditer(r"^=== p(\d+) ===\s*$", text[:pos], flags=re.M))
    return int(hits[-1].group(1)) if hits else 1


def cluster_for(book: int, chapter: int) -> tuple[str, str]:
    for b, start, end, name, summary in CLUSTERS:
        if b == book and start <= chapter <= end:
            return name, summary
    raise AssertionError((book, chapter))


def clean_title(block: str) -> str:
    block = re.split(r"\.{3,}\s*\d{2,3}|=== p\d+ ===|The (?:Second|Third|Fourth|Fifth) Book:", block.strip(), maxsplit=1, flags=re.S)[0]
    block = re.sub(r"^Chapter\s*[^:]+:\s*", "", block, flags=re.I)
    block = re.sub(r"^Chapter\s*V\.41\s+", "", block, flags=re.I)
    block = re.sub(r"\s+\d{2,3}\s*$", "", block)
    return " ".join(block.split())


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8-sig")
    nav = NAV.read_text(encoding="utf-8-sig")
    pages = [int(x) for x in re.findall(r"^=== p(\d+) ===\s*$", text, flags=re.M)]
    assert pages == list(range(1, 413)), (len(pages), pages[:3], pages[-3:])
    assert "412页" in nav and "文本层完整" in nav

    toc_start = text.index("Table of Contents")
    toc_end = text.index("=== p16 ===", toc_start)
    toc = text[toc_start:toc_end]
    toc_heads = list(re.finditer(r"^Chapter\s*", toc, flags=re.M | re.I))
    appendix_toc = re.search(r"^Appendix A:", toc, flags=re.M)
    assert appendix_toc is not None
    toc_rows: list[dict[str, object]] = []
    expected = [(b, c) for b, count in BOOK_COUNTS.items() for c in range(1, count + 1)]
    assert len(toc_heads) == len(expected) == 118, (len(toc_heads), len(expected))
    for i, (match, (book, chapter)) in enumerate(zip(toc_heads, expected)):
        end = toc_heads[i + 1].start() if i + 1 < len(toc_heads) else appendix_toc.start()
        block = toc[match.start():end]
        page_hits = re.findall(r"(\d{2,3})\s*$", block, flags=re.M)
        assert page_hits, (book, chapter, block)
        printed_page = int(page_hits[-1])
        toc_rows.append({"卷": book, "章": chapter, "题名": clean_title(block), "印刷页": printed_page})

    body_start = re.search(r"^Chapter \[1\.1\s*\]:", text, flags=re.M)
    appendix_start = re.search(r"^=== p344 ===\s*$", text, flags=re.M)
    assert body_start and appendix_start
    body_segment = text[body_start.start():appendix_start.start()]
    body_heads = list(re.finditer(r"^\[?\s*Chapter\s+.*", body_segment, flags=re.M | re.I))
    # Only chapter-title lines occur at column zero in the five-book body.
    assert len(body_heads) == 118, len(body_heads)
    chapter_rows: list[dict[str, object]] = []
    chapter_texts: dict[tuple[int, int], str] = {}
    for i, (head, toc_row) in enumerate(zip(body_heads, toc_rows)):
        start = body_start.start() + head.start()
        end = body_start.start() + (body_heads[i + 1].start() if i + 1 < len(body_heads) else len(body_segment))
        body = text[start:end].strip()
        book, chapter = int(toc_row["卷"]), int(toc_row["章"])
        chapter_texts[(book, chapter)] = body
        cluster, summary = cluster_for(book, chapter)
        chapter_rows.append(
            {
                "卷": book,
                "章": chapter,
                "题名": toc_row["题名"],
                "印刷页": toc_row["印刷页"],
                "物理起页": page_at(text, start),
                "物理止页": page_at(text, end - 1),
                "字符数": len(body),
                "功能簇": cluster,
                "功能摘要": summary,
                "正文题首_OCR": " ".join(head.group(0).split()),
            }
        )
    assert {b: sum(int(r["卷"]) == b for r in chapter_rows) for b in BOOK_COUNTS} == BOOK_COUNTS
    write_tsv(CHAPTER_TSV, ["卷", "章", "题名", "印刷页", "物理起页", "物理止页", "字符数", "功能簇", "功能摘要", "正文题首_OCR"], chapter_rows)

    cluster_rows: list[dict[str, object]] = []
    for book, start, end, name, summary in CLUSTERS:
        subset = [r for r in chapter_rows if int(r["卷"]) == book and start <= int(r["章"]) <= end]
        cluster_rows.append(
            {
                "功能簇": name,
                "卷章": f"{book}.{start}-{end}" if start != end else f"{book}.{start}",
                "章数": len(subset),
                "字符数": sum(int(r["字符数"]) for r in subset),
                "摘要": summary,
                "输入": "出生盘/年返照/问事时刻的真实星位、宫位、昼夜与事项条件",
                "操作": "三方主、Lots、相位、落宫、释放分配、profection、年主与择时规则",
                "输出": "本命事项、寿限年度触发或具体问占/行动条件",
            }
        )
    assert sum(int(r["章数"]) for r in cluster_rows) == 118
    write_tsv(CLUSTER_TSV, ["功能簇", "卷章", "章数", "字符数", "摘要", "输入", "操作", "输出"], cluster_rows)

    version_rows = [
        {"层": "Dorotheus诗作底层", "范围": "五卷技法核心", "身份": "1世纪希腊占星诗的内容层；希腊原诗非完整保存"},
        {"层": "波斯译与阿拉伯编本", "范围": "‘Umar al-Tabari传本", "身份": "经3世纪波斯译再入阿拉伯文；含重排、增删与后期材料可能"},
        {"层": "Dykes导论与英译编辑", "范围": "印刷页1-60及五卷题注", "身份": "现代译者分析、补题、移动标题、图表和交叉文献，不等于Dorotheus原文"},
        {"层": "Appendix A", "范围": "印刷页326起", "身份": "Pingree-Dykes correspondence，现代编辑史"},
        {"层": "Appendix B", "范围": "印刷页332起", "身份": "Dykes整理的Dorothean inceptions表"},
        {"层": "Appendix C", "范围": "印刷页334起", "身份": "希腊散文摘录及现代英译，须与‘Umar主体分账"},
        {"层": "Glossary/Bibliography/Index", "范围": "印刷页351-388", "身份": "现代检索层，不计五卷118章"},
        {"层": "2019更新第二版包装", "范围": "物理p1-p18及末页", "身份": "版权、广告、书目信息和封底"},
    ]
    write_tsv(VERSION_TSV, ["层", "范围", "身份"], version_rows)

    keyword_rows: list[dict[str, object]] = []
    for term in KEYWORDS:
        chapters = [f"{b}.{c}" for (b, c), body in chapter_texts.items() if re.search(re.escape(term), body, flags=re.I)]
        keyword_rows.append({"词项": term, "全文次数": len(re.findall(re.escape(term), text, flags=re.I)), "命中章数": len(chapters), "命中卷章": ",".join(chapters)})
    write_tsv(KEYWORD_TSV, ["词项", "全文次数", "命中章数", "命中卷章"], keyword_rows)

    # Required functional anchors in the five-book body.
    anchors = {(1, 2): r"exaltation", (1, 14): r"Lot of fathers", (1, 15): r"Lot of the mother", (3, 1): r"house-master", (4, 1): r"lord of the year", (5, 44): r"Head\s+of\s+the\s+Dragon"}
    for key, pattern in anchors.items():
        assert re.search(pattern, chapter_texts[key], flags=re.I), (key, pattern)

    sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    cluster_table = "\n".join(f"| {r['功能簇']} | {r['卷章']} | {r['章数']} | {r['字符数']} | {r['摘要']} |" for r in cluster_rows)
    chapter_table = "\n".join(f"| {r['卷']}.{r['章']} | {r['题名']} | {r['物理起页']}-{r['物理止页']} | {r['功能簇']} |" for r in chapter_rows)
    REPORT.write_text(f"""# 《Carmen Astrologicum》Dykes英译完整蒸馏（Codex，2026-08-30）

> 作者：Codex  
> 对象：`书籍/Carmen_Astrologicum_Dorotheus英译Dykes/ch001.txt`  
> 版本：Benjamin N. Dykes 2019 updated 2nd edition，基于‘Umar al-Tabari阿拉伯传本  
> 边界：补全文标准化覆盖；Hermes旺度/八锚对验只交叉引用，不重复计证。

## 一、覆盖与版本审计

- SHA-256：`{sha}`；物理页框`p1-p412` **412/412连续**，文本层非OCR。
- 五卷目录与正文题首双轨闭合：卷一30、卷二37、卷三2、卷四5、卷五44，共 **118/118章**。
- 当前书不是“1世纪希腊原诗的无损直译”。传承链至少是`Dorotheus希腊诗→波斯译→‘Umar al-Tabari阿拉伯编本→Dykes现代英译/编辑`；每层都可能重排、补缺或改写。
- Dykes十节导论、图表和大量题注属于现代编辑层。Appendix A是现代通信，B是现代整理表，C是希腊散文摘录；Glossary、Bibliography、Index也均未计入118章。

## 二、功能簇

| 功能簇 | 卷章 | 章数 | 字符数 | 摘要 |
|---|---:|---:|---:|---|
{cluster_table}

18簇合计118章。

## 三、五卷工程合同

1. **卷一，本命成长与财富**：以出生盘、三方主、旺度、好坏宫和Lots处理成长、父母、兄弟、资产与地位。
2. **卷二，婚育与星位组合**：从婚姻/子女Lots进入相位、行星会合和逐星落宫，是事项主星与planet-in-place规则库。
3. **卷三，寿命**：以releaser与house-master选择寿命主导点和主星，再按黄道分配推进。
4. **卷四，年度激活**：一宫一年profection选择年主，并结合本命根、年返照、过运处理疾病、死亡和年度事件。
5. **卷五，问占与择时**：输入问事/行动时刻，经上升、月亮状态、四角、主星和相位，输出建筑、交易、婚孕、旅行、诉讼、盗失、医疗等具体事项条件。

整机为`真实盘面输入→dignity/place/aspect状态→topic significator/Lot→distribution/profection/transit激活→事项输出`，属于 **real-coupled horoscopic base + significator/time-lord routing**。

## 四、对功能化与天干化曜的意义

- 这里的主星指派不是一种：宫主由星座几何关系产生，Lot主由计算点落宫产生，house-master由寿命条件选出，年主由profection到达宫位产生。
- 卷四明确给出`每一星座一年→到目标年所在星座→取该宫主为年主→回看本命根与年度状态`。这是可执行的时间主星系统，但键是年龄推进和宫位，不是十年干。
- 卷一、二的大量Lots则把父母、婚姻、子女、资产等事项编码为计算点，再由其主星承担事项角色。它与“给题域派主星”同功能，但公式依赖真实上升、日月和行星位置。
- 因此，Dorothean lord/Lot/time-lord功能源可判 **A**；“Carmen直接等于中国十干化曜表”判 **D**。从这些几何/时间主星机制改写为`年干→固定曜→禄暗福耗`的中间转换仍是 **GAP**。

三分法：已由任意公式、昼夜反向、旺度等细节锚锁定的中国七政四余件可判**同源**；只有“事项主星/时间主星”上位结构相似者，只能先判**平行或表面相似**，不能自动升级。

## 五、功能隐藏理论的约束

本书提供可被重键的模块，但不提供中国重键行为本身。要证明“法律压力导致功能隐藏”，仍需中国侧前后文本显示：原输入被删除、角色/输出结构保留，并有年代连续的中间版本。否则只能说工程上可拆、功能上可比，不能把可能性写成已发生的历史事实。

## 六、关键版本风险

- 卷三第一章被Dykes明确讨论为可能含较大波斯插入；不能整章无差别上溯到Dorotheus。
- Dykes在若干章移动或补出标题，例如卷五第2、4、5章；章节结构含现代编辑判断。
- Appendix C的希腊摘录可以校验阿拉伯主体，但不是第二部独立作品，也不能与同书主体重复计证。
- 现代导论中的谱系判断、重建盘和算法补足应与译文分账。

## 七、证据分级

- **A-（当前版本结构）**：412页、五卷118章双轨闭合。
- **A（功能存在）**：三方主、旺度、好坏宫、Lots、相位落宫、释放法、profection年主、年返照、过运与问占择时均可定位。
- **B+（整机模型）**：real-coupled盘面底盘＋事项主星/Lots＋时间主激活。
- **D**：本书直接生成中国十干化曜表。
- **GAP**：希腊原诗完整形态、波斯/阿拉伯各层改写边界、进入中国后的具体十干重键文本。

## 八、118章索引

| 卷章 | 题名 | 物理页 | 功能簇 |
|---:|---|---:|---|
{chapter_table}

## 九、产物

- `五卷章节索引_20260830_CarmenDykes_codex.tsv`
- `功能簇表_20260830_CarmenDykes_codex.tsv`
- `版本附录分层审计_20260830_CarmenDykes_codex.tsv`
- `关键词接口审计_20260830_CarmenDykes_codex.tsv`
- `工具/CarmenDykes完整蒸馏_codex.py`
""", encoding="utf-8")
    print({"pages": len(pages), "chapters": len(chapter_rows), "book_counts": BOOK_COUNTS, "clusters": len(cluster_rows), "appendix_page": page_at(text, appendix_start.end())})


if __name__ == "__main__":
    main()
