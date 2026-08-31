from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "杂占"
TSV = BOOK / "卷八条目索引_20260829_杂占_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_杂占卷八_codex.md"

CHAPTERS = {
    3: (82, "占日", "solar_phenomena"),
    4: (83, "占月", "lunar_phenomena"),
    5: (84, "占五星", "planetary_phenomena"),
    6: (85, "占流星", "meteor_phenomena"),
    7: (86, "占客星", "guest_star_phenomena"),
    8: (87, "占妖星", "anomalous_star_phenomena"),
    9: (88, "占云气", "cloud_qi_phenomena"),
}

SECTION_HEADINGS = {
    "岁星占", "荧惑占", "镇星占", "太白占", "辰星占",
    "猛将气", "胜军气", "败军气", "城垒气", "伏兵气", "暴兵气", "战阵气", "阴谋气",
    "四夷气", "远近气", "分野占", "角、亢", "氐、房、心", "尾、箕", "南斗、牵牛",
    "须女、虚", "危、宝、壁", "奎、娄", "胃、昴", "毕、觜、参", "井、鬼", "柳、七星、张",
    "翼、轸",
}

KEYWORDS = (
    "日", "月", "岁星", "荧惑", "镇星", "太白", "辰星", "五星", "流星", "客星", "妖星",
    "云", "气", "晕", "珥", "抱", "背", "虹", "角", "色", "守", "入", "犯", "干", "冲",
    "掩", "留", "顺行", "逆行", "二十八宿", "分野", "九宫", "六壬", "日神", "支干",
    "主", "客", "胜", "败", "兵", "军", "将", "城", "伏兵", "边", "夷", "化曜", "十干化曜",
)


def sha12(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def input_type(text: str, chapter_type: str) -> str:
    if chapter_type == "cloud_qi_phenomena":
        if any(word in text for word in ("日晕", "月晕", "日月", "虹", "星月")):
            return "mixed_optical_sky"
        return "cloud_qi_shape_color"
    if chapter_type == "planetary_phenomena":
        return "planet_position_color_motion"
    if chapter_type in {"meteor_phenomena", "guest_star_phenomena", "anomalous_star_phenomena"}:
        return "transient_star_position_color_motion"
    return chapter_type


def output_type(text: str) -> str:
    if any(word in text for word in ("客胜", "主胜", "胜军", "军胜", "败军", "军败", "不可击", "宜击")):
        return "battle_outcome"
    if any(word in text for word in ("将死", "将亡", "杀将", "大将", "偏将", "将军")):
        return "commander_outcome"
    if any(word in text for word in ("城", "围", "垒", "关梁")):
        return "city_siege"
    if any(word in text for word in ("伏兵", "间谍", "阴谋", "谋")):
        return "intelligence_ambush"
    if any(word in text for word in ("夷", "胡", "番", "边")):
        return "frontier_foreign"
    if any(word in text for word in ("兵", "军", "战", "乱", "盗贼")):
        return "military_general"
    if any(word in text for word in ("主死", "王死", "天子", "大臣", "女主", "后妃")):
        return "ruler_court"
    if any(word in text for word in ("旱", "水", "疫", "饥", "谷", "丧")):
        return "disaster_economy"
    return "other_omen"


def coupling(text: str, chapter_type: str) -> str:
    if chapter_type in {"solar_phenomena", "lunar_phenomena", "planetary_phenomena", "meteor_phenomena", "guest_star_phenomena"}:
        return "real_observation_plus_analogical_output"
    if chapter_type == "cloud_qi_phenomena":
        if any(word in text for word in ("日月", "晕", "虹", "方", "远", "里", "时", "日")):
            return "mixed_observation_and_schematic"
        return "visual_analogy_rule"
    return "textual_anomaly_category"


def build_rows() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    current_section = "总论"
    item_id = 0
    for file_index, (chapter_no, chapter, chapter_type) in CHAPTERS.items():
        path = BOOK / f"ch{file_index:03d}.txt"
        for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            text = raw.strip()
            if not text or text.startswith("#") or re.fullmatch(r"占.+篇第.+", text):
                continue
            if text in SECTION_HEADINGS:
                current_section = text
                continue
            item_id += 1
            doctrine = text.startswith("经曰：")
            row: dict[str, object] = {
                "item": item_id,
                "chapter_no": chapter_no,
                "chapter": chapter,
                "section": current_section,
                "file": path.name,
                "line": line_no,
                "kind": "doctrine" if doctrine else "omen_rule",
                "input_type": input_type(text, chapter_type),
                "operation": "shape_color_position_motion_to_significator",
                "output_type": output_type(text),
                "coupling": coupling(text, chapter_type),
                "chars": len(text),
                "sha12": sha12(text.encode("utf-8")),
                "text": text,
            }
            row.update({f"kw_{word}": text.count(word) for word in KEYWORDS})
            rows.append(row)
        current_section = "总论"
    return rows


def validate(rows: list[dict[str, object]]) -> None:
    assert [row["item"] for row in rows] == list(range(1, len(rows) + 1))
    assert {int(row["chapter_no"]) for row in rows} == set(range(82, 89))
    assert len({row["sha12"] for row in rows}) == len(rows)
    text = "\n".join((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8") for i in range(2, 10))
    for phrase in (
        "今约一战之事编为篇目", "五星者，昊天上帝之使也", "流星者，天之使也",
        "客星者，非本位之星", "妖星者，五星之余气也", "气是兵主，风是兵苗", "天有二十八宿",
    ):
        assert phrase in text, phrase
    assert text.count("化曜") == 0
    assert text.count("十干化曜") == 0
    chapter_counts = {chapter: sum(int(row["chapter_no"]) == chapter for row in rows) for chapter in range(82, 89)}
    assert all(count > 0 for count in chapter_counts.values())


def write_tsv(rows: list[dict[str, object]]) -> None:
    fields = [
        "item", "chapter_no", "chapter", "section", "file", "line", "kind", "input_type", "operation",
        "output_type", "coupling", "chars", "sha12", "text", *[f"kw_{word}" for word in KEYWORDS],
    ]
    with TSV.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def write_report(rows: list[dict[str, object]]) -> None:
    chapter_counts = {chapter: sum(int(row["chapter_no"]) == chapter for row in rows) for chapter in range(82, 89)}
    output_counts: dict[str, int] = {}
    coupling_counts: dict[str, int] = {}
    for row in rows:
        output_counts[str(row["output_type"])] = output_counts.get(str(row["output_type"]), 0) + 1
        coupling_counts[str(row["coupling"])] = coupling_counts.get(str(row["coupling"]), 0) + 1
    source_files = []
    for path in sorted(BOOK.glob("ch*.txt")):
        text = path.read_text(encoding="utf-8")
        layer = "modern_platform" if path.name == "ch001.txt" else ("volume_preface" if path.name == "ch002.txt" else "volume_eight_text")
        source_files.append((path.name, layer, len(text), sha12(path.read_bytes())))
    all_text = "\n".join((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8") for i in range(1, 10))
    lines = [
        "# 《杂占》现存卷八完整功能蒸馏（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-29  ",
        "底本：`书籍/杂占/ch001.txt`—`ch009.txt`（EPUB电子转录；无书名全称、作者、刊本或叶码）",
        "",
        "## 一、覆盖与书籍身份",
        "",
        "- 当前目录9文件全部审计。`ch001`是现代平台对“杂占”类目的泛称简介，不能用来认定正文书名与作者。",
        "- `ch002`明标“卷八 杂占总序”，`ch003–009`连续为第82—88篇：占日、占月、占五星、占流星、占客星、占妖星、占云气。",
        "- 这不是一部题名《杂占》的完整独立书，而是某兵书/军占汇编的现存卷八。前七卷、篇1—81、原书总名与编者均不在仓库，保持GAP。",
        f"- 七篇正文机械拆得 **{len(rows)}** 个非空论旨/规则条目，逐条记录文件、行号、章节、专题、输入、输出和耦合态。",
        "- 当前无影印本，标点、错字、宿名和分野地名不能视作校定文本。",
        "",
        "### 文件分层",
        "",
        "| 文件 | 层级 | 字符 | SHA256前12位 |",
        "|---|---|---:|---|",
    ]
    for name, layer, chars, digest in source_files:
        lines.append(f"| `{name}` | `{layer}` | {chars:,} | `{digest}` |")
    lines += [
        "",
        "## 二、七篇条目闭合",
        "",
        "| 篇号 | 专题 | 条目 |",
        "|---:|---|---:|",
    ]
    for file_index, (chapter_no, chapter, _) in CHAPTERS.items():
        lines.append(f"| {chapter_no} | {chapter} | {chapter_counts[chapter_no]} |")
    lines += [
        f"| **合计** |  | **{sum(chapter_counts.values())}** |",
        "",
        "## 三、功能机器",
        "",
        "### 1. 卷总序先把占候降为战争决策的辅助仪器",
        "",
        "> 今约一战之事编为篇目，其余灾变，略而不书。  ",
        "> 若将贤士锐……何患乎天文哉！可博而解，不可执而拘也。",
        "",
        "卷八并非一般灾异大全，而是主动筛选与战事相关的天占。总序同时声明人谋、将贤和战争正当性优先，天文可以博解、不能拘执。这是文本自己的使用边界，不应把每条断语读成决定论。",
        "",
        "### 2. 输入层包含真实可观测天象",
        "",
        "日月篇读取晕、珥、抱、背及相对方位；五星篇读取常色、变色、芒角、顺逆、出没、居留以及对列宿/星官和彼此的守入犯冲；流星、客星读取大小、颜色、运动与所经宿次；云气篇读取颜色、形状、厚薄、高低、方向、持续时间和日月光学现象。",
        "",
        "这些输入不少属于`real-observation`：它们要求观测实际日月五星、瞬变天象和天空光气，而不是由干支表凭空生成。",
        "",
        "### 3. 中间运算把连续天象离散成主客/方位/事项角色",
        "",
        "核心算子包括：",
        "",
        "- 天象位于南北内外→南北军、主人/客人；",
        "- 行星入守犯某宿/星官→对应军国分野与人物角色；",
        "- 颜色、芒角、明暗与旺衰→强弱/吉凶；",
        "- 云气形似龙虎、旌旗、舟车、人兽→猛将、胜败军、伏兵等类别；",
        "- 日时干支、九宫、分野、六壬→对云气判断作二次筛选。",
        "",
        "所以整机不是纯真天文，也不是纯符号：**观测输入real-coupled，角色化和人事输出analogical/schematic**。",
        "",
        "### 4. 输出高度集中于军事事项",
        "",
        "| 输出类 | 条目 |",
        "|---|---:|",
    ]
    for label, count in sorted(output_counts.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"| `{label}` | {count} |")
    lines += [
        f"| **合计** | **{sum(output_counts.values())}** |",
        "",
        "主客胜负、将帅生死、伏兵阴谋、攻守城塞和边兵是主要输出；帝王、大臣、灾疫、水旱等传统星占结果仍被保留，但服务于军政环境判断。",
        "",
        "## 四、七类天象不能混成同一证据强度",
        "",
        "| 输入层 | 可观测性 | 输出任意性 |",
        "|---|---|---|",
        "| 日月晕珥、五星位置运动 | 可被历算/观测复核 | 从现象到主客胜负仍需历史验证 |",
        "| 流星、客星 | 事件可观测，但古记录识别有版本/天象分类问题 | 入某宿→某地军灾是分野映射 |",
        "| 妖星 | 类别边界含“五星余气”等旧理论 | 多为凶兆聚类，不能当现代天体分类 |",
        "| 云气 | 颜色方向可观察，形状判断主观 | 龙虎舟车人兽→胜败/伏兵高度类比化 |",
        "| 九宫、六壬、日神/干支筛选 | 规则表输入 | 不是真天文观测本身 |",
        "",
        "因此“正文谈真实五星”只证明输入层有天文耦合，不证明每条军占输出有效。",
        "",
        "## 五、分野是天空位置到地面战区的路由表",
        "",
        "云气篇末把二十八宿→十二次→十二辰/月→九州郡国逐层映射。其功能不是预测天体位置，而是把已观测到的天象定位到地面区域：",
        "",
        "**宿/次输入→分野查表→郡国战区→军政事项输出。**",
        "",
        "这是明确的空间significator指派器，但地面分野表本身是冻结映射；随行政区和时代变化是否更新，当前卷没有说明。",
        "",
        "## 六、对功能隐藏与天干化曜主线的意义",
        "",
        "本卷显示一种成熟的工程链：真天象经形色、方位、宿次离散后，被转换成主客、将帅、边地、城垒等事项角色。它能说明“行星/天象→significator角色→专题判断”在中国军占中确实存在。",
        "",
        f"但全卷精确词计数：化曜 **{all_text.count('化曜')}**、十干化曜 **{all_text.count('十干化曜')}**。没有年干→十角色→七政四余曜的闭合表，也没有甲火乙孛序。",
        "",
        "判定：",
        "",
        "- 真天象被工程化为事项角色：**B（文本结构直接可见）**；",
        "- 与天干化曜属于上位功能同族：**B−参考**；",
        "- 本卷直接派生天干化曜：**D，当前无证**；",
        "- 因宋代法律而隐藏成此形式：**GAP**；",
        "- 与希腊占星同源/平行/表面相似：**本轮未判，不能由分野/五星同名裸推同源**。",
        "",
        "## 七、诚实缺口",
        "",
        "- 原书总名、作者、年代、前七卷和篇1—81缺失。",
        "- 无影印或可靠点校本，无法校正“危、宝、壁”等疑误宿名及大量地名。",
        "- 条目索引以非空物理行为单位；一行可能含多条断语，不等于独立统计样本。",
        "- 未对五星位置、客星/流星事件或分野行政区做年代复算。",
        "- 未验证任何军占断语的预测效果；观测输入真实不等于输出有效。",
        "- 平台简介引《资治通鉴》“杂占禁绝”只是类目说明，不能据此给本卷断代或建立宋法因果。",
        "",
        "## 八、复现",
        "",
        "```powershell",
        "python 工具/杂占卷八完整蒸馏_codex.py",
        "```",
        "",
        "脚本校验篇82—88全覆盖、条目连续且哈希互异、七个文本锚及化曜零结果，并重写条目TSV与本报告。",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    rows = build_rows()
    validate(rows)
    write_tsv(rows)
    write_report(rows)
    print(f"items={len(rows)} chapters={len({r['chapter_no'] for r in rows})}")
    print(TSV.relative_to(ROOT))
    print(REPORT.relative_to(ROOT))


if __name__ == "__main__":
    main()
