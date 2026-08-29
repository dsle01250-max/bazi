from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "书籍"
SOURCE = BOOKS / "西天聿斯经_Mak2014_SCIAMVS学术校订本.txt"
SHORT = BOOKS / "西天聿斯经.txt"
STRUCTURE = BOOKS / "西天聿斯经Mak2014_结构单元索引_20260830_codex.tsv"
FUNCTIONS = BOOKS / "西天聿斯经Mak2014_功能证据簇表_20260830_codex.tsv"
LAYERS = BOOKS / "西天聿斯经Mak2014_版本语料层审计_20260830_codex.tsv"
INTERFACE = BOOKS / "西天聿斯经Mak2014_Dorotheus对照接口_20260830_codex.tsv"
MIRRORS = BOOKS / "根目录镜像审计_20260830_codex.tsv"
REPORT = BOOKS / "蒸馏_20260830_西天聿斯经Mak2014学术校订本_codex.md"


UNITS = [
    ("I", "Introduction", r"^I\. Introduction$", r"^II\. Textual sources$", "研究论证", "题名记录、研究史与本文任务"),
    ("II.1", "Manuscripts", r"^II\.1 Manuscripts$", r"^II\.2 Parallel texts", "文本来源", "明代《星学大成》、四库本及残存形态"),
    ("II.2.1", "Greek genethliacal astrology", r"^II\.2 Parallel texts and Testimonia II\.2\.1", r"^II\.2\.2", "平行文", "希腊本命占星比较框架"),
    ("II.2.2", "Dunhuang P.4071", r"^II\.2\.2", r"^II\.2\.3", "文本来源", "974年敦煌引文与粟特占星者记录"),
    ("II.2.3", "Japanese sources", r"^II\.2\.3", r"^II\.2\.4", "文本来源", "日本宿曜材料中的引文及后出层风险"),
    ("II.2.4", "Parallel materials in XXDC", r"^II\.2\.4", r"^II\.2\.5", "平行文", "《星学大成》内部平行材料"),
    ("II.2.5", "Mingyi tianwen shu", r"^II\.2\.5", r"^II\.2\.6", "平行文", "明译阿拉伯占星材料对照"),
    ("II.2.6", "Other related texts", r"^II\.2\.6", r"^III\. Content$", "谱系假说", "相关书目和作者提出的文本谱系"),
    ("III.1", "Composition", r"^III\.1 Composition$", r"^III\.2 Date and Authorship", "文本形态", "七言韵文化、五卷形态与汇编背景"),
    ("III.2.1", "East-Syrian transmission", r"^III\.2 Date and Authorship III\.2\.1", r"^III\.2\.2", "传播论证", "景教网络与入华翻译可能性"),
    ("III.2.2", "Li Su", r"^III\.2\.2", r"^III\.2\.3", "人物论证", "波斯天文家李素及唐廷背景"),
    ("III.2.3", "Yusi cluster development", r"^III\.2\.3", r"^III\.3 Content", "谱系论证", "聿斯书簇的后续增补与分化"),
    ("III.3.1", "Philosophical background", r"^III\.3 Content of the XTYSJ III\.3\.1", r"^III\.3\.2 Planetary science$", "内容分析", "命定论与星算语境"),
    ("III.3.2", "Planetary science", r"^III\.3\.2 Planetary science$", r"^III\.3\.2\.1", "内容分析", "七曜、天文参数依赖及文本边界"),
    ("III.3.2.1", "Planetary exaltation", r"^III\.3\.2\.1", r"^III\.3\.2\.2", "技法对照", "七曜旺度及跨传统数值表"),
    ("III.3.2.2", "Nodes and pseudoplanets", r"^III\.3\.2\.2", r"^III\.3\.3", "技法对照", "现存经文仅七曜，九曜/十一曜属后续发展问题"),
    ("III.3.3", "Horoscopy", r"^III\.3\.3 Horoscopy$", r"^III\.4", "技法对照", "命宫、十二宫、三方、三日月、Lots和行年"),
    ("III.4", "Yusi jing and Carmen", r"^III\.4", r"^IV\. Conclusion$", "同源论证", "篇卷结构、技法组合与Dorotheus比较"),
    ("IV", "Conclusion", r"^IV\. Conclusion$", r"^Abbreviations and symbols$", "研究结论", "作者对来源、传播和东亚遗产的总结"),
    ("AUX", "Abbreviations and glossary", r"^Abbreviations and symbols$", r"^Bibliography$", "现代辅助层", "校订符号、缩写和东亚术语表"),
    ("BIB", "Bibliography", r"^Bibliography$", r"^I\. \(7\.39\)", "现代辅助层", "现代参考文献"),
    ("ED", "Critical edition and English translation", r"^I\. \(7\.39\)", r"^Appendices$", "校订与英译", "十三节中文校订、异文、平行文及英译"),
    ("APP.PRE", "Appendix caption preview", r"^Appendices$", r"^A\. References / Citations.*\n\s*FTHLJY", "附录预览层", "图题缩略/预览，不当正式附录正文"),
    ("APP.A", "References and citations", r"^A\. References / Citations.*\n\s*FTHLJY", r"^B\. Dunhuang Astral Document.*\n\s*SCIAMVS", "附录", "现存聿斯经引文汇集"),
    ("APP.B", "Pelliot 4701", r"^B\. Dunhuang Astral Document.*\n\s*SCIAMVS", r"^C\. Manuscript containing.*\n\s*P3847r3", "图版附录", "敦煌P.4071八幅图版"),
    ("APP.C", "Pelliot 3847", r"^C\. Manuscript containing.*\n\s*P3847r3", r"^D\. Xitian Yusi Jing.*\n\s*SCIAMVS", "图版附录", "景教译经目录写本三幅图版"),
    ("APP.D", "Siku Xitian Yusi Jing", r"^D\. Xitian Yusi Jing.*\n\s*SCIAMVS", None, "图版附录", "四库《西天聿斯经》卷页图版"),
]

FUNCTION_CLUSTERS = [
    ("升宫与十二宫强弱", "出生时日宿宫＋时辰", "逆向计时定东方命宫；配置十二宫并分强弱/照与不照", "建立本命空间骨架", "ED I / III.3.3", "real-coupled底盘，中文算法细节待字符校勘"),
    ("昼夜三方主", "昼夜＋三方位置＋七曜", "按sect分日木土/月火金并取三方主", "评估少中老年及总体强弱", "ED II / Table 2", "与Dorotheus三方主同源锚，旧证不重复计"),
    ("星性与相位", "七曜位置、阴阳宫和照临", "善恶曜、昼夜适配、会照与水星随从", "角色及吉凶状态", "ED III", "功能存在A；具体断语不作预测验证"),
    ("七曜旺度", "行星＋星座度数", "查七曜maximum exaltation", "增加星体状态权重", "ED IV-V / Table 1", "19/3/21等旧同源锚，仅交叉引用"),
    ("三日月", "出生后三日月亮所在界/星分", "取该细分主星并叠善恶曜", "成长、寿财与风险角色", "ED VI / Table 2", "Dorotheus平行技法旧锚"),
    ("相貌与福点", "昼生日或夜生月的间距", "从东方起算相貌/福德相关点并取宫主", "相貌、福德和身份事项", "ED VII", "与Fortune/Daimon术语接口有关，公式须逐句校"),
    ("会合组合断法", "日月五星会合/照临＋宫位强弱", "对行星对组合及昼夜条件分类", "文武、财富、疾病、权位等事项", "ED VIII-XII", "事项significator网络；输出未验证"),
    ("行年与年主", "年龄＋出生上升宫", "一岁一宫profection，取到达宫之宫主", "年度主星与年度事项", "ED XIII / III.4", "键为年龄/宫位，不是十干固定曜序"),
]

INTERFACES = [
    ("十二宫强弱", "XTYSJ I", "Dorotheus I.5", "同功能且Mak列平行文", "A-（现版本）", "须依校订装置核具体措辞"),
    ("三方主与sect", "XTYSJ II", "Dorotheus I.1,5,6", "结构与昼夜主星配置共同出现", "A-/旧锚", "本轮不重复升级"),
    ("七曜旺度", "XTYSJ IV", "Dorotheus I.2", "星座及任意度数对应", "A/旧锚", "部分度数受宿度换算与字符层影响"),
    ("三日月", "XTYSJ VI", "Dorotheus I.18", "出生后第三日月亮作为专门判据", "A-/旧锚", "需保持术式细节边界"),
    ("相貌/福点", "XTYSJ VII", "Dorotheus I.12/I.14?", "事项点与宫主结构可比", "B+", "第二项对应在Mak表中带问号"),
    ("行年", "XTYSJ XIII", "Dorotheus IV.1", "一宫一年并取到达宫主", "A-/旧锚", "不是Firdaria，也不是十干化曜"),
    ("五卷形态", "Yusi文献五卷", "Dorotheus Pentateuchos", "卷数与技法簇共同支持来源判断", "B+", "不能单凭卷数判同源"),
    ("十干化曜", "未见年干十键表", "Carmen亦无十干键", "只共享主星指派的上位功能", "D/GAP", "具体重键文本与曜序设计未找到"),
]


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def line_at(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def segment_at(text: str, pos: int) -> int:
    return text.count("\f", 0, pos) + 1


def locate(text: str, pattern: str, start: int = 0) -> re.Match[str]:
    match = re.search(pattern, text[start:], flags=re.M)
    assert match is not None, pattern
    return re.Match if False else match  # keep type checkers from widening below


def normalized_ngram_similarity(a: str, b: str) -> float:
    def grams(s: str) -> set[tuple[str, ...]]:
        words = re.findall(r"[a-z0-9]+", s.lower())
        return {tuple(words[i:i + 8]) for i in range(max(0, len(words) - 7))}
    left, right = grams(a), grams(b)
    return len(left & right) / len(left | right) if left or right else 1.0


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8-sig")
    short = SHORT.read_text(encoding="utf-8-sig")
    assert text.count("\f") == 80
    assert "SCIAMVS 15 (2014), 105-169" in text[:200]
    assert "III.4 Yusi jing and Dorotheus" in text
    assert "Table 2 Topic comparison" in text
    assert "Annual profection" in text
    assert "Appendices" in text

    rows: list[dict[str, object]] = []
    cursor = 0
    for unit, title, start_pat, end_pat, layer, purpose in UNITS:
        start_match = re.search(start_pat, text[cursor:], flags=re.M)
        assert start_match is not None, unit
        start = cursor + start_match.start()
        if end_pat:
            end_match = re.search(end_pat, text[start + 1 :], flags=re.M)
            assert end_match is not None, (unit, end_pat)
            end = start + 1 + end_match.start()
        else:
            end = len(text)
        block = text[start:end]
        rows.append({
            "单元": unit, "题名": title, "起始行": line_at(text, start), "结束行": line_at(text, end - 1),
            "抽取起段": segment_at(text, start), "抽取止段": segment_at(text, end - 1), "字符数": len(block),
            "语料层": layer, "功能": purpose,
        })
        cursor = start + 1
    assert len(rows) == 27
    assert all(int(a["起始行"]) < int(b["起始行"]) for a, b in zip(rows, rows[1:]))
    write_tsv(STRUCTURE, ["单元", "题名", "起始行", "结束行", "抽取起段", "抽取止段", "字符数", "语料层", "功能"], rows)

    frows = [{"功能簇": a, "输入": b, "操作": c, "输出": d, "定位": e, "证据边界": f} for a, b, c, d, e, f in FUNCTION_CLUSTERS]
    write_tsv(FUNCTIONS, ["功能簇", "输入", "操作", "输出", "定位", "证据边界"], frows)

    layer_rows = [
        {"层": "现代研究论文", "范围": "I-IV及表1-2", "可用性": "英文可读", "用途/风险": "Mak的材料整理、比较和传播假说；不是古文本自述"},
        {"层": "《星学大成》中文残本", "范围": "校订I-XIII", "可用性": "当前PDF抽取中文多处乱码", "用途/风险": "古文本核心；不可凭本TXT完成逐字校勘"},
        {"层": "Mak英文翻译", "范围": "校订I-XIII右栏/后续段", "可用性": "基本可读", "用途/风险": "功能蒸馏主入口；属于现代译释"},
        {"层": "Variants", "范围": "每节异文装置", "可用性": "英文标签可定位、汉字多损", "用途/风险": "校勘边界；须回PDF或影印核字"},
        {"层": "Parallels and Testimonia", "范围": "Dorotheus等逐节对照", "可用性": "文献号可读、中文引文多损", "用途/风险": "同源论证接口；不可重复计为独立文本"},
        {"层": "附录A", "范围": "聿斯经引文汇编", "可用性": "书目标签可读", "用途/风险": "引用史；同一引文不得多计"},
        {"层": "附录B-C", "范围": "P.4071/P.3847图版", "可用性": "TXT仅残留图题/乱码", "用途/风险": "必须看原图才能逐字校"},
        {"层": "附录D", "范围": "四库《西天聿斯经》图版", "可用性": "TXT仅残留图题/乱码", "用途/风险": "图版是一手底本入口，不等于TXT已转录"},
        {"层": "根目录短本", "范围": "《西天聿斯经.txt》", "可用性": "可读中文韵文", "用途/风险": "同一十三节内容的便利转录；无独立底本信息，不另计见证"},
    ]
    write_tsv(LAYERS, ["层", "范围", "可用性", "用途/风险"], layer_rows)

    irows = [{"接口": a, "XTYSJ定位": b, "Dorotheus定位": c, "关系": d, "判级": e, "限制": f} for a, b, c, d, e, f in INTERFACES]
    write_tsv(INTERFACE, ["接口", "XTYSJ定位", "Dorotheus定位", "关系", "判级", "限制"], irows)

    mirror_specs = [
        ("Carmen根目录单文件", BOOKS / "Carmen_Astrologicum_Dorotheus_UmarTabari英译.txt", BOOKS / "Carmen_Astrologicum_Dorotheus英译Dykes" / "ch001.txt", "近乎同一Dykes文本的另一抽取"),
        ("Tetrabiblos误标Robbins", BOOKS / "Tetrabiblos_Ptolemy_Robbins英译.txt", BOOKS / "Tetrabiblos_托勒密Ashmand英译" / "ch001.txt", "封面实为Ashmand 1822/Global Grey 2018，不是Robbins独立译本"),
    ]
    mirror_rows: list[dict[str, object]] = []
    for name, candidate, canonical, note in mirror_specs:
        assert candidate.exists() and canonical.exists(), (candidate, canonical)
        a = candidate.read_text(encoding="utf-8-sig")
        b = canonical.read_text(encoding="utf-8-sig")
        ratio = normalized_ngram_similarity(a, b)
        mirror_rows.append({"项目": name, "候选文件": candidate.relative_to(ROOT), "规范文件": canonical.relative_to(ROOT), "规范化8词组Jaccard": f"{ratio:.8f}", "裁定": note, "是否独立计证": "否"})
    mirror_rows.append({"项目": "西天聿斯经短本", "候选文件": SHORT.relative_to(ROOT), "规范文件": SOURCE.relative_to(ROOT), "规范化8词组Jaccard": "N/A（Mak中文层乱码）", "裁定": "内容顺序对应校订I-XIII的便利中文转录；无底本/校勘装置", "是否独立计证": "否"})
    write_tsv(MIRRORS, ["项目", "候选文件", "规范文件", "规范化8词组Jaccard", "裁定", "是否独立计证"], mirror_rows)

    # Canary: core functional anchors must be present in the readable English layer.
    anchors = ["Sun is at maximum exaltation in Aries 19", "born at night", "third day", "lord of the year", "one sign per year"]
    for anchor in anchors:
        assert anchor.lower() in text.lower(), anchor
    assert "化曜" not in short and "甲火" not in short and "乙孛" not in short
    assert len(short) > 2000

    sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    unit_table = "\n".join(f"| {r['单元']} | {r['题名']} | {r['抽取起段']}-{r['抽取止段']} | {r['语料层']} |" for r in rows)
    function_table = "\n".join(f"| {r['功能簇']} | {r['输入']} | {r['操作']} | {r['输出']} |" for r in frows)
    interface_table = "\n".join(f"| {r['接口']} | {r['XTYSJ定位']} | {r['Dorotheus定位']} | {r['判级']} | {r['限制']} |" for r in irows)
    REPORT.write_text(f"""# 《西天聿斯经》Mak 2014 SCIAMVS学术校订本完整蒸馏（Codex，2026-08-30）

> 作者：Codex  
> 对象：`书籍/西天聿斯经_Mak2014_SCIAMVS学术校订本.txt`  
> 边界：完整覆盖当前TXT的论文、校订/英译、装置与附录；既有八锚只交叉引用，不重复计证。  
> 重要限制：中文与图版在PDF抽取层大量乱码，**本轮不是逐字校勘**。

## 一、覆盖与语料分层

- SHA-256：`{sha}`；论文书目信息标为SCIAMVS 15 (2014)印刷页105—169。当前TXT含 **80个换页符/81个抽取页段**；控制符数量与65个印刷页不相等，故只用作文本分段，不伪造页码。
- 建立27个结构单元：I—IV论文论证、缩写/术语、书目、十三节校订英译总区、附录预览及正式附录A—D。结构索引覆盖到文件末尾。
- 当前文件不是单层“古经全文”：至少包含`现代研究论证→明代汇编所存中文韵文→Mak校订与英译→Variants/Parallels装置→敦煌及四库图版`。
- 英文论文与英译基本可读；中文字符和图版OCR大量损坏。故可做功能、结构和文献号蒸馏，不能宣称完成四库/敦煌逐字校勘。
- 根目录`西天聿斯经.txt`是同一十三节内容的便利中文转录，不带独立底本、校勘装置或版本身份，**不另计文本见证**。

## 二、27个结构单元

| 单元 | 题名 | 抽取页段 | 语料层 |
|---|---|---:|---|
{unit_table}

## 三、经文功能机器

| 功能簇 | 输入 | 操作 | 输出 |
|---|---|---|---|
{function_table}

总机可写成：`出生时日宿/时辰/昼夜/七曜真位→命宫与十二宫→强弱、三方主、旺度、照临、三日月、事项点→会合断法与一宫一年行年→本命事项或年度主星输出`。

它是 **real-coupled horoscopic base + significator/time-lord routing**。其中命宫、宫位、行星位置和旺度保留真实天文接口；角色赋义与事项断语是规则层，不能因为底盘真实就自动证明所有输出有效。

## 四、Mak论文的主要论证，不倒灌为古经自述

1. Mak把材料分为史籍题录、敦煌P.4071、日本宿曜引文、《星学大成》残文、明译阿拉伯材料和希腊本命占星平行文。
2. 论文反对把现存《西天聿斯经》简单视为《四书》的直译：托勒密只给旺星座而不列旺度；当前经文的旺度、三日月、三方主和行年组合更接近Dorothean传统。
3. 作者提出经景教/东叙利亚网络、很可能经中古波斯语中介入华的传播方案。这是有材料支撑的学术假说，但具体译者、译年和每次改写边界仍非逐层文献实证。
4. 现存经文只运行七曜，未见罗计等拟曜；日本或后代九曜/十一曜材料不能反向倒灌成早期经文原貌。
5. 五卷题录、技法簇和逐节平行文共同支持与Dorotheus传统的关系；任何单一相似点都不足以独立完成同源判定。

## 五、Dorotheus接口与证据边界

| 接口 | XTYSJ | Dorotheus | 判级 | 限制 |
|---|---|---|---|---|
{interface_table}

这些接口中，旺度、三方主、三日月、行年等已在项目旧八锚中判级。本轮只是把它们放回整篇论文与十三节经文的结构位置，**不能把同一篇Mak论文重复算作新增八条证据**。

## 六、对天干化曜主线的实际贡献

- **坐实的功能层**：同一系统内存在多种主星指派器。三方主由昼夜和三方产生；旺度由行星度数产生；事项点由几何差产生；年主由年龄逐宫产生。干/曜不必字对字相等，关键是`时间或事项键→角色主星→输出域`的运行合同。
- **修正firdaria误比**：本经第十三节及Mak对照明确是`一宫一年profection→到达宫宫主`，不是固定行星序轮值。它只能证明年度主星功能存在，不能提供十干曜序。
- **仍未坐实**：经文没有`甲→火、乙→孛……`表，也没有`十年干→禄暗福耗`转换步骤。故“Dorotheus直接产生天干化曜”仍判 **D**；`真实盘面主星机制→中国年干固定曜角色表`的中间重键文本仍是 **GAP**。
- **传播范围**：本书支持希腊化Dorothean本命占星内容经中介入华，不支持把所有阿拉伯或印度占星整体列为同源母本。波斯/景教在这里是传播中介假说，不等于技法起源层。

## 七、功能隐藏理论的约束

本书证明“一个外来占星机器可被译成中文七言、十二支宫位和本土术语”，因而**工程化重写在历史上确实发生过**。但它保存的仍是真实命宫、七曜和行年输入，并不是宋代以后删除天文输入的直接见证。

要把法律压力与天干化曜隐藏链闭合，仍须中国侧满足三个条件：`禁令年代可定位`、`禁前真天文算法可定位`、`禁后文本保留同一操作/输出而替换输入键`。Mak 2014补强的是第二项的入华技法母层，不独自完成禁令因果或十干重键步骤。

## 八、版本与重复审计

- `Carmen_Astrologicum_Dorotheus_UmarTabari英译.txt`与批次60目录本是近乎同一Dykes抽取，不另蒸馏。
- 根目录名为`Tetrabiblos_Ptolemy_Robbins英译.txt`者，封面内容实际是Ashmand 1822/Global Grey 2018，与批次58同版，不作为Robbins独立译本。
- `西天聿斯经.txt`只作可读中文便利层；不得利用它掩盖Mak校订装置的乱码，也不得计第二见证。

## 九、证据分级

- **A-（当前结构）**：27结构单元、80换页符/81抽取页段及论文—校订—附录边界闭合；印刷页范围沿用书目信息，不由控制符推算。
- **A-/B+（技法关系）**：逐节平行文、任意旺度和多技法簇支持Dorothean来源；具体锚沿用旧判级。
- **B+（功能模型）**：真实盘面底盘＋事项主星＋年度时间主的工程合同。
- **D**：本书直接生成中国十干化曜表；根目录镜像作为新增独立证据。
- **GAP**：中文逐字校勘、具体中古波斯/景教译本、入华后到十干重键的连续文本、宋法因果链。

## 十、产物

- `书籍/西天聿斯经Mak2014_结构单元索引_20260830_codex.tsv`
- `书籍/西天聿斯经Mak2014_功能证据簇表_20260830_codex.tsv`
- `书籍/西天聿斯经Mak2014_版本语料层审计_20260830_codex.tsv`
- `书籍/西天聿斯经Mak2014_Dorotheus对照接口_20260830_codex.tsv`
- `书籍/根目录镜像审计_20260830_codex.tsv`
- `工具/西天聿斯经Mak2014完整蒸馏_codex.py`
""", encoding="utf-8")
    print({"units": len(rows), "form_feeds": text.count(chr(12)), "functions": len(frows), "interfaces": len(irows), "mirrors": len(mirror_rows)})


if __name__ == "__main__":
    main()
