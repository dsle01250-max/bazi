from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "玉照神应真经"
UNIT_TSV = BOOK / "单元索引_20260829_玉照神应真经_codex.tsv"
NOTE_TSV = BOOK / "注解199条索引_20260829_玉照神应真经_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_玉照神应真经_codex.md"

KEYWORDS = (
    "四柱", "胎月", "三限", "日干", "月令", "纳音", "五音", "十神", "财", "官", "印",
    "食", "鬼", "禄", "马", "神杀", "刑", "冲", "破", "害", "合", "化", "旺相", "休囚",
    "长生", "空亡", "青龙", "白虎", "朱雀", "玄武", "六合", "太阴", "天后", "天罡",
    "魁罡", "太乙", "神后", "从魁", "功曹", "传送", "化曜", "十干化曜", "甲火", "乙孛",
)


def sha12(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def compact(text: str) -> str:
    return re.sub(r"[^\u3400-\u9fffA-Za-z0-9]", "", text)


CN_DIGITS = {"零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def chinese_number(token: str) -> int:
    token = token.replace("〇", "零")
    if token == "十":
        return 10
    total = 0
    rest = token
    if "百" in rest:
        left, rest = rest.split("百", 1)
        total += CN_DIGITS.get(left, 1) * 100
        rest = rest.lstrip("零")
    if "十" in rest:
        left, right = rest.split("十", 1)
        total += CN_DIGITS.get(left, 1) * 10
        total += CN_DIGITS.get(right, 0)
    elif rest:
        total += CN_DIGITS[rest]
    return total


def classify(text: str) -> str:
    rules = (
        ("disease_body", ("病", "疾", "眼", "肢", "血", "瘫", "腰", "脚")),
        ("kinship_household", ("父", "母", "妻", "子", "兄弟", "祖", "家", "门", "夫妻")),
        ("office_wealth", ("官", "贵", "财", "禄", "富", "狱", "军")),
        ("religion_occupation", ("僧", "道士", "和尚", "术士", "医", "酒家", "商")),
        ("stem_branch_relation", ("刑", "冲", "破", "害", "合", "克", "生", "旺", "休囚")),
        ("appearance_character", ("面色", "身貌", "仁义", "礼德", "奸", "淫", "性")),
        ("timing_limit", ("三限", "岁游", "大运", "小运", "运到", "岁到")),
    )
    for label, words in rules:
        if any(word in text for word in words):
            return label
    return "misc_omen"


def build_units() -> list[dict[str, object]]:
    rows = []
    for index in range(1, 22):
        path = BOOK / f"ch{index:03d}.txt"
        text = path.read_text(encoding="utf-8")
        if index == 1:
            layer, title = "modern_platform", "现代简介"
        elif index == 2:
            layer, title = "modern_unsourced_preface", "现代序"
        elif index == 3:
            layer, title = "title_leaf", "第一卷题页"
        elif 4 <= index <= 20:
            layer, title = "root_verse", re.search(r"#\s*([^\n]+)", text).group(1).strip()
        else:
            layer, title = "later_commentary", "第二卷逐句注解"
        row: dict[str, object] = {
            "unit": index,
            "file": path.name,
            "title": title,
            "layer": layer,
            "chars": len(text),
            "sha12": sha12(path.read_bytes()),
            "opening": re.sub(r"\s+", " ", text).strip()[:100],
        }
        row.update({f"kw_{word}": text.count(word) for word in KEYWORDS})
        rows.append(row)
    return rows


def parse_notes() -> list[dict[str, object]]:
    text = (BOOK / "ch021.txt").read_text(encoding="utf-8")
    lines = [line.strip() for line in text.splitlines()]
    marker = re.compile(r"^([一二三四五六七八九十百零]+)、$")
    positions = [(i, chinese_number(match.group(1))) for i, line in enumerate(lines) if (match := marker.match(line))]
    rows = []
    scripture = "\n".join((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8") for i in range(4, 21))
    scripture_compact = compact(scripture)
    for pos_index, (start, number) in enumerate(positions):
        end = positions[pos_index + 1][0] if pos_index + 1 < len(positions) else len(lines)
        body = [line for line in lines[start + 1:end] if line]
        quote = body[0] if body else ""
        explanation = " ".join(body[1:])
        qcompact = compact(quote)
        exact = bool(qcompact and qcompact in scripture_compact)
        row: dict[str, object] = {
            "note": number,
            "quote": quote,
            "explanation": explanation,
            "quote_chars": len(quote),
            "explanation_chars": len(explanation),
            "root_exact_compact": "yes" if exact else "no",
            "function": classify(quote + explanation),
            "sha12": sha12((quote + "\n" + explanation).encode("utf-8")),
        }
        row.update({f"kw_{word}": (quote + explanation).count(word) for word in KEYWORDS})
        rows.append(row)
    return rows


def validate(units: list[dict[str, object]], notes: list[dict[str, object]]) -> None:
    assert len(units) == 21
    assert [row["unit"] for row in units] == list(range(1, 22))
    assert len(notes) == 199, len(notes)
    assert [row["note"] for row in notes] == list(range(1, 200))
    assert len({row["sha12"] for row in notes}) == 199
    scripture = "\n".join((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8") for i in range(4, 21))
    commentary = (BOOK / "ch021.txt").read_text(encoding="utf-8")
    required_scripture = ("神杀劫亡非本理", "三限见详于四柱", "胎月尊人", "丁壬化木")
    required_commentary = ("以日干为我", "年为祖，月为父母", "受胎之月，为父母宫", "将十神言其面色")
    for phrase in required_scripture:
        assert phrase in scripture
    for phrase in required_commentary:
        assert phrase in commentary
    joined = scripture + commentary
    assert joined.count("化曜") == 0
    assert joined.count("十干化曜") == 0


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def write_report(units: list[dict[str, object]], notes: list[dict[str, object]]) -> None:
    exact = sum(row["root_exact_compact"] == "yes" for row in notes)
    total_chars = sum(int(row["chars"]) for row in units)
    categories: dict[str, int] = {}
    for row in notes:
        categories[str(row["function"])] = categories.get(str(row["function"]), 0) + 1
    all_text = "\n".join((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8") for i in range(1, 22))
    lines = [
        "# 《玉照神应真经》完整功能蒸馏（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-29  ",
        "底本：`书籍/玉照神应真经/ch001.txt`—`ch021.txt`（EPUB电子转录；无刊本、叶码或影印见证）",
        "",
        "## 一、覆盖与文本分层",
        "",
        f"- 当前21个文本单元全部审计，合计 **{total_chars:,}** 字符。",
        "- `ch001`是现代平台简介；`ch002`是无版本来源、使用现代概括语言的序；二者不能证明郭璞撰、唐宋补注或所谓三限定义。",
        "- `ch003`仅卷标题；`ch004–020`为第一卷17回短经文；`ch021`为第二卷逐句注解，机械解析为 **199/199条**。",
        f"- 199条注解中，引句经去标点规范化后可在第一卷直接回钩 **{exact}/199**；其余多为异文、拆并句或注者改写，不能自动视为逐字同底本。",
        "- 传统题署郭璞仅是当前电子本的书名/平台归属，本轮没有东晋写本、唐宋引录或早刊本作断代见证。作者和成书年代均保持GAP。",
        "",
        "## 二、21单元覆盖",
        "",
        "| 单元 | 标题 | 层级 | 字符 |",
        "|---:|---|---|---:|",
    ]
    for row in units:
        lines.append(f"| {row['unit']} | {row['title']} | `{row['layer']}` | {int(row['chars']):,} |")
    lines += [
        "",
        "## 三、199条注解的功能分布",
        "",
        "该分类是检索路由，不是互斥学术定性；按预设优先级，每条只落一类以保证计数闭合。",
        "",
        "| 功能类 | 条数 |",
        "|---|---:|",
    ]
    for label, count in sorted(categories.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"| `{label}` | {count} |")
    lines += [
        f"| **合计** | **{sum(categories.values())}** |",
        "",
        "## 四、完整功能机器",
        "",
        "### 1. 输入不是单一日主，而是四柱＋胎月＋年命/纳音的混合接口",
        "",
        "经文消费年、月、日、时四柱，也反复消费胎月、命前命后、三限、空亡、禄马、五音/纳音、十二运和月建旺相。注解又加入“日干为己身”“男以财为妻，女以官为夫”“十神”等成熟子平语言。",
        "",
        "> 三限见详于四柱。  ",
        "> 命前胎月，再见坟茔。  ",
        "> 神杀劫亡非本理；支干五帝是元根。",
        "",
        "因此本书不是纯年柱禄命，也不是纯成熟子平；更准确的结构是：**旧禄命/纳音与胎元三限底盘＋四柱关系格＋后注日主十神解释层**。",
        "",
        "### 2. 核心运算是干支关系拓扑",
        "",
        "主操作包括干克支/支克干的上下尊卑，柱间远近，五合内外与隔合，刑冲破害，自刑、三刑，生旺休囚墓绝，空亡、德合、禄马，以及五方/十二辰神名映射。输出覆盖亲属、疾病、职业、官讼、迁移、性情、婚姻、出生身份和寿夭。",
        "",
        "注解最后明确：",
        "",
        "> 以日干为我，日支为彼，我克彼，则吉，彼克我，则凶。",
        "",
        "这是明确的日干参照化，但它位于第二卷后注，不能无条件倒灌为第一卷原经年代。",
        "",
        "### 3. 十二辰、六神和天将名是离散角色标签",
        "",
        "功曹=寅、传送=申、从魁=酉、神后=子、天罡=辰、天魁=戌、太乙=巳；青龙/白虎/朱雀/玄武/六合/太阴/天后等又分派给干支并承载文书、道路、私门、妇人、争讼等事项。规则读取的是出生干支组合，不读取这些天将或星神的实时天文位置。",
        "",
        "这提供了“天文/式占名称→命理中间角色”的功能化样本，但仅凭同名不能判定具体传承方向。",
        "",
        "### 4. 三限和岁运接口存在，但当前规则不闭合",
        "",
        "经文称“三限见详于四柱”“三限岁游大小吏，纳限行宫度送迎”，注解只解释“年月日时，分于三限，言其贵贱吉凶”，没有给出完整年龄边界、推进表和每限柱位算法。故可确认存在时间分段接口，不能从当前本复原三限排法。",
        "",
        "## 五、经文与后注不能混成一个年代层",
        "",
        "第二卷出现明显后期术语和系统化解释：日干为我、财为妻官为夫、败财/劫财、十神、月令死令、支藏干暗合。这些把第一卷压缩断句重写成更接近成熟子平的解释器。",
        "",
        "因此有两种不同历史问题：",
        "",
        "1. 第一卷短经文何时形成，原本使用的是哪套禄命/式占语法；",
        "2. 第二卷注解何时把它日主化、十神化。",
        "",
        "当前电子本不能回答二者年代，更不能因为注解懂十神就把整书定为东晋成熟子平。",
        "",
        "## 六、与天干化曜主线的关系",
        "",
        f"全本精确计数：化曜 **{all_text.count('化曜')}**、十干化曜 **{all_text.count('十干化曜')}**、甲火 **{all_text.count('甲火')}**、乙孛 **{all_text.count('乙孛')}**。没有年干→十曜角色表，也没有七政四余真曜落宫输入。",
        "",
        "可用价值在功能层：",
        "",
        "- 干支时间键→六神/天将事项角色→人事输出，是明确的本土离散角色指派样本；",
        "- 第一卷的星神名已经不消费真天体位置，可视为`decoupled significator labels`；",
        "- 第二卷再用日主、十神、旺衰和藏干解释旧句，显示旧规则可被成熟子平重新编译。",
        "",
        "但结论边界是：**功能重键机制B−；本书直接产生天干化曜D；宋禁导致本书隐藏化GAP；与希腊占星同源/平行/表面相似本轮未判。**",
        "",
        "## 七、重要纠偏",
        "",
        "1. 平台简介称郭璞撰、唐宋补注，当前无版本证据，不能升格。",
        "2. “神杀劫亡非本理”不是全废神煞；同段仍保留天禄马、空亡、三限、五帝，正确读法是对规则来源分层。",
        "3. 干合论的甲己土、乙庚金、丙辛水、丁壬木、戊癸火是五合化气，不是七政四余化曜。",
        "4. 十二辰将名和青龙白虎等是出生干支角色映射，不证明对应真星位置。",
        "5. 注解的日主十神语法不能自动证明第一卷原经已有完整子平法。",
        "",
        "## 八、诚实缺口",
        "",
        "- 无影印本、刊本信息和叶码，不能做版本断代。",
        "- 第一卷与第二卷的编者、年代和传承关系未知。",
        f"- 仅{exact}/199条注解引句规范化精确回钩第一卷；其余须做异文校勘，不能自动判缺失或新增。",
        "- 三限年龄边界、岁游大小限和“纳限行宫度”算法在当前本不闭合。",
        "- 注解多处关系定义疑有错字或自相矛盾，未见影印前不改公式。",
        "- 本轮完整蒸馏的是当前仓库电子本，不等于完成《玉照神应真经》版本学定本。",
        "",
        "## 九、复现",
        "",
        "```powershell",
        "python 工具/玉照神应真经完整蒸馏_codex.py",
        "```",
        "",
        "脚本校验21单元、199条连续编号、199条哈希互异、经文/注解关键锚和化曜零结果，并重写两份TSV与本报告。",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    units = build_units()
    notes = parse_notes()
    validate(units, notes)
    write_tsv(
        UNIT_TSV,
        units,
        ["unit", "file", "title", "layer", "chars", "sha12", "opening", *[f"kw_{word}" for word in KEYWORDS]],
    )
    write_tsv(
        NOTE_TSV,
        notes,
        [
            "note", "quote", "explanation", "quote_chars", "explanation_chars", "root_exact_compact",
            "function", "sha12", *[f"kw_{word}" for word in KEYWORDS],
        ],
    )
    write_report(units, notes)
    print(f"units={len(units)} notes={len(notes)} exact_root={sum(r['root_exact_compact'] == 'yes' for r in notes)}")
    print(UNIT_TSV.relative_to(ROOT))
    print(NOTE_TSV.relative_to(ROOT))
    print(REPORT.relative_to(ROOT))


if __name__ == "__main__":
    main()
