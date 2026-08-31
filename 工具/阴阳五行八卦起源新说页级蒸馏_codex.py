from __future__ import annotations

import csv
import hashlib
import re
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "阴阳五行八卦起源新说"
TSV = BOOK / "页级蒸馏索引_20260829_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_阴阳五行八卦起源新说_codex.md"


@dataclass(frozen=True)
class PageSpec:
    page: int
    sections: str
    evidence_layer: str
    function: str


SPECS = (
    PageSpec(1, "引言；一、凉山十月历", "field_report_plus_hypothesis", "调查材料→十月历共同结构→起源问题"),
    PageSpec(2, "一、凉山十月历（续）", "field_report_and_text_comparison", "至点/斗柄新年＋十月结构→《夏小正》比较"),
    PageSpec(3, "一（结）；二、五行即五时", "philological_inference", "五行/五气/五时语义→五季历法解释"),
    PageSpec(4, "二（结）；三、生成说与月名", "textual_inference", "五材/五行分离→《洪范》次序重读"),
    PageSpec(5, "三、生成说与月名", "reconstruction_hypothesis", "五行×公母→十月月名；天地数→阴阳月序"),
    PageSpec(6, "三（结）；四、相生说", "reconstruction_hypothesis", "生成序→相生序改造；五行配四方"),
    PageSpec(7, "四、相生说", "astronomical_and_textual_inference", "宿象/太阳周年位置＋《管子》五行→五季政令"),
    PageSpec(8, "四、相生说", "computational_reconstruction", "冬至甲子＋5×72日→360日；正副五方→十月"),
    PageSpec(9, "四（结）；五、河图洛书", "critical_comparison", "十月历模型批判十二月配五行；河洛历法化解释"),
    PageSpec(10, "五、河图洛书", "diagram_reconstruction", "天地生成数＋方位→河图；九数→洛书"),
    PageSpec(11, "五、河图洛书", "mathematical_historical_hypothesis", "换位/十五和→洛书定型；明堂九室→十月"),
    PageSpec(12, "五（结）；六、阴阳变易", "textual_inference", "九室户筵→历月日季；阴阳→半年循环"),
    PageSpec(13, "六（结）；七、周易与十月历", "structural_reconstruction", "两仪/四象/太极→年/半年/四季"),
    PageSpec(14, "七、周易与十月历", "diagram_reconstruction", "先天八卦卦画→八段季温序；后天卦位另解"),
    PageSpec(15, "八、起源时代讨论", "historical_origin_hypothesis", "文献传说＋《夏小正》比较→夏前起源推断"),
    PageSpec(16, "八（结）；英文摘要", "conclusion", "后天八卦附会判断＋作者结论复述"),
)

KEYWORDS = (
    "十月历", "五行", "阴阳", "八卦", "夏小正", "管子", "洪范", "河图", "洛书",
    "冬至", "夏至", "北斗", "二十八宿", "甲子", "七十二日", "天干", "地支", "月令",
    "可能", "认为", "推知", "证明", "附会", "化曜", "十干化曜",
)


def sha12(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def normalized(text: str) -> str:
    return re.sub(r"\s+", "", text)


def build_rows() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for spec in SPECS:
        path = BOOK / f"ch{spec.page:03d}.txt"
        text = path.read_text(encoding="utf-8")
        row: dict[str, object] = {
            "page": spec.page,
            "file": path.name,
            "chars": len(text),
            "nonspace_chars": len(normalized(text)),
            "sha12": sha12(path.read_bytes()),
            "sections": spec.sections,
            "evidence_layer": spec.evidence_layer,
            "function": spec.function,
            "opening": re.sub(r"\s+", " ", text).strip()[:100],
        }
        row.update({f"kw_{keyword}": text.count(keyword) for keyword in KEYWORDS})
        rows.append(row)
    return rows


def validate(rows: list[dict[str, object]]) -> None:
    assert [row["page"] for row in rows] == list(range(1, 17))
    assert len({row["sha12"] for row in rows}) == 16
    joined = "\n".join((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8") for i in range(1, 17))
    required = (
        "作者认为十月历是中国", "五行即五时", "五行生成说与十月历月名",
        "五行相生说与十月历月名", "河图、洛书与十月历的月序",
        "阴阳变易与十月历的季节变化", "周易与十月历", "七十二日而毕",
    )
    for phrase in required:
        assert phrase in joined, phrase
    assert joined.count("化曜") == 0
    assert joined.count("十干化曜") == 0
    assert sum(int(row["chars"]) for row in rows) == sum(
        len((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8")) for i in range(1, 17)
    )


def write_tsv(rows: list[dict[str, object]]) -> None:
    fields = [
        "page", "file", "chars", "nonspace_chars", "sha12", "sections", "evidence_layer",
        "function", "opening", *[f"kw_{keyword}" for keyword in KEYWORDS],
    ]
    with TSV.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def write_report(rows: list[dict[str, object]]) -> None:
    total_chars = sum(int(row["chars"]) for row in rows)
    kw = {keyword: sum(int(row[f"kw_{keyword}"]) for row in rows) for keyword in KEYWORDS}
    lines = [
        "# 《阴阳五行八卦起源新说》完整功能蒸馏（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-29  ",
        "底本：`书籍/阴阳五行八卦起源新说/ch001.txt`—`ch016.txt`（《自然科学史研究》1986年第5卷第2期，第97—112页的OCR转录）",
        "",
        "## 一、覆盖、身份与限制",
        "",
        f"- 当前16页全部进入索引，合计 **{total_chars:,}** 个转录字符；页号1—16连续，论文原刊页码97—112。",
        "- 这是陈久金1986年的现代科学史论文，不是古代原典。文中古籍引文、民族志调查、作者计算和起源判断必须分层。",
        "- OCR有大量异体、误字、图形和公式损坏，尤其河洛图、卦画、民族名称与注释。页级索引用于定位和功能分析，不作为逐字校本。",
        "- 论文标题与英文摘要明确自称“新说 / new theory”；其目标是提出十月历起源模型，并非报告学界共识。",
        "",
        "## 二、逐页功能索引",
        "",
        "| 页 | 论证位置 | 证据层 | 输入→运算→输出 | 字符 |",
        "|---:|---|---|---|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['page']} | {row['sections']} | `{row['evidence_layer']}` | {row['function']} | {int(row['chars']):,} |"
        )
    lines += [
        "",
        "## 三、论文的工程模型",
        "",
        "### 1. 基础历法输入",
        "",
        "论文从凉山彝族等西南民族的十月历材料建立一个可执行骨架：一年分上下两个半年；每半年五个季节；每季再分公母两月；每月36日；10月共360日；余5—6日作年日；夏至、冬至或斗柄南北指作为半年边界；十二生肖用于纪日。这个层面至少给出了明确的周期、边界和计数参数。",
        "",
        "### 2. 五行生成序模型",
        "",
        "作者把《洪范》水火木金土解释为半年的五个时节名，把《系辞》天一至地十解释为十个月的阴阳序号：五类时节×公母/天地=10月。前五为“生”，后五为“成”，冬夏二至把周年切成两个半年。",
        "",
        "**输入→运算→输出：** 至点周年＋五时分类＋阴阳二分 → 5×2月序 → 生成数、五行月名与阴阳循环。",
        "",
        "### 3. 五行相生序模型",
        "",
        "作者认为后来按物性和四方改排为木→火→土→金→水，并以《管子·五行》逐段72日为关键算例：冬至甲子起木，丙子火、戊子土、庚子金、壬子水，各72日，5×72=360日。每一行再分两个36日阴阳月。",
        "",
        "这是全文最具可复算性的部分，但仍需分别验证：原文干支是否真允许每年在年外日后重置；“过年日不用干支纪日”是作者的模型补件，不能仅凭算术闭合视为原典明文。",
        "",
        "### 4. 河图、洛书和九宫的再编码模型",
        "",
        "河图被解释为十月历上下半年与五方相生序的叠合；洛书则被解释为为了三数和十五而进行2↔9等方位调整，并由十数去掉十形成九宫。明堂九室、36户、72牖又被反读为月、日和季节单位。",
        "",
        "这里的功能链清楚：**十月月序→空间方位图→数学约束重排→九宫/卜筮接口**。但“功能可映射”不等于“历史上必由该历法直接派生”，尤其宋传河洛图与先秦材料之间存在巨大版本距离。",
        "",
        "### 5. 阴阳与八卦的季节编码模型",
        "",
        "太极被解释为一年，两仪为两个半年，四象为四季温度阶段，三爻八卦为八个季节段。作者再按先天八卦排列重建由寒到热、再由热到寒的序列，并把后天八卦判断为依卦象重新定位、已脱离十月历月序。",
        "",
        "**输入→运算→输出：** 周年温度曲线→二分/四分/八分→阴阳爻编码→先天八卦季节序。它是结构重建，不是由古代排盘规则直接反算得到的唯一解。",
        "",
        "## 四、证据四层分账",
        "",
        "| 层级 | 本文可提供什么 | 本轮判断 |",
        "|---|---|---|",
        "| 调查/文献事实 | 西南民族十月历结构的调查陈述；《管子》《洪范》《系辞》等引文定位 | **B/B−**：可作检索入口；调查报告和古籍版本仍须回源 |",
        "| 可复算模型 | 10×36＋5/6、5×72、至点分半年、五行×阴阳=十月 | **B**：算术闭合明确，但参数的历史归属仍待独立验证 |",
        "| 功能对应 | 五时、生成数、河洛、两仪四象八卦都可被重写为历法编码件 | **B−/C+**：功能解释有生产力，不证明唯一历史来源 |",
        "| 起源因果 | 十月历是中国最古老历法，阴阳五行八卦均由其产生，且可上溯伏羲/夏代 | **C/D**：依赖文化共同起源、传说断代和后世图式反推，缺连续传播链及竞争模型排除 |",
        "",
        "## 五、对项目主线的价值",
        "",
        "### 1. 有价值：提供“功能化解构”的完整样板",
        "",
        "本文不是把五行逐字等同某颗星，而是把五行、阴阳、河洛和卦爻拆成**时间分段、状态编码、方位重排和事项输出**。这正符合项目要求的工程化读法。特别是《管子》五段72日模型，适合独立复算和做竞争解释。",
        "",
        "### 2. 必须纠偏：不能把作者新说当成已经证实的起源",
        "",
        "论文多次从“结构一致/可以解释”跳到“必属十月历系统”“除此以外别无解释”。这缺少至少三项：同年代直接文本、连续传播路径、对其他历法/宇宙论模型的排除。故本项目可以继承其**模型和问题意识**，不能继承其强断代。",
        "",
        "### 3. 对天干化曜的直接贡献很弱",
        "",
        f"全文关键词计数：十月历{kw['十月历']}、五行{kw['五行']}、阴阳{kw['阴阳']}、八卦{kw['八卦']}；化曜{kw['化曜']}、十干化曜{kw['十干化曜']}。论文能说明离散历法键如何被再编码为哲学/术数结构，却没有年干→十神事项角色→七政四余真曜的指派表，也没有甲火乙孛曜序。",
        "",
        "因此它对“天干化曜是功能隐藏/工程化重写”的价值是**机制类比和本土再编码前例**，不是化曜母本或传播证据。若用于化曜主线，判定应为：",
        "",
        "- 时间键功能化再编码机制：**B−参考**；",
        "- 十月历直接派生天干化曜：**D，当前无证**；",
        "- 宋代法律压力导致该重写：**GAP，本书完全没有法律链**。",
        "",
        "## 六、可继续精读的七个锚",
        "",
        "1. 页1—3：调查所述十月历参数是否能在原始民族志中逐项复核。",
        "2. 页2—3：《夏小正》天象物候是否在十月历模型下优于十二月模型，须预注册误差函数。",
        "3. 页5—6：《洪范》五行次序是否真能唯一恢复十月月名。",
        "4. 页7—8：《管子·五行》五个72日段及甲丙戊庚壬子起点，回到可靠点校本逐字核验。",
        "5. 页8：“年外日不用干支、每年冬至重置甲子”是否有独立民族志或古籍证据。",
        "6. 页9—12：河洛十月历解释与宋图传承时间差；2↔9换位须与看板既有换位研究分账。",
        "7. 页13—15：先天八卦季节曲线是否是唯一排列；用全排列/竞争模型检验任意性。",
        "",
        "## 七、诚实缺口",
        "",
        "- 未见原刊PDF页图，OCR图表与卦画不能逐符号校订。",
        "- 未回查论文脚注所引民族志、彝族史诗调查、《夏小正》专题论文和各古籍版本。",
        "- 未验证十月历相对十二月历解释《夏小正》的拟合优度。",
        "- 未证明“现代民族志保存古代共同祖型”，文化保留、后期借用、平行生成尚未区分。",
        "- 未解决五行生成序、相生序、相胜序、河洛与先后天八卦之间的真实年代链。",
        "- 本轮是完整蒸馏，不是对论文结论的最终历史裁决。",
        "",
        "## 八、复现",
        "",
        "```powershell",
        "python 工具/阴阳五行八卦起源新说页级蒸馏_codex.py",
        "```",
        "",
        "脚本校验16页连续、文件哈希互异、七个正文锚、字符总数闭合，并断言化曜精确术语为0；随后重写本报告和页级TSV。",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    rows = build_rows()
    validate(rows)
    write_tsv(rows)
    write_report(rows)
    print(f"pages={len(rows)} chars={sum(int(row['chars']) for row in rows)}")
    print(f"tsv={TSV.relative_to(ROOT)}")
    print(f"report={REPORT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
