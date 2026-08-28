from __future__ import annotations

import csv
import hashlib
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "天官五星集腋"
SOURCE = BOOK / "卷一.txt"
TSV = BOOK / "分段索引_20260829_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_天官五星集腋_codex.md"


@dataclass(frozen=True)
class Section:
    title: str
    anchor: str
    function: str
    coupling: str


SECTIONS = (
    Section("八门起例与天文底盘", "卷一天官五星全文原文", "历法、宿度、曜行度与年干诸星起例", "mixed"),
    Section("安命、命度与行限", "安命度法", "太阳宫度＋生时生成命宫命度，再分十二宫和限度", "real_coupled"),
    Section("天官八法与星盘语法", "天官八法", "经络贯串填冲守钓及星宫度强弱生克语法", "real_coupled_overlay"),
    Section("垣殿庙旺喜乐图", "星辰入垣图", "宫度尊贵状态与用神判定", "table_coupled"),
    Section("十干化曜与六亲重键", "天官十于化曜起例", "年干→十曜→十神六亲角色；天官取正官化曜", "schematic_key_real_planet"),
    Section("贵格、天官主宰与救应", "天官五星贵格总论", "天官登驾、伤官生财、魁星及财官印煞救应", "hybrid"),
    Section("命度、太阴纳甲与宿度细则", "五星命度要诀", "度主优先、太阴身主、晨昏度、月相纳甲、逐宿度性", "mixed"),
    Section("十二宫专题与逐年断法", "天官十二宫", "十二宫事项主星、男女疾厄、官财妻嗣及逐年格", "hybrid"),
)

KEYWORDS = (
    "年干", "化曜", "十干", "天官", "天禄", "天暗", "天福", "天耗", "天荫", "天贵",
    "天刑", "天印", "天囚", "天权", "比肩", "劫财", "食神", "伤官", "偏财", "正财",
    "七煞", "正官", "枭神", "正印", "太阳", "太阴", "命宫", "命度", "度主", "宫主",
    "行限", "经", "络", "贯", "串", "填", "冲", "守", "钓", "庙旺", "喜乐", "四柱",
)

HUAYAO = {
    "甲": "火", "乙": "孛", "丙": "木", "丁": "金", "戊": "土",
    "己": "月", "庚": "水", "辛": "气", "壬": "计", "癸": "罗",
}

ROLES = {
    "天禄": "比肩", "天暗": "劫财", "天福": "食神", "天耗": "伤官", "天荫": "偏财",
    "天贵": "正财", "天刑": "七煞", "天印": "正官", "天囚": "枭神", "天权": "正印",
}


def compact(text: str) -> str:
    return re.sub(r"\s+", "", text)


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def first_sentence(text: str, limit: int = 70) -> str:
    clean = re.sub(r"\s+", " ", text).strip()
    match = re.search(r"[。！？]", clean)
    end = match.end() if match else min(len(clean), limit)
    return clean[: min(end, limit)]


def split_source(text: str) -> list[tuple[Section, str]]:
    starts = []
    for section in SECTIONS:
        pos = text.find(section.anchor)
        if pos < 0:
            raise AssertionError(f"missing anchor: {section.anchor}")
        starts.append(pos)
    if starts != sorted(starts) or len(set(starts)) != len(starts):
        raise AssertionError(f"anchors not strictly increasing: {starts}")
    result = []
    for index, section in enumerate(SECTIONS):
        end = starts[index + 1] if index + 1 < len(starts) else len(text)
        result.append((section, text[starts[index]:end]))
    if sum(len(body) for _, body in result) != len(text):
        raise AssertionError("section character count does not close")
    return result


def validate(text: str, sections: list[tuple[Section, str]]) -> None:
    assert len(text) == 32729, f"unexpected source length: {len(text)}"
    assert len(sections) == 8
    for stem, planet in HUAYAO.items():
        assert stem in text and planet in text
    for label, role in ROLES.items():
        assert label in text and role in text
    required = (
        "以年干横取", "年干一字", "如八字四柱取用", "太阳十干变曜不化",
        "安命度法", "以生时加太阳宫", "度主重于宫主", "天官一星为主宰",
    )
    for phrase in required:
        assert phrase in text, f"missing required phrase: {phrase}"


def write_tsv(text: str, sections: list[tuple[Section, str]]) -> None:
    fields = [
        "section_id", "title", "start", "end", "chars", "sha12", "function", "coupling",
        "opening", *[f"kw_{kw}" for kw in KEYWORDS],
    ]
    with TSV.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        offset = 0
        for index, (section, body) in enumerate(sections, 1):
            row = {
                "section_id": index,
                "title": section.title,
                "start": offset,
                "end": offset + len(body),
                "chars": len(body),
                "sha12": sha12(body),
                "function": section.function,
                "coupling": section.coupling,
                "opening": first_sentence(body),
            }
            row.update({f"kw_{kw}": body.count(kw) for kw in KEYWORDS})
            writer.writerow(row)
            offset += len(body)


def file_inventory() -> list[tuple[str, str, int, str]]:
    rows = []
    for path in sorted(BOOK.iterdir(), key=lambda p: p.name):
        if not path.is_file() or path.name in {TSV.name, REPORT.name}:
            continue
        data = path.read_bytes()
        if path.name == "卷一.txt":
            layer = "primary_ocr_transcription"
        elif "精读_Claude-A" in path.name:
            layer = "prior_research_note"
        else:
            layer = "other"
        rows.append((path.name, layer, len(data), hashlib.sha256(data).hexdigest()[:12]))
    return rows


def write_report(text: str, sections: list[tuple[Section, str]]) -> None:
    inventory = file_inventory()
    totals = Counter()
    for keyword in KEYWORDS:
        totals[keyword] = text.count(keyword)

    lines = [
        "# 《天官五星集腋》完整功能蒸馏（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-29  ",
        "底本：`书籍/天官五星集腋/卷一.txt`；三份`*_精读_Claude-A.md`仅作既有研究交叉核对",
        "",
        "## 一、覆盖与版本边界",
        "",
        f"- 当前目录共 **{len(inventory)}** 个输入文件：1份原始OCR转录、3份既有精读笔记；四文件全部审计。",
        f"- 原始转录为单行 **{len(text):,}** 字，按8个稳定语义锚点切分，8/8闭合；切分只恢复功能段，不声称恢复原刊叶次。",
        "- 文件名虽作`卷一.txt`，其正文包含卷一核心起例、化曜理论、贵格、十二宫断等连续材料；Claude-A笔记称OCR内容跨卷一二页面。没有卷二至四独立OCR/PDF底本，故本报告不能冒充四卷校本。",
        "- “清廖瀛海辑/著”等身份只按当前转录内部题署记录；缺版本影印、刊年和叶码，本轮不做书志学升级。",
        "",
        "### 文件层清单",
        "",
        "| 文件 | 层级 | 字节 | SHA256前12位 |",
        "|---|---|---:|---|",
    ]
    for name, layer, size, digest in inventory:
        lines.append(f"| `{name}` | {layer} | {size:,} | `{digest}` |")

    lines += [
        "",
        "## 二、八段功能索引",
        "",
        "| # | 功能段 | 字数 | 耦合态 | 输入→操作→输出 |",
        "|---:|---|---:|---|---|",
    ]
    for index, (section, body) in enumerate(sections, 1):
        lines.append(
            f"| {index} | {section.title} | {len(body):,} | `{section.coupling}` | {section.function} |"
        )

    lines += [
        "",
        "## 三、核心机器",
        "",
        "### 1. 真曜星盘底盘（real-coupled）",
        "",
        "> 安命度法：以生时加太阳宫，顺数遇卯，即是命宫也……以太阳之度对着命宫之度，即是命度也。",
        "",
        "基础输入是出生时刻、太阳宫度、十一曜位置、二十八宿度和宫界；操作包括安命、定命度、逆布十二宫、按命度行限，以及经络贯串、填冲守钓、向背迎送等空间关系；输出为身命、官福、田财、妻嗣及流年事项。这里不是只借星名，关键步骤确实消费天体宫度和宿度。",
        "",
        "### 2. 年干化曜重键（schematic key）",
        "",
        "> 天官十干化曜起例：甲火、乙孛、丙木、丁金、戊土、己太阴、庚水、辛气、壬计、癸罗。  ",
        "> 天官五星……根源则皆自年干变化，故年干一字，即如四柱之日元也，而六亲名义因从此起焉。  ",
        "> 看化曜六亲诀，阴阳互看，如八字四柱取用。",
        "",
        "十干表本身不读取行星真位：",
        "",
        "| 年干 | 化曜 | 年干 | 化曜 |",
        "|---|---|---|---|",
    ]
    items = list(HUAYAO.items())
    for left, right in zip(items[:5], items[5:]):
        lines.append(f"| {left[0]} | {left[1]} | {right[0]} | {right[1]} |")

    lines += [
        "",
        "文本又把同一套阴阳生克关系命名为十个事项角色：",
        "",
        "| 天官名 | 十神功能 | 天官名 | 十神功能 |",
        "|---|---|---|---|",
    ]
    role_items = list(ROLES.items())
    for left, right in zip(role_items[:5], role_items[5:]):
        lines.append(f"| {left[0]} | {left[1]} | {right[0]} | {right[1]} |")

    lines += [
        "",
        "这一步的合同是：**年干（离散键）→阴阳五行生克（操作）→十神角色（中间层）→对应化曜（角色载体）**。文本自称借四柱取用法，不需要外部研究者猜“甲等于哪颗星”的哲学意义。",
        "",
        "### 3. 两层合成，而非纯真天文或纯查表",
        "",
        "天官（官星）不是另一颗天体，而是“正官”角色落到十曜后的主曜。原文举例“甲年以辛气为天官”“壬月官星”，分别可由甲的正官辛→辛化气、壬的正官己→己化月复算。得到角色曜后，仍要查看该曜真实落宫、入宿、经络贯串、庙旺休囚和与其他曜的几何关系。",
        "",
        "因此本书的完整引擎是：",
        "",
        "**出生时刻＋真曜宫宿度（天文输入）→命宫/命度/限盘（真曜底盘）＋年干→十神→化曜（离散角色重键）→把角色曜重新投回真盘→宫度强弱与几何关系→官财妻嗣等事项输出。**",
        "",
        "这应标为`hybrid`：角色指派环节是schematic，角色落盘后的判断仍real-coupled。把整书一概称为“脱耦合虚体”会丢掉后半条真位运算；把化曜表本身称为真天文也同样错误。",
        "",
        "### 4. 天官吉凶诸星与十干本气化曜须分表",
        "",
        "开篇另有“天官吉凶星例，以年干横取”，列文星、魁星、印星、催官、禄神、喜神、科名、嗣星等专名significator。它与甲火乙孛等本气化曜不是同一张表：前者按专题直接横取，后者先建立十曜载体再分配六亲角色。当前OCR列序交错，专名诸星表不能可靠逐格复原；本轮只确认其存在和功能，不伪造闭合数表。",
        "",
        "### 5. 太阳例外是文本内规则，不外推为政治隐喻因果",
        "",
        "> 太阳十干变曜不化，只从地曜所值……日为君父得位。",
        "",
        "十干化曜实际使用月、五星、气孛罗计十曜，太阳被排除。文本同时把太阳称为君父，可确认“太阳不参与十干变曜”与“君父象”在书内共存；但仅凭这一书不能证明排除太阳是因宋代宗法或禁令造成，政治隐藏因果仍需法律和版本传播链。",
        "",
        "## 四、对功能化复原的证据价值",
        "",
        "1. **A级文本结构证据（限当前转录）**：作者明说年干如日元、六亲如四柱取用；化曜确是把十神功能分配给十曜，不是死符号逐字对译。",
        "2. **A级操作证据（限当前转录）**：安命、命度、限法和八法消费太阳及诸曜宫宿度；系统不是只有年干查表。",
        "3. **B级框架结论**：本书展示了一种“本土十神关系引擎＋七政真曜盘”的工程合成，是研究天干化曜功能化的核心中国侧材料。",
        "4. **C级历史来源问题**：现有电子转录缺可靠刊本信息，且卷二至四独立底本未入库；不能据此确定该合成首次出现年代。",
        "5. **GAP**：本书不能单独证明希腊占星、宋代禁令或宗法冲突导致化曜隐藏，也不能证明甲火乙孛具体参数来自哪一外部表。功能机制已明，传播因果未闭合。",
        "",
        "按跨文明三分法，本报告只处理**中国文本内部的功能机制**；对希腊/印度/阿拉伯的同源、传播或平行关系不在本轮裁决。",
        "",
        "## 五、既有精读交叉核对",
        "",
        "- `卷一_精读_Claude-A.md`对核心OCR作了五段精读，支持十干化曜、六亲角色、天官正官曜、八法和太阳例外；本报告未改写该文件。",
        "- `卷二_精读_Claude-A.md`记录卷二扫描图的四时/宫宿宜忌，并指出中后段与当前OCR重叠；因扫描原件不在本目录，本轮把它列为研究笔记而非独立见证。",
        "- `卷三四_精读_Claude-A.md`记录望斗经、十一曜源髓歌、岁差和庙旺度；同理不把笔记摘录提升为本轮可逐字复核的原文层。",
        "- 本轮与既有精读没有核心结论冲突，主要新增的是：把“年干角色重键”和“真曜落盘运算”明确拆成两个耦合态，并以可复现分段索引固定覆盖边界。",
        "",
        "## 六、诚实缺口",
        "",
        "1. 缺卷二至四独立OCR/PDF或网页归档，无法完成四卷叶级校勘；当前完成的是仓库现存4文件审计。",
        "2. 原始OCR为单行且存在“十于/四桂/臬神”等错识；本报告只采用多处互证的规则，不用它校定冷僻字。",
        "3. “天官吉凶星例”密表列序严重错乱，未输出伪精确逐干表；需要高清表图后另做结构化校录。",
        "4. 书的刊年、廖瀛海身份、与耶律楚材天官传统的文本关系均未做版本学核验。",
        "5. 本书证明功能合成存在，不证明宋代法律压迫是其历史原因；法律缺口仍须独立材料补齐。",
        "",
        "## 七、关键词计数（原始OCR）",
        "",
        "| 词 | 次数 | 词 | 次数 |",
        "|---|---:|---|---:|",
    ]
    pairs = list(KEYWORDS)
    if len(pairs) % 2:
        pairs.append("")
    half = len(pairs) // 2
    for left, right in zip(pairs[:half], pairs[half:]):
        lines.append(f"| {left} | {totals[left]} | {right} | {totals[right] if right else ''} |")

    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    text = SOURCE.read_text(encoding="utf-8")
    sections = split_source(text)
    validate(text, sections)
    write_tsv(text, sections)
    write_report(text, sections)
    print(f"files={len(file_inventory())} primary_chars={len(text)} sections={len(sections)}")
    print(f"source_sha12={sha12(text)} tsv={TSV} report={REPORT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
