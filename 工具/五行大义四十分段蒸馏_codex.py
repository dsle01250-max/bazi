from __future__ import annotations

import csv
import hashlib
import re
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "五行大义"
SOURCE = BOOK / "ch003.txt"
TSV = BOOK / "四十分段索引_20260829_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_五行大义_codex.md"


@dataclass(frozen=True)
class Unit:
    major: int
    sub: int
    title: str
    anchor: str | None
    min_line: int
    function: str
    coupling: str


UNITS = (
    Unit(1, 1, "释五行名", "第一释五行名夫万物", 23, "五行名称→时令方位与功用", "schematic_classification"),
    Unit(1, 2, "论支干名", "支干者，因五行而立之", 37, "十干十二支名称→日月/阴阳时序", "calendar_coupled"),
    Unit(2, 1, "辨体性", "体者，以形质为名", 99, "五行体质性用→王政与灾异", "analogical_governance"),
    Unit(3, 1, "大衍易动静数", "第一起大衍论易动静数", 135, "阴阳蓍数→动静爻", "schematic_number"),
    Unit(3, 2, "五行生成数", "第二论五行及生成数", 161, "一至十生成数→五行", "schematic_number"),
    Unit(3, 3, "支干数", "第三论支干数", 223, "十干十二支→数与阴阳", "calendar_schematic"),
    Unit(3, 4, "纳音数", "第四论纳音数", 273, "干支配合→纳音五行", "schematic_lookup"),
    Unit(3, 5, "九宫数", "第五论九宫数", 397, "九宫八卦→方位九州宿分", "spatial_schematic"),
    Unit(4, 1, "相生", "一者论相生", 657, "五行相生→父子/政官关系", "relation_operator"),
    Unit(4, 2, "生死所", "二者论生死所", 689, "五行十二阶段→支位生死", "calendar_schematic"),
    Unit(4, 3, "四时休王", "三者论四时休王", 731, "季节输入→王相休囚死", "calendar_coupled"),
    Unit(5, 1, "配支干", "第五论 配支干", 807, "五行→干支/方位/藏气", "calendar_schematic"),
    Unit(6, 1, "五行体杂", "一者论五行体杂", 945, "一行内异质体性并存", "classification"),
    Unit(6, 2, "支干杂", "支干杂者", 983, "支干内含多气→混合关系", "schematic_lookup"),
    Unit(6, 3, "方位杂", "三论方位杂", 1017, "三合/四方→五行跨方位分布", "spatial_schematic"),
    Unit(7, 1, "德", "第七论 德", 1045, "干支/月气→德救/刑罚", "calendar_schematic"),
    Unit(8, 1, "合", "孔子曰：“干，阳也", 1151, "干合＋日月会次×斗建→支六合", "astronomy_calendar_hybrid"),
    Unit(9, 1, "扶抑", "第九论 扶抑", 1273, "母子与旺衰→扶/抑吉凶", "relation_state"),
    Unit(10, 1, "相克", "克者，制罚为义", 1311, "五行强弱→克制/君臣官财", "relation_operator"),
    Unit(11, 1, "刑", "夫刑者，杀罚为名", 1367, "支支/干支/支干→刑", "schematic_relation"),
    Unit(12, 1, "害", "相害者，逆行相逢", 1411, "六合与冲破组合→六害", "derived_relation"),
    Unit(13, 1, "冲破", "冲破者，以其气相格对", 1439, "对位＋生死气→冲/破轻重", "spatial_state_relation"),
    Unit(14, 1, "配五色", "第一论配五色", 1485, "五行→正变色", "correspondence"),
    Unit(14, 2, "配声音", "第二论配声音", 1509, "五行→声/音/政", "correspondence"),
    Unit(14, 3, "配气味", "第三论配气味", 1555, "五行→气味药性", "correspondence"),
    Unit(14, 4, "配藏府", "第四论配藏府", 1715, "五行→脏腑经脉疾病", "medical_correspondence"),
    Unit(14, 5, "配五常", "第五论五常", 1983, "五行→仁礼义智信", "ethical_correspondence"),
    Unit(14, 6, "配五事", "第六论五事", 2033, "貌言视听思→政失灾应", "governance_correspondence"),
    Unit(15, 1, "律吕", "第十五论 律吕", 2065, "十二律历月与三统→音律时序", "calendar_numeric"),
    Unit(16, 1, "七政", "第十六论 七政", 2147, "日月五星/北斗/二十八宿→三套七政", "astronomy_significator"),
    Unit(17, 1, "八卦八风", None, 0, "电子正文缺失", "missing"),
    Unit(18, 1, "情性", "第十八论 情性", 2297, "五性六情→脏腑方位政性", "anthropological_correspondence"),
    Unit(19, 1, "治政", "第十九论 治政", 2393, "时令五行→政令→灾祥", "calendar_governance"),
    Unit(20, 1, "缺段（题名未见）", None, 0, "电子正文缺失", "missing"),
    Unit(21, 1, "缺段（题名未见）", None, 0, "电子正文缺失", "missing"),
    Unit(22, 1, "诸官", "第二十二论 诸官", 2489, "五行/星官→官制职能", "political_correspondence"),
    Unit(23, 1, "人配五行", "第一论人配五行", 2611, "禀五行气→性情形体寿禄", "natal_qi_model"),
    Unit(23, 2, "人游年年立", "第二者论人游年年立", 2795, "性别起宫＋卦变→游年吉凶方", "schematic_divination"),
    Unit(24, 1, "五灵", "第一者论五灵", 2831, "五灵六神→方位五行", "correspondence"),
    Unit(24, 2, "三十六禽", "第二者论三十六禽", 2885, "十二支×旦昼暮三禽→年命属类", "calendar_schematic"),
)

KEYWORDS = (
    "五行", "干", "支", "纳音", "九宫", "相生", "相克", "生死", "休王", "王相", "德",
    "合", "六合", "扶抑", "刑", "害", "冲破", "七政", "日月", "五星", "北斗", "二十八宿",
    "禄命", "年命", "游年", "命", "化曜", "十干化曜", "支干", "月建", "日月会",
)


def sha12(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def line_starts(text: str) -> tuple[list[str], list[int]]:
    lines = text.splitlines(keepends=True)
    starts = []
    offset = 0
    for line in lines:
        starts.append(offset)
        offset += len(line)
    return lines, starts


def locate(lines: list[str], unit: Unit) -> int | None:
    if unit.anchor is None:
        return None
    for index in range(max(unit.min_line - 1, 0), len(lines)):
        if unit.anchor in lines[index]:
            return index
    raise AssertionError(f"missing anchor after line {unit.min_line}: {unit.anchor}")


def build_rows(text: str) -> list[dict[str, object]]:
    lines, starts = line_starts(text)
    located = [locate(lines, unit) for unit in UNITS]
    present = [(index, line) for index, line in enumerate(located) if line is not None]
    if [line for _, line in present] != sorted(line for _, line in present):
        raise AssertionError("unit anchors are not increasing")
    rows = []
    for index, unit in enumerate(UNITS):
        line_index = located[index]
        if line_index is None:
            start = end = None
            body = ""
            line_start = line_end = None
        else:
            later_lines = [line for _, line in present if line > line_index]
            end_line = min(later_lines) if later_lines else len(lines)
            start = starts[line_index]
            end = starts[end_line] if end_line < len(starts) else len(text)
            body = text[start:end]
            line_start = line_index + 1
            line_end = end_line
        row: dict[str, object] = {
            "major": unit.major,
            "sub": unit.sub,
            "unit_id": f"{unit.major}.{unit.sub}",
            "title": unit.title,
            "present": "yes" if line_index is not None else "no",
            "line_start": line_start or "",
            "line_end": line_end or "",
            "char_start": start if start is not None else "",
            "char_end": end if end is not None else "",
            "chars": len(body),
            "sha12": sha12(body.encode("utf-8")) if body else "",
            "function": unit.function,
            "coupling": unit.coupling,
            "opening": re.sub(r"\s+", " ", body).strip()[:80],
        }
        row.update({f"kw_{keyword}": body.count(keyword) for keyword in KEYWORDS})
        rows.append(row)
    first_start = min(int(row["char_start"]) for row in rows if row["present"] == "yes")
    covered = first_start + sum(int(row["chars"]) for row in rows)
    assert covered == len(text), (first_start, covered, len(text))
    return rows


def validate(text: str, rows: list[dict[str, object]]) -> None:
    assert len(UNITS) == 40
    assert len({unit.major for unit in UNITS}) == 24
    assert len(rows) == 40
    missing = [row["unit_id"] for row in rows if row["present"] == "no"]
    assert missing == ["17.1", "20.1", "21.1"], missing
    required = (
        "凡二十四段，别而分之，合四十段", "有事于天，则用日，有事于地，则用辰",
        "日月会于诹訾之次", "斗建在寅，故寅与亥合", "王气中生者，其人王相，宜爵禄",
        "三种七政", "化曜",
    )
    for phrase in required[:-1]:
        assert phrase in text, phrase
    assert text.count("化曜") == 0
    assert text.count("十干化曜") == 0


def write_tsv(rows: list[dict[str, object]]) -> None:
    fields = [
        "major", "sub", "unit_id", "title", "present", "line_start", "line_end", "char_start", "char_end",
        "chars", "sha12", "function", "coupling", "opening", *[f"kw_{keyword}" for keyword in KEYWORDS],
    ]
    with TSV.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def write_report(text: str, rows: list[dict[str, object]]) -> None:
    present = [row for row in rows if row["present"] == "yes"]
    missing = [row for row in rows if row["present"] == "no"]
    inventory = []
    for path in sorted(BOOK.iterdir(), key=lambda p: p.name):
        if path.is_file() and path.name not in {TSV.name, REPORT.name}:
            layer = "modern_navigation" if path.name == "_目录.md" else (
                "modern_platform" if path.name in {"ch001.txt", "ch002.txt"} else "primary_text_transcription"
            )
            inventory.append((path.name, layer, path.stat().st_size, sha12(path.read_bytes())))

    lines = [
        "# 《五行大义》完整功能蒸馏（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-29  ",
        "底本：`书籍/五行大义/ch003.txt`（现代电子转录；无影印页码）",
        "",
        "## 一、覆盖与文本闭合",
        "",
        f"- 当前目录4文件全部审计：主体`ch003.txt`为{len(text):,}字符，另有平台简介、2022数字版权页和现代导航。",
        "- 序言自述“凡二十四段，别而分之，合四十段”。按其大段与子段结构重建40个规范位置。",
        f"- 实存 **{len(present)}/40** 分段，缺 **{len(missing)}**：第十七《八卦八风》、第二十、第二十一。电子本在第十六后直接进入第十八，在第十九后直接进入第二十二；不得以相近段落补写。",
        "- 第二十、第二十一的标题未在当前电子本中保存，本轮只登记跳号缺段，不借仓外目录补题名。",
        "- 当前转录无卷次、刊本、叶码信息；萧吉撰为文本题署与传统归属，本轮不做版本学升级。",
        "",
        "### 文件分层",
        "",
        "| 文件 | 层级 | 字节 | SHA256前12位 |",
        "|---|---|---:|---|",
    ]
    for name, layer, size, digest in inventory:
        lines.append(f"| `{name}` | {layer} | {size:,} | `{digest}` |")

    lines += [
        "",
        "## 二、24大段/40分段索引",
        "",
        "| 单元 | 标题 | 状态 | 字数 | 耦合态 | 功能 |",
        "|---|---|---|---:|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['unit_id']} | {row['title']} | {'实存' if row['present'] == 'yes' else '**缺**'} | "
            f"{int(row['chars']):,} | `{row['coupling']}` | {row['function']} |"
        )

    lines += [
        "",
        "## 三、功能架构",
        "",
        "### 1. 本书不是一套单一占术，而是关系运算基础库",
        "",
        "总输入包括五行、阴阳、十干十二支、四时月建、方位、数、日月五星和人政；核心操作包括生成、旺相休王、生死阶段、相生相克、德合、扶抑、刑害冲破和大规模类配；输出分流到历法、卜筮、医学、性情、政治、官制、个人寿禄和禽属。它提供后世术数共享的中间运算件，不等于某一完整排盘系统。",
        "",
        "### 2. 干支首先是历法/事件键，不是行星代号",
        "",
        "> 大挠……始作甲乙以名日，谓之干；作子丑以名月，谓之支。有事于天，则用日；有事于地，则用辰。",
        "",
        "这里给出的合同是：**天/日类事项→干；地/月辰类事项→支**。后续再把干支接入五行、数、阴阳、生死和关系表。文本没有“甲=某一真曜”的逐字结构；干支的功能是离散时间键和关系载体。",
        "",
        "### 3. 六合保存了明确的日月会次×斗建生成式",
        "",
        "> 正月，日月会于诹訾之次……斗建在寅，故寅与亥合。  ",
        "> 二月，日月会于降娄之次……斗建在卯，故卯与戌合。",
        "",
        "十二月逐项同式展开。其输入是月建支与该月日月会合所在岁次，操作是将两者配对，输出六组六合。故六合在本书这一解释中不是凭空查表，而是**真太阳/月会次的月度框架＋斗建月序**被离散化后的配对；这能说明配对表的历法来源，不等于恢复任何后世年支预测效力。",
        "",
        "### 4. 十二生死与旺相休王是状态机，不是藏干分日",
        "",
        "“生死所”把每一行沿十二支安排生、沐浴、冠带、临官、王、衰、病、死、墓、绝、胎、养；“四时休王”再用季节决定王相休囚死。功能合同为：**五行＋支位/季节→生命周期状态→有气无气与关系轻重**。这确是后世十二长生和旺衰系统的早期完整组件，但不提供月令藏干按日数司令，不能拿它直接证明藏干分野。",
        "",
        "### 5. 刑害冲破是由基础关系继续派生",
        "",
        "- 刑：支自刑、支刑干、干刑支三类，并以五行所胜解释。",
        "- 害：由六合对象与其冲破对象形成“弃本从外”的关系链，是二级派生算子。",
        "- 冲破：以对位为基础，再用生气/死气区分轻重；文本明确“四孟有生而无死，直冲而不破；四季有死而无生，直破而无冲”。",
        "",
        "因此这些并非同一层的并列表：合与对位提供基础拓扑，害和冲破再消费生死状态与其他关系。后世若只保留固定表，可能保留输出而丢失本书的生成解释。",
        "",
        "### 6. 七政有三种定义，必须分开",
        "",
        "> 七政……一云日月五星，合为七政；二云北斗七星为七政；三云二十八宿布在四方，方别七宿，共为七政。",
        "",
        "三者分别是行星系统、北斗政治/年命系统、四方宿群系统。共享“七政”一词不代表同一算法。日月五星段消费运行、迟疾、逆顺和失度；北斗段以星次分配州国、年命和六十甲子；二十八宿段分宫、度、州国和五行。蒸馏必须按输入和操作拆开，不能用词频合并。",
        "",
        "### 7. 个人禄命接口存在，但尚非子平四柱",
        "",
        "> 《禄命决》云：王气中生者，其人王相，宜爵禄；相气中生者，其人多官；死气中生者，其人多疾病短命。此并论其生月，当五行气盛衰时也。",
        "",
        "个人层合同是：**出生月所处五行气态＋所禀五行偏重→性情、形体、官禄、疾病、寿命**。另有性别起宫的游年卦变和十二支年命/三十六禽。它证明隋代汇编中已有个人出生时序→寿禄输出，但未见日主十神、四柱全输入或大运月柱算法，不能直接称为成熟子平。",
        "",
        "### 8. 宗法与国家秩序是运算语义，不是独立于术数的哲学外壳",
        "",
        "相生被解释为父子，相克为君臣/夫妇/官财，干合以夫妇从属说明，德刑按阴阳与月气轮转，治政则把五行时令转成具体政令和灾祥。换言之，关系表同时编码自然分类和宗法政治角色；这些语义会进入卜筮、择时和禄命输出。它支持“工程化关系角色”观察，但本书早于宋代，不能单独证明宋法压力导致隐藏。",
        "",
        "## 四、化曜专项",
        "",
        f"原始正文精确词计数：`化曜={text.count('化曜')}`、`十干化曜={text.count('十干化曜')}`。本书提供干支五行、六亲式君臣夫妇官财角色、七政和禄命接口，却没有**年干→十曜→禄暗福耗等角色**的化曜闭合表。",
        "",
        "功能上，它可作为化曜所调用的本土关系运算库：五行生克→官/夫/财/臣等角色早已成形；但“本书直接产生甲火乙孛曜序”没有文本证据。按三分法，这是**本土功能祖型/参数来源未决**，不是化曜母本直证。",
        "",
        "## 五、证据分级与边界",
        "",
        "1. **A级（当前转录文本结构）**：24大段/40分段为序言自述；当前仅37分段实存，缺段位置可机械复核。",
        "2. **A级（文本操作）**：干支日辰分工、六合生成式、十二生死、四时休王、刑害冲破和三种七政均有连续原文。",
        "3. **B+（功能谱系）**：本书保存了后世禄命/子平大量关系算子的隋代汇编形态；具体条目可能更早，但各引书独立年代须逐条核。",
        "4. **C（个人命理形态）**：生月气态→寿禄明确存在，但到四柱子平的中间传播和重键过程未由本书闭合。",
        "5. **GAP**：缺第17/20/21正文、可靠影印版本、卷叶信息，以及化曜具体曜序来源。",
        "",
        "## 六、诚实缺口",
        "",
        "- 当前只有现代电子转录，标点、异体字和引书文字未经影印校勘。",
        "- 第17、20、21正文缺失；第二十、二十一题名也须底本确认。",
        "- 本书大量引用纬书、五行书、禄命书和已佚材料；“萧吉时代文本可见”不等于引文原始年代已证。",
        "- 第23段的禄命与游年是接口，不足以填出后世完整命盘。",
        "- 对希腊、印度、阿拉伯材料的同源/传播/平行判断不在本轮；共享七政、五行或角色词不自动构成跨文明证据。",
        "",
        "## 七、关键词计数（ch003）",
        "",
        "| 词 | 次数 | 词 | 次数 |",
        "|---|---:|---|---:|",
    ]
    keys = list(KEYWORDS)
    if len(keys) % 2:
        keys.append("")
    half = len(keys) // 2
    for left, right in zip(keys[:half], keys[half:]):
        lines.append(f"| {left} | {text.count(left)} | {right} | {text.count(right) if right else ''} |")
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    text = SOURCE.read_text(encoding="utf-8")
    rows = build_rows(text)
    validate(text, rows)
    write_tsv(rows)
    write_report(text, rows)
    print(
        f"files=4 canonical=40 present={sum(r['present'] == 'yes' for r in rows)} "
        f"missing={sum(r['present'] == 'no' for r in rows)} chars={len(text)}"
    )
    print(f"source_sha12={sha12(SOURCE.read_bytes())} tsv={TSV} report={REPORT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
