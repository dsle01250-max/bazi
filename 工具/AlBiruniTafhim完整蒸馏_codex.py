from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "AlBiruni_Elements_of_Astrology英译"
SOURCE = BOOK / "ch001.txt"
NAV = BOOK / "_目录.md"
INDEX_TSV = BOOK / "编号问答索引_20260829_AlBiruniTafhim_codex.tsv"
CLUSTER_TSV = BOOK / "功能簇表_20260829_AlBiruniTafhim_codex.tsv"
VERSION_TSV = BOOK / "版本语言层审计_20260829_AlBiruniTafhim_codex.tsv"
KEYWORD_TSV = BOOK / "关键词接口审计_20260829_AlBiruniTafhim_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_AlBiruniTafhimRamsayWright英译_codex.md"


CLUSTERS = [
    (1, 71, "几何与比例", "欧几里得式形体、比例、圆与立体定义"),
    (72, 119, "算术代数与记数", "数类、运算、十进位、代数和字母记数"),
    (120, 208, "天球星曜与轨道", "天球、坐标圈、星座月宿、日月五星轨道和运动"),
    (209, 240, "地球测量与地理", "地球尺度、经纬、晷影、方位、七气候与地理分区"),
    (241, 268, "升度合相与食", "同升、上升宫、木土合、朔望阶段及日月食"),
    (269, 323, "纪年历法与节日", "日月年、置闰、各民族月份纪元、节日和历页"),
    (324, 346, "星盘仪器", "星盘部件、类型、构造与测量用途"),
    (347, 380, "星座性质与相互关系", "星座性质、事项象征、相位、三方和黄道分区"),
    (381, 447, "行星性质与尊贵", "行星性质、时日主、事项象征、年限、行星期、宫旺三方相位"),
    (448, 460, "星座细分", "半宫、面、偕升、十度区、界、九分十二分和度性"),
    (461, 474, "宫位事项", "本命与卜问宫义、器官能力、宫组三分与六分"),
    (475, 479, "福点与诸点", "福点及同型计算的事项Lots"),
    (480, 480, "签箭与动物征兆", "两箭签法、动物征兆及其行星解释争议"),
    (481, 514, "配置状态与力量判别", "日距、应用分离、接纳、尊贵次序、干扰和强弱"),
    (515, 530, "判断总则与时间主", "五类问题、年主、寿主、出生校正、择时及一般问占"),
]

KEYWORDS = [
    "geometry", "arithmetic", "celestial sphere", "planet", "ecliptic", "latitude",
    "longitude", "eclipse", "calendar", "astrolabe", "signs", "triplicities",
    "domiciles", "exaltation", "terms", "houses", "part of fortune", "lots",
    "firdaria", "lord of the year", "salkhud", "hyleg", "kadkhuda", "tasyir",
    "application", "separation", "election", "nativity", "horary",
]


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def page_at(text: str, pos: int) -> int:
    matches = list(re.finditer(r"^=== p(\d+) ===\s*$", text[:pos], flags=re.M))
    return int(matches[-1].group(1)) if matches else 1


def cluster_for(number: int) -> tuple[str, str]:
    for start, end, name, summary in CLUSTERS:
        if start <= number <= end:
            return name, summary
    raise AssertionError(number)


def heading_excerpt(body: str) -> str:
    lines = []
    for line in body.splitlines()[:8]:
        clean = " ".join(line.split())
        if clean and not clean.startswith("=== p"):
            lines.append(clean)
        if len(" ".join(lines)) >= 100:
            break
    return " ".join(lines)[:180]


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8-sig")
    nav = NAV.read_text(encoding="utf-8-sig")
    pages = [int(x) for x in re.findall(r"^=== p(\d+) ===\s*$", text, flags=re.M)]
    assert pages == list(range(1, 355)), (len(pages), pages[:3], pages[-3:])
    assert "354页" in nav and "文本层完整" in nav

    # The first numbered item in the body follows the table of contents and notes.
    first = [m for m in re.finditer(r"^1\. 81-handasah\.", text, flags=re.M)]
    assert len(first) == 1
    body_start = first[0].start()
    candidates: dict[int, list[int]] = {}
    for number in range(1, 531):
        candidates[number] = [body_start + m.start() for m in re.finditer(rf"^{number}[\.,]\s", text[body_start:], flags=re.M)]
    exact: dict[int, int] = {530: candidates[530][-1]}
    ceiling = exact[530]
    for number in range(529, 0, -1):
        eligible = [pos for pos in candidates[number] if body_start <= pos < ceiling]
        if eligible:
            exact[number] = eligible[-1]
            ceiling = exact[number]
    assert len(exact) >= 400, (len(exact), sorted(set(range(1, 531)) - set(exact)))
    exact_items = sorted(exact.items())
    assert [pos for _, pos in exact_items] == sorted(pos for _, pos in exact_items), "visible item headings are not monotonic"
    index_match = re.search(r"^=== p352 ===\s*$", text[exact[530]:], flags=re.M)
    assert index_match is not None
    index_start = exact[530] + index_match.start()

    rows: list[dict[str, object]] = []
    bodies: dict[int, str] = {}
    for number in range(1, 531):
        if number in exact:
            start = exact[number]
            following = [pos for n, pos in exact_items if n > number]
            end = following[0] if following else index_start
            body = text[start:end].strip()
            bodies[number] = body
            page_start = page_at(text, start)
            page_end = page_at(text, max(start, end - 1))
            status = "编号候选可定位"
            excerpt = heading_excerpt(body)
            chars = len(body)
        else:
            prev_positions = [pos for n, pos in exact_items if n < number]
            next_positions = [pos for n, pos in exact_items if n > number]
            inferred = next_positions[0] if next_positions else prev_positions[-1]
            page_start = page_at(text, inferred)
            page_end = page_start
            status = "目录有号_OCR题首缺失"
            excerpt = ""
            chars = 0
        cluster, summary = cluster_for(number)
        rows.append(
            {
                "编号": number,
                "题首状态": status,
                "起页": page_start,
                "止页": page_end,
                "可分配字符数": chars,
                "功能簇": cluster,
                "目录定义": summary,
                "题首摘录_OCR": excerpt,
            }
        )
    assert len(rows) == 530
    write_tsv(INDEX_TSV, ["编号", "题首状态", "起页", "止页", "可分配字符数", "功能簇", "目录定义", "题首摘录_OCR"], rows)

    cluster_rows: list[dict[str, object]] = []
    for start, end, name, summary in CLUSTERS:
        subset = [r for r in rows if start <= int(r["编号"]) <= end]
        cluster_rows.append(
            {
                "功能簇": name,
                "编号范围": f"{start}-{end}",
                "条数": len(subset),
                "可见题首": sum(r["题首状态"] == "编号候选可定位" for r in subset),
                "OCR缺号": sum(r["题首状态"] != "编号候选可定位" for r in subset),
                "可分配字符数": sum(int(r["可分配字符数"]) for r in subset),
                "摘要": summary,
                "输入": "数学量、真实天象/星位、历日、出生或问事条件",
                "操作": "定义测算、坐标/历法换算、尊贵相位、事项主星与时间主判别",
                "输出": "可测天文历法量、盘面状态或事项/时期判断",
            }
        )
    assert sum(int(r["条数"]) for r in cluster_rows) == 530
    write_tsv(CLUSTER_TSV, ["功能簇", "编号范围", "条数", "可见题首", "OCR缺号", "可分配字符数", "摘要", "输入", "操作", "输出"], cluster_rows)

    version_rows = [
        {"层": "Al-Biruni原著", "范围": "编号1-530", "身份": "1029年Ghaznah成书的问答式数学、天文、历法与占星教材"},
        {"层": "阿拉伯文/波斯文传本", "范围": "对页原文层", "身份": "以British Museum MS Or. 8349等为底本；当前OCR并排混入拉丁转写"},
        {"层": "Ramsay Wright英译注", "范围": "1934版前言、英译、注释、索引", "身份": "译者层；Wright逝世后由同事补索引"},
        {"层": "Antioch Gate包装", "范围": "p1-p2", "身份": "2007电子包装与版权声明，不是原著内容"},
        {"层": "当前文本提取", "范围": "p1-p354", "身份": "页框连续，但并排文字、旧字体和图表造成大量OCR噪声"},
    ]
    write_tsv(VERSION_TSV, ["层", "范围", "身份"], version_rows)

    keyword_rows: list[dict[str, object]] = []
    for term in KEYWORDS:
        hits = [n for n, body in bodies.items() if re.search(re.escape(term), body, flags=re.I)]
        keyword_rows.append(
            {
                "词项": term,
                "全文次数": len(re.findall(re.escape(term), text, flags=re.I)),
                "命中编号数": len(hits),
                "命中编号": ",".join(map(str, hits)),
            }
        )
    write_tsv(KEYWORD_TSV, ["词项", "全文次数", "命中编号数", "命中编号"], keyword_rows)

    # Hard anchors from the printed table of contents and body.
    for term in ["Firdaria", "Domiciles", "TERMS", "PART OF FORTUNE", "LORD OF THE YEAR"]:
        assert re.search(term, text, flags=re.I), term
    assert re.search("lord of the year", bodies[520], flags=re.I)
    sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    cluster_table = "\n".join(
        f"| {r['功能簇']} | {r['编号范围']} | {r['条数']} | {r['可见题首']} | {r['OCR缺号']} | {r['摘要']} |" for r in cluster_rows
    )
    anchors = [436, 437, 438, 439, 440, 443, 453, 454, 461, 475, 480, 493, 515, 520, 521, 522, 523, 527, 530]
    anchor_table = "\n".join(
        f"| {n} | {next(r['起页'] for r in rows if r['编号'] == n)} | {next(r['题首状态'] for r in rows if r['编号'] == n)} | {heading_excerpt(bodies[n]) if n in bodies else '目录定位；OCR题首缺失'} |" for n in anchors
    )
    visible_count = len(exact)
    missing_count = 530 - visible_count
    REPORT.write_text(
        f"""# 《Al-Biruni Tafhim》Ramsay Wright英译完整蒸馏（Codex，2026-08-29）

> 作者：Codex  
> 对象：`书籍/AlBiruni_Elements_of_Astrology英译/ch001.txt`  
> 边界：蒸馏当前354页英译文本层；Hermes既有旺度/八锚分析只交叉引用，不重复计证。

## 一、版本与覆盖审计

- 当前文件SHA-256：`{sha}`；页框`p1-p354`为 **354/354连续**。
- 正文是编号问答而非章体。目录给出1—530的连续目标号，正文也从1起并达到530；本批建立 **530/530目标登记行**。受多栏、内部列表和表格OCR影响，反向单调约束后只有 **{visible_count}个编号候选可定位，{missing_count}个目录号缺失**，不能伪称530个题首均已逐字恢复。卷末索引和前部目录中的重复编号未复计。
- 版本至少五层：1029年Al-Biruni原著、阿拉伯/波斯文传本、1934年Ramsay Wright英译注、2007 Antioch Gate包装、当前PDF文本提取。Wright英译、后补索引和电子包装均不得倒灌为1029原文。
- 原版采用原文与英译对页，当前抽取把多栏、转写、页眉脚注和图表混入同一流。编号边界可靠度高于单字OCR；关键术语仍须回影印核字。

## 二、530问功能簇

| 功能簇 | 编号 | 目标条数 | 可见题首 | OCR缺号 | 摘要 |
|---|---:|---:|---:|---:|---|
{cluster_table}

15簇合计530问。目录不是装饰：前346问先建立几何、算术、天球、地理、历法和星盘仪，347问以后才进入星座、行星、尊贵、宫位、Lots和判断术。

## 三、整部书的工程结构

`数学定义与比例 → 天球/地球坐标与真实星曜运动 → 历法和仪器 → 星座行星状态语言 → 宫位/Lots/配置 → 年主、寿主、择时和问占输出`

这说明《Tafhim》不是只列占断符号。其占星层建立在可测量的天文历法底盘上；尊贵、宫位、Lots和时间主则是盘面角色路由。故整机属于 **real-coupled底盘 + significator/time-lord应用层**。

## 四、关键接口定位

| 编号 | 页框 | 题首状态 | 题首摘录（当前OCR） |
|---:|---:|---|---|
{anchor_table}

- 436—439：行星orb/years与Firdaria，属于人生时期主星轮值。
- 440—447：宫、失势、旺陷、三方主、相位与友敌。
- 453—454：Terms及其主星，是星座内不等分段的细主星机制。
- 461—474：宫位事项；475—479：Fortune及同型Lots；480已转入签箭与动物征兆，单列而不混入Lots。
- 493—514：尊贵次序、接纳、干扰、应用/分离与强弱状态。
- 515—530：判断总则、520年主、521—523寿主/定命条件、524—526出生程序与校正、527择时、528—530一般问占。

## 五、对天干化曜的意义

《Tafhim》可以直接坐实三个功能件：

1. **时间键→主星**：Firdaria和Lord of the Year确实存在；
2. **事项→主星/点**：宫位与Lots把财富、亲属、权位等题域交给特定点和其主星；
3. **星位状态→可用性**：宫旺界、相位、接纳、应用分离和强弱决定行星能否承担角色。

但它没有中国式`十年干→十曜/九曜→禄暗福耗等固定角色表`。所以：功能祖型存在为 **A**；“《Tafhim》直接就是天干化曜母本”判 **D**；从希腊化/波斯时间主与Lots到中国年干重键表的具体转换链仍为 **GAP**。

Firdaria与化曜都可抽象为“时间键选择主星”，但Firdaria以人生年龄和昼夜等为键，化曜以年干为键；键、序列和输出角色均不同。这里只能判功能同族，不能以相似结构冒充逐位传承。

## 六、对“功能隐藏/工程化代称”的约束

本书证明完整技术可以拆成天文输入、状态算子、事项路由、时间激活四层，因此后世只保留后两层在工程上是可能的。它并不单独证明中国发生过这种隐藏，也不证明原因必为宋代法律。历史论证仍需前后文本、法律执行记录与转换中间件；没有转换表时，不能由结果结构倒推唯一母本。

## 七、证据分级与缺口

- **A-（当前版本结构）**：354页连续；目录目标号1—530，正文达到530；{visible_count}个编号候选可定位、{missing_count}个目录号因OCR缺失，已分别标记。
- **A（功能存在）**：数学天文前置、Firdaria、年主、宫旺界、宫位、Lots、接纳、择时均可定位。
- **B+（功能模型）**：real-coupled天文底盘＋significator/time-lord应用层。
- **D**：本书直接等于或直接生成中国十干化曜表。
- **GAP**：阿拉伯/波斯原文逐字校勘、各传本差异、具体入华转换文本、十干重键与曜序设计依据。

## 八、产物

- `编号问答索引_20260829_AlBiruniTafhim_codex.tsv`
- `功能簇表_20260829_AlBiruniTafhim_codex.tsv`
- `版本语言层审计_20260829_AlBiruniTafhim_codex.tsv`
- `关键词接口审计_20260829_AlBiruniTafhim_codex.tsv`
- `工具/AlBiruniTafhim完整蒸馏_codex.py`
""",
        encoding="utf-8",
    )
    print({"pages": len(pages), "target_items": len(rows), "visible_headings": len(exact), "ocr_missing": 530-len(exact), "clusters": len(cluster_rows), "first_page": rows[0]["起页"], "last_page": rows[-1]["止页"]})


if __name__ == "__main__":
    main()
