from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK_DIR = ROOT / "书籍" / "Tetrabiblos_托勒密Ashmand英译"
SOURCE = BOOK_DIR / "ch001.txt"
NAV = BOOK_DIR / "_目录.md"
CHAPTER_TSV = BOOK_DIR / "四卷章节索引_20260829_Tetrabiblos_codex.tsv"
CLUSTER_TSV = BOOK_DIR / "功能簇表_20260829_Tetrabiblos_codex.tsv"
VERSION_TSV = BOOK_DIR / "版本附录分层审计_20260829_Tetrabiblos_codex.tsv"
KEYWORD_TSV = BOOK_DIR / "关键词接口审计_20260829_Tetrabiblos_codex.tsv"
REPORT = BOOK_DIR / "蒸馏_20260829_TetrabiblosAshmand英译_codex.md"


BOOKS = [(1, "FIRST", 27), (2, "SECOND", 14), (3, "THIRD", 19), (4, "FOURTH", 10)]

CLUSTERS = [
    (1, 1, 3, "知识论与预知边界", "论证天文/占星知识的可得范围与用途"),
    (1, 4, 13, "星曜恒星季节与四角性质", "行星吉凶阴阳昼夜、日距、恒星、季节与四角"),
    (1, 14, 27, "星座配置与尊贵体系", "星座分类、相互配置、宫主、三方、旺、界、面与应用分离"),
    (2, 1, 4, "世俗占星总则与地理分野", "气候地域、三方行星与恒星的区域familiarity"),
    (2, 5, 10, "食彗事件判定", "日月食、受影响区域、时间、对象类别、性质、颜色与彗星"),
    (2, 11, 14, "年度朔与天气", "岁首新月、星座天气性质、局部天气与流星"),
    (3, 1, 4, "本命输入与上升度", "受孕/出生、上升度和本命论分区"),
    (3, 5, 10, "家庭与出生状态", "父母、兄弟、性别、双生、异常出生与不育成"),
    (3, 11, 15, "寿命与推运", "寿命、prorogatory places、Part of Fortune和推运方式示例"),
    (3, 16, 19, "身体与心智", "体貌气质、疾病损伤、心智品质与精神疾病"),
    (4, 1, 4, "财富地位与职业", "财富、等级、职业事项的主星与条件"),
    (4, 5, 8, "婚子友敌与旅行", "婚姻、子女、友敌、旅行等社会关系"),
    (4, 9, 9, "死亡方式", "死亡性质、地点和相关星位条件"),
    (4, 10, 10, "时期分配", "按主导星与周期划分人生时间"),
]

KEYWORDS = [
    "planet", "fixed star", "zodiac", "house", "triplicity", "exaltation", "term", "degree",
    "application", "separation", "eclipse", "comet", "climate", "weather", "ascending degree",
    "Part of Fortune", "prorog", "wealth", "rank", "employment", "marriage", "death", "periodical",
    "Centiloquy", "Almagest", "latitude", "longitude",
]


def cluster_for(book: int, chapter: int) -> tuple[str, str]:
    for b, start, end, name, summary in CLUSTERS:
        if b == book and start <= chapter <= end:
            return name, summary
    raise AssertionError((book, chapter))


def page_at(text: str, pos: int) -> int:
    hits = list(re.finditer(r"^=== p(\d+) ===\s*$", text[:pos], flags=re.M))
    return int(hits[-1].group(1)) if hits else 1


def normalize_title(raw: str) -> str:
    return " ".join(line.strip() for line in raw.splitlines() if line.strip())


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8-sig")
    nav = NAV.read_text(encoding="utf-8-sig")
    pages = [int(x) for x in re.findall(r"^=== p(\d+) ===\s*$", text, flags=re.M)]
    assert pages == list(range(1, 247)), (len(pages), pages[:3], pages[-3:])
    assert "246页" in nav and "文本层完整" in nav

    body_book_starts: dict[int, int] = {}
    for number, word, _ in BOOKS:
        hits = [m for m in re.finditer(rf"^BOOK THE {word}\s*$", text, flags=re.M) if m.start() > 10000]
        assert len(hits) == 1, (number, word, len(hits))
        body_book_starts[number] = hits[0].start()
    appendix_match = [m for m in re.finditer(r"^APPENDIX\s*$", text, flags=re.M) if m.start() > body_book_starts[4]]
    assert len(appendix_match) == 1
    appendix_pos = appendix_match[0].start()

    chapter_rows: list[dict[str, object]] = []
    chapter_texts: dict[tuple[int, int], str] = {}
    for idx, (book, _, expected) in enumerate(BOOKS):
        start = body_book_starts[book]
        end = body_book_starts[book + 1] if book < 4 else appendix_pos
        segment = text[start:end]
        headings = list(re.finditer(r"^CHAPTER (\d+)\.\s+(.+?)(?=\n\s*\n)", segment, flags=re.M | re.S))
        nums = [int(m.group(1)) for m in headings]
        assert nums == list(range(1, expected + 1)), (book, nums)
        for i, m in enumerate(headings):
            ch = int(m.group(1))
            absolute_start = start + m.start()
            absolute_end = start + (headings[i + 1].start() if i + 1 < len(headings) else len(segment))
            body = text[absolute_start:absolute_end].strip()
            chapter_texts[(book, ch)] = body
            cluster, summary = cluster_for(book, ch)
            chapter_rows.append(
                {
                    "卷": book,
                    "章": ch,
                    "题名": normalize_title(m.group(2)),
                    "起页": page_at(text, absolute_start),
                    "止页": page_at(text, absolute_end - 1),
                    "字符数": len(body),
                    "功能簇": cluster,
                    "功能摘要": summary,
                }
            )

    write_tsv(CHAPTER_TSV, ["卷", "章", "题名", "起页", "止页", "字符数", "功能簇", "功能摘要"], chapter_rows)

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
                "输入": "真实天象/星位、地理气候或出生时地",
                "操作": "性质分类、尊贵、相位、familiarity、推运与事项主星",
                "输出": "国家气候事件或个人生活事项的条件式判断",
            }
        )
    write_tsv(CLUSTER_TSV, ["功能簇", "卷章", "章数", "字符数", "摘要", "输入", "操作", "输出"], cluster_rows)

    version_rows = [
        {"层": "托勒密四卷正文", "范围": f"p{page_at(text, body_book_starts[1])}-p{page_at(text, appendix_pos-1)}", "身份": "四卷70章主体"},
        {"层": "Ashmand译者序与注", "范围": f"p8-p{page_at(text, body_book_starts[1]-1)}", "身份": "1822译者史论、引文和解释，不等于托勒密原文"},
        {"层": "Global Grey包装", "范围": "p2-p3", "身份": "2018电子版封面与版权元数据"},
        {"层": "附录1-2", "范围": f"p{page_at(text, appendix_pos)}起", "身份": "Almagest摘录，非Tetrabiblos四卷正文"},
        {"层": "附录3", "范围": "Appendix No.3", "身份": "Centiloquy百条；收入本电子本但不并入四卷70章"},
        {"层": "附录4", "范围": "Appendix No.4", "身份": "Zodiacal Planisphere图版/说明"},
    ]
    write_tsv(VERSION_TSV, ["层", "范围", "身份"], version_rows)

    keyword_rows: list[dict[str, object]] = []
    for term in KEYWORDS:
        count = len(re.findall(re.escape(term), text, flags=re.I))
        chapters = [f"{b}.{c}" for (b, c), body in chapter_texts.items() if re.search(re.escape(term), body, flags=re.I)]
        keyword_rows.append({"词项": term, "次数": count, "命中卷章": ",".join(chapters)})
    write_tsv(KEYWORD_TSV, ["词项", "次数", "命中卷章"], keyword_rows)

    assert len(chapter_rows) == 70
    assert sum(int(r["章数"]) for r in cluster_rows) == 70
    counts = {book: sum(int(r["卷"]) == book for r in chapter_rows) for book, _, _ in BOOKS}
    assert counts == {1: 27, 2: 14, 3: 19, 4: 10}
    sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    cluster_table = "\n".join(
        f"| {r['功能簇']} | {r['卷章']} | {r['章数']} | {r['字符数']} | {r['摘要']} |" for r in cluster_rows
    )
    chapter_table = "\n".join(
        f"| {r['卷']}.{r['章']} | {r['题名']} | {r['起页']}-{r['止页']} | {r['功能簇']} |" for r in chapter_rows
    )

    REPORT.write_text(
        f"""# 《Tetrabiblos》Ashmand英译完整蒸馏（Codex，2026-08-29）

> 作者：Codex  
> 对象：`书籍/Tetrabiblos_托勒密Ashmand英译/ch001.txt`  
> 版本层：Claudius Ptolemy四卷；J. M. Ashmand 1822英译；Global Grey 2018电子版  
> 边界：补全文覆盖，不重做Hermes八锚对验。

## 一、版本与结构审计

- 当前文件SHA-256：`{sha}`；页框`p1-p246` **246/246连续**。
- 四卷正文分别为27、14、19、10章，合计 **70/70章闭合**；没有用译者序或附录凑章数。
- 文本至少三层：托勒密四卷正文、1822 Ashmand译注、2018 Global Grey包装。Ashmand序中的占星史叙述和大量脚注不是托勒密原文。
- 附录含两项《Almagest》摘录、`Centiloquy`百条和黄道平面图。它们可作接受史/辅助材料，但不属于《Tetrabiblos》四卷70章主体，必须隔离。

## 二、功能簇

| 功能簇 | 卷章 | 章数 | 字符数 | 摘要 |
|---|---:|---:|---:|---|
{cluster_table}

14簇合计70章。

## 三、四卷各自的工程合同

### 3.1 第一卷：公共算子库

输入行星、恒星、太阳关系和黄道星座，建立吉凶、阴阳、昼夜、尊贵、界、三方、相位及应用/分离等公共算子。后续三卷调用这套状态语言。

### 3.2 第二卷：国家、地域与天气

输入气候区、地理区域、食、彗星、岁首新月与流星，经区域familiarity、时间和颜色/形态分类，输出国家人群、物种和天气事件。它是mundane astrology，不应与个人本命章混为一套输入。

### 3.3 第三卷：出生、家庭、寿命与身心

输入受孕/出生时刻、上升度和行星位置，经父母兄弟、性别双生、寿命、prorogation、Part of Fortune等模块，输出家属、身体、疾病和心智事项。

### 3.4 第四卷：社会事项与人生时期

按财富、等级、职业、婚姻、子女、友敌、旅行、死亡分题，最后用periodical divisions进行时间分配。整机是`real-coupled astronomical geometry + dignity/aspect operators + topic significators + directing/time division`。

## 四、与功能化框架的关系

- 《Tetrabiblos》可直接证明希腊化体系中存在宫主、三方主、旺、界、面、相位、事项主星与时期分配等功能件。
- 与中国七政四余逐技法出现相同任意细节时，可以判同源；只有上位功能相似时，仍可能是平行或表面相似。Hermes既有旺度与宿曜/聿斯锚负责具体裁决，本批不重复升级。
- 四卷并没有中国式`年干十键→十曜→禄暗福耗`表。托勒密提供的是几何位置与主星算子库，不能直接等同天干化曜。
- 因此：希腊化功能源为 **A**；《Tetrabiblos》直接生成中国年干化曜判 **D**；从功能库到年干重键的具体传播/改写文本仍 **GAP**。

## 五、功能隐藏理论的可用边界

本书显示一个技术体系可以被拆为输入、公共算子、事项路由与时间激活四层。若中国材料只保留事项角色而替换真实位置输入，可以描述为功能重写候选；但“宋禁必然导致这次重写”仍须法律条文、执行记录、前后技术文本和转换表共同证明，不能由结构可拆性反推历史因果。

## 六、四卷70章索引

| 卷章 | 题名 | 页框 | 功能簇 |
|---:|---|---:|---|
{chapter_table}

## 七、证据分级

- **A-（当前电子版本结构）**：246页、四卷70章连续闭合。
- **A（功能存在）**：尊贵、界、三方、相位、应用分离、食彗、出生上升、Part of Fortune、prorogation与时期分配均可定位。
- **B+（整机模型）**：天文几何底盘＋事项significator＋directing/time division。
- **D**：本书直接等于或直接生成中国年干化曜。
- **GAP**：希腊原文逐段校勘、Ashmand译注偏差、Centiloquy身份问题、进入中国化曜的连续重键文本。

## 八、产物

- `四卷章节索引_20260829_Tetrabiblos_codex.tsv`
- `功能簇表_20260829_Tetrabiblos_codex.tsv`
- `版本附录分层审计_20260829_Tetrabiblos_codex.tsv`
- `关键词接口审计_20260829_Tetrabiblos_codex.tsv`
- `工具/Tetrabiblos完整蒸馏_codex.py`
""",
        encoding="utf-8",
    )
    print({"pages": len(pages), "chapters": len(chapter_rows), "book_counts": counts, "clusters": len(cluster_rows), "appendix_page": page_at(text, appendix_pos)})


if __name__ == "__main__":
    main()
