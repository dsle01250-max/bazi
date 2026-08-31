from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "正体五行择日"
CHAPTER_TSV = BOOK / "逐章索引_20260829_正体五行择日_codex.tsv"
ROLE_TSV = BOOK / "三参照五角色表_20260829_正体五行择日_codex.tsv"
SEASON_TSV = BOOK / "五山四时用神表_20260829_正体五行择日_codex.tsv"
RULE_TSV = BOOK / "日课类型与禁忌索引_20260829_正体五行择日_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_正体五行择日_codex.md"

KEYWORDS = (
    "立春", "节气", "月令", "日课", "日主", "龙", "山", "事主", "官", "财", "印",
    "食神", "伤官", "比肩", "劫财", "补龙", "扶山", "相主", "太岁", "三煞", "禄马",
    "贵人", "太阳", "太阴", "罗睺", "五星", "二十八宿", "化曜", "十干化曜", "甲火", "乙孛",
)
MOUNTAINS = ("金", "木", "水", "火", "土")
SEASONS = ("春", "夏", "秋", "冬")
ROLE_NAMES = ("官杀", "财", "印", "食伤", "比劫")


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def load(index: int) -> str:
    return (BOOK / f"ch{index:03d}.txt").read_text(encoding="utf-8")


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def chapter_rows() -> list[dict[str, object]]:
    layers = {
        1: "modern_platform_intro",
        2: "stem_element_primer",
        3: "calendar_pillars",
        4: "reference_role_rebinding",
        5: "site_owner_selection_contract",
        6: "year_month_day_hour_filters",
        7: "mountain_season_matrix",
        8: "day_course_types_and_taboo_filters",
    }
    rows = []
    for index in range(1, 9):
        text = load(index)
        lines = [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]
        title = lines[0] if lines else ""
        if index > 1 and len(lines) > 1 and lines[0] == lines[1]:
            title = lines[0]
        row: dict[str, object] = {
            "chapter": index - 1 if index > 1 else 0,
            "file": f"ch{index:03d}.txt",
            "title": title,
            "layer": layers[index],
            "nonempty_lines": len(lines),
            "chars": len(text),
            "sha12": sha12(text),
        }
        row.update({f"kw_{word}": text.count(word) for word in KEYWORDS})
        rows.append(row)
    return rows


def role_rows() -> list[dict[str, object]]:
    text = load(4)
    rows = []
    definitions = {
        "龙山": {
            "官杀": "日课天干克龙山五行", "财": "龙山五行克日课天干", "印": "日课天干生龙山五行",
            "食伤": "龙山五行生日课天干", "比劫": "龙山五行与日课天干同五行",
        },
        "事主年干": {
            "官杀": "日课天干克事主年干", "财": "事主年干克日课天干", "印": "日课天干生事主年干",
            "食伤": "事主年干生日课天干", "比劫": "事主年干与日课天干同五行",
        },
        "日课日干": {
            "官杀": "其余干支克日干", "财": "日干克其余干支", "印": "其余干支生日干",
            "食伤": "日干生其余干支", "比劫": "其余干支与日干同五行",
        },
    }
    for reference, mapping in definitions.items():
        for role in ROLE_NAMES:
            rows.append({
                "reference_origin": reference,
                "role_pair": role,
                "operation": mapping[role],
                "polarity_split": "异性正/同性偏或比食；具体名称随角色对",
                "source": "ch004明文" if reference != "日课日干" else "ch008运行规则",
            })
    for phrase in ("龙（山）五行", "事主年干", "日干对其他七个字"):
        assert phrase in (text + load(8)), phrase
    return rows


def season_rows() -> list[dict[str, object]]:
    text = load(7)
    heading = re.compile(r"^([金木水火土])山([春夏秋冬])令择日\s*$", re.M)
    matches = list(heading.finditer(text))
    assert len(matches) == 20, len(matches)
    rows = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        raw_body = text[match.end():end].strip()
        lines = [
            line.strip() for line in raw_body.splitlines()
            if line.strip() and not re.match(r"^第[一二三四五]节\s*[金木水火土]山四时歌$", line.strip())
        ]
        body = "\n".join(lines)
        rows.append({
            "mountain_element": match.group(1),
            "season": match.group(2),
            "order": index + 1,
            "verse_lines": len(lines),
            "chars": len(body),
            "mentions_good": sum(body.count(word) for word in ("吉", "福", "富", "荣", "宜")),
            "mentions_bad": sum(body.count(word) for word in ("凶", "灾", "损", "退", "讼", "盗", "亡", "伤")),
            "sha12": sha12(body),
            "text": " / ".join(lines),
        })
    assert {(row["mountain_element"], row["season"]) for row in rows} == {
        (mountain, season) for mountain in MOUNTAINS for season in SEASONS
    }
    return rows


def rule_rows() -> list[dict[str, object]]:
    text = load(8)
    patterns = [
        ("死日课", "课格"), ("衰绝日课", "课格"), ("旺极日课", "课格"), ("生尽日课", "课格"),
        ("反骨日课", "课格"), ("催官日课", "课格"), ("文昌日课", "课格"), ("催财日课", "课格"),
        ("三刑日课", "课格"), ("三煞日课", "课格"), ("克山家论", "禁忌"), ("月令克日主元辰论", "禁忌"),
        ("冲山家论", "禁忌"), ("事主与日课冲论", "禁忌"), ("龙家三煞", "禁忌"), ("坐山三煞", "禁忌"),
    ]
    positions = []
    for name, group in patterns:
        pos = text.find(name)
        assert pos >= 0, name
        positions.append((pos, name, group))
    positions.sort()
    rows = []
    for index, (start, name, group) in enumerate(positions):
        end = positions[index + 1][0] if index + 1 < len(positions) else len(text)
        body = text[start:end].strip()
        rows.append({
            "order": index + 1,
            "name": name,
            "group": group,
            "chars": len(body),
            "four_pillar_examples": len(re.findall(r"[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]", body)) // 4,
            "sha12": sha12(body),
            "opening": body.splitlines()[0][:160],
        })
    return rows


def validate(chapters: list[dict[str, object]], roles: list[dict[str, object]], seasons: list[dict[str, object]], rules: list[dict[str, object]]) -> dict[str, int]:
    assert len(chapters) == 8
    assert len(roles) == 15
    assert len(seasons) == 20
    assert len(rules) == 16
    all_text = "\n".join(load(index) for index in range(1, 9))
    for phrase in ("年的干支是以立春节为主的", "正月：立春为节", "补龙、扶山、相主", "龙（山）官星、七杀"):
        assert phrase in all_text, phrase
    assert "庚、辛同属土" in load(2) and "庚为阳金" in load(2)
    return {word: all_text.count(word) for word in ("化曜", "十干化曜", "甲火", "乙孛", "五星", "二十八宿", "太阳", "太阴", "罗睺")}


def write_report(chapters: list[dict[str, object]], roles: list[dict[str, object]], seasons: list[dict[str, object]], rules: list[dict[str, object]], counts: dict[str, int]) -> None:
    lines = [
        "# 《正体五行择日》完整功能蒸馏（Codex）", "", "作者：Codex  ", "日期：2026-08-29  ",
        "底本：`书籍/正体五行择日/ch001.txt`—`ch008.txt`（现代EPUB电子转录；无古刊影印、页码与版本说明）", "",
        "## 一、覆盖与文本身份", "",
        f"- 当前8文件全部审计：`ch001`为现代平台简介，`ch002—008`为第1—7章；逐章索引闭合 **{len(chapters)}/8**。",
        "- 简介称作者为“道书先生”，正文是现代教程语体，并引用《协纪辨方书》《三元集要》及杨公歌；当前没有出版项、底本谱系或古籍版本见证，故只能认定为现代汇编/实践手册。",
        "- 本轮的“完整”指仓库当前电子本全部章节进入机器索引，不等于完成古籍校勘，也不把书中所称“千古不移”当历史事实。", "",
        "## 二、逐章功能路由", "", "| 章 | 文件 | 功能层 | 字符 |", "|---:|---|---|---:|",
    ]
    for row in chapters:
        lines.append(f"| {row['chapter']} | `{row['file']}` | `{row['layer']}` | {row['chars']} |")
    lines += [
        "", "## 三、整机合同", "",
        "**输入：** 候选年月日时、立春/节气边界、日课四柱、来龙与坐山五行、用事类别、事主年命/亡人化命。  ",
        "**操作：** 由节气生成年月柱→按月令评旺衰→选择参照原点（日干、龙山或事主年干）并重算官财印食伤比劫→以补龙、扶山、相主为总目标→再用刑冲合化、禄马贵人、太岁三煞等规则过滤。  ",
        "**输出：** 某候选日课可用/不可用、适合造葬修方或专项催官/催财/文昌，以及对龙山与事主的吉凶断语。", "",
        "这是一台择时筛选器，不是个人命盘解释器；但它大量复用子平的日主旺衰和十神算法，将同一关系代数绑定到地点与事主。", "",
        "## 四、最关键发现：角色不是固定符号，而是可重绑定算子", "",
        "第3章将同一组五行关系分别相对于**龙山**和**事主年干**计算；第7章又相对于**日课日干**计算。15格矩阵闭合：", "",
        "| 参照原点 | 官杀 | 财 | 印 | 食伤 | 比劫 |", "|---|---|---|---|---|---|",
        "| 龙山 | 日课克龙山 | 龙山克日课 | 日课生龙山 | 龙山生日课 | 同五行 |",
        "| 事主年干 | 日课克年干 | 年干克日课 | 日课生年干 | 年干生日课 | 同五行 |",
        "| 日课日干 | 余字克日干 | 日干克余字 | 余字生日干 | 日干生余字 | 同五行 |", "",
        "因此“官、财、印”等不是某个天干永久携带的实体，而是`reference + relation + polarity -> role`的运算结果。它为天干化曜主线提供**功能机制B级参考**：先选参照键，再把关系角色落到载体；但本书本身没有把角色落到真曜。", "",
        "## 五、历法耦合与符号筛选须分账", "",
        "- 年柱以立春为界、月柱以节气为界，明确消费太阳节律的历法边界，属于`calendar-coupled`输入。当前文本没有经度、时区和历书实现细节，不能据此重建历史排盘精度。",
        "- 日干支、时干支及月令旺衰继续作为离散时间键；太岁、三合六合、冲刑、禄马贵人和各类神煞多为冻结关系表，属于`calendar-schematic`。",
        "- 龙山、坐向和工程类型是真实场地输入；但把它们映射成五行、再推富贵灾祸，是符号化操作与传统断语。",
        "- 整机因此是`hybrid`：太阳节气/场地输入保留现实耦合，角色和神煞层主要为schematic。", "",
        "## 六、五山×四时歌闭合", "",
        f"第6章机械检出 **{len(seasons)}/20** 个标题，恰为金木水火土五山×春夏秋冬四时；每格以山五行为参照，按季节旺衰重新解释财官印食伤比劫。", "",
        "这张20格表不是“某行星在哪个星座”的天文表，而是`山五行 × 季节状态 × 日课五行组合 -> 宜忌`。其闭合证明规则覆盖完整，不证明歌诀断语有效。", "",
        "## 七、第7章：子平解释器移植到日课", "",
        f"机械定位 **{len(rules)}** 个规则块：10类日课（死、衰绝、旺极、生尽、反骨、催官、文昌、催财、三刑、三煞）及6类山/主禁忌。",
        "死、旺极、催官、催财等直接读取日主得令、官印相生、食伤生财、通根透劫；这说明现代作者把成熟子平判读器移植到候选日期四柱，再连接宅主、山家与工程事项。它是现代功能再编译的明证，不可倒推为宋代择日原貌。", "",
        "## 八、内部矛盾与传本警报", "",
        "- 第1章同段先写“庚、辛同属土”，随后又写“庚为阳金，辛为阴金”；这是明确内部矛盾，索引照录，不擅改为金。",
        "- 第7章在催财例10后突现“不能用，如果这样，那么，逢到破月什么事都不能干了！？”；上文承接缺失，疑有删节或排版错接。",
        "- 第7章“三煞日课”例2末句“并不是所有破月均正宗五行日子”语义残缺；其后直接转趋吉避凶，不能补写作者原意。",
        "- “太阳、太阴、罗睺”等在扶山吉凶条款中作为到山吉/凶神名称出现，但书中没有星历、黄经或计算法；仅凭同名不能判定读取真曜。", "",
        "## 九、与天干化曜主线的判定", "",
        f"全本精确计数：化曜 **{counts['化曜']}**、十干化曜 **{counts['十干化曜']}**、甲火 **{counts['甲火']}**、乙孛 **{counts['乙孛']}**、五星 **{counts['五星']}**、二十八宿 **{counts['二十八宿']}**、太阳 **{counts['太阳']}**、太阴 **{counts['太阴']}**、罗睺 **{counts['罗睺']}**。", "",
        "- **可支持（B）：** 同一五行关系函数可换参照原点，并产生同名角色；这正是“功能化重键”机制。",
        "- **不可支持（D）：** 本书没有年干→十曜闭合表，没有真曜落盘，也不能解释甲火乙孛的具体曜序。",
        "- **历史链（GAP）：** 现代手册不能证明宋代禁令导致古占星隐藏为择日/子平，也不能补外传、法律或术语替换的直接文本链。",
        "- **跨文明三分法：** 本轮只建立中国术内的功能机制；官财印等共享功能暂列**表面相似/共享词汇**，不报希腊同源。", "",
        "## 十、证据等级", "",
        "| 主张 | 等级 | 边界 |", "|---|---|---|",
        "| 当前电子本七章及20格/16规则块闭合 | A− | 对当前文件可复现，非版本校勘 |",
        "| 三参照角色重键机制 | B | 文本明示龙山/事主，日主规则见第7章 |",
        "| 节气输入＋schematic筛选的hybrid判定 | B− | 未实现历史历书与地理校正 |",
        "| 该书直接解释天干化曜曜序 | D | 关键术语和映射均缺 |",
        "| 宋禁导致此书功能隐藏 | GAP | 无宋代法律与传承文本链 |", "",
        "## 十一、复现", "", "```powershell", "python 工具/正体五行择日完整蒸馏_codex.py", "```", "",
        "脚本重写四份TSV与本报告，并强制校验8章、15项角色重键、5×4季节矩阵、16个课格/禁忌块、关键原句和化曜词项计数。", "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    chapters = chapter_rows()
    roles = role_rows()
    seasons = season_rows()
    rules = rule_rows()
    counts = validate(chapters, roles, seasons, rules)
    write_tsv(CHAPTER_TSV, chapters, list(chapters[0]))
    write_tsv(ROLE_TSV, roles, list(roles[0]))
    write_tsv(SEASON_TSV, seasons, list(seasons[0]))
    write_tsv(RULE_TSV, rules, list(rules[0]))
    write_report(chapters, roles, seasons, rules, counts)
    print({"chapters": len(chapters), "roles": len(roles), "seasons": len(seasons), "rules": len(rules), "counts": counts})


if __name__ == "__main__":
    main()
