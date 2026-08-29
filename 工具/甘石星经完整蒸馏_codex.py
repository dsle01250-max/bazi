from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "甘石星经"
BLOCK_TSV = BOOK / "星官逐块索引_20260829_甘石星经_codex.tsv"
MANSION_TSV = BOOK / "东方北方十四宿表_20260829_甘石星经_codex.tsv"
SIGNATURE_TSV = BOOK / "功能签名统计_20260829_甘石星经_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_甘石星经当前两卷_codex.md"

EAST = ("角宿", "亢宿", "氏宿", "房宿", "心宿", "神宫 尾宿", "箕宿")
NORTH = ("斗宿", "牵牛", "女宿", "虚宿", "危宿", "室宿", "壁宿")
SOUTH = ("井宿", "鬼宿", "柳宿", "星宿", "张宿", "翼宿", "轸宿")
WEST = ("奎宿", "娄宿", "胃宿", "昴宿", "毕宿", "觜宿", "参宿")


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def load(index: int) -> str:
    return (BOOK / f"ch{index:03d}.txt").read_text(encoding="utf-8")


def is_title(line: str) -> bool:
    text = line.strip()
    return bool(text and len(text) <= 12 and not text.startswith("#") and not re.search(r"[，。；：！？，]", text) and text not in ("卷上", "卷下"))


def classify(text: str) -> str:
    if any(word in text for word in ("天子", "帝王", "人主", "皇后", "太子", "大臣", "三公", "百官")):
        return "court_governance"
    if any(word in text for word in ("兵起", "将军", "军", "武备", "盗贼", "胡兵", "边兵")):
        return "war_security"
    if any(word in text for word in ("五谷", "米贵", "大饥", "农", "布帛", "市易", "财", "仓库")):
        return "agriculture_economy"
    if any(word in text for word in ("水灾", "大水", "旱", "风雨", "雷电", "云雨", "地动")):
        return "weather_disaster"
    if any(word in text for word in ("刑狱", "法官", "牢", "诛", "斩", "赦")):
        return "law_punishment"
    return "office_object_or_misc"


def build_blocks() -> list[dict[str, object]]:
    rows = []
    item = 0
    for index, volume in ((3, "卷上"), (4, "卷下")):
        raw_lines = load(index).splitlines()
        starts = [(line_no, line.strip()) for line_no, line in enumerate(raw_lines, 1) if is_title(line)]
        for pos, (line_no, title) in enumerate(starts):
            end_line = starts[pos + 1][0] if pos + 1 < len(starts) else len(raw_lines) + 1
            body_lines = [
                line.strip() for line in raw_lines[line_no:end_line - 1]
                if line.strip()
                and not line.startswith("#")
                and not re.match(r"^[东南西北]方七宿", line.strip())
            ]
            body = "\n".join(body_lines)
            item += 1
            rows.append({
                "item": item,
                "volume": volume,
                "file": f"ch{index:03d}.txt",
                "line": line_no,
                "title": title,
                "function": classify(body),
                "chars": len(body),
                "star_count_phrase": 1 if re.search(r"[一二三四五六七八九十百四]+星", body[:80]) else 0,
                "position_anchor": 1 if re.search(r"(在.{0,18}[东西南北]|入.{0,8}[一二三四五六七八九十百半]+度|去北辰|去北极|黄道)", body) else 0,
                "brightness_state": 1 if re.search(r"(明|暗|微小|色|芒角|动摇|移|亡)", body) else 0,
                "sun_moon": 1 if re.search(r"日月|日蚀|月蚀|月晕", body) else 0,
                "five_planets": 1 if re.search(r"五星|木星|火星|土星|金星|水星|太白|荧惑|辰星", body) else 0,
                "transient": 1 if re.search(r"彗孛|彗星|客星|客守|流星|虹蜺", body) else 0,
                "timing": 1 if re.search(r"[一二三四五六七八九十百]+日|[一二三四五六七八九十百]+年|期", body) else 0,
                "sha12": sha12(title + "\n" + body),
                "text": body.replace("\n", " / "),
            })
    return rows


def mansion_rows(blocks: list[dict[str, object]]) -> list[dict[str, object]]:
    by_title = {str(row["title"]): row for row in blocks}
    rows = []
    for quadrant, titles in (("东方", EAST), ("北方", NORTH)):
        for order, title in enumerate(titles, 1):
            assert title in by_title, title
            row = by_title[title]
            text = str(row["text"])
            degree = re.search(r"([一二三四五六七八九十百零〇两\d]+度(?:半)?)", text)
            rows.append({
                "quadrant": quadrant,
                "order": order,
                "title": title,
                "volume": row["volume"],
                "line": row["line"],
                "degree_phrase": degree.group(1) if degree else "",
                "position_anchor": row["position_anchor"],
                "five_planets": row["five_planets"],
                "transient": row["transient"],
                "chars": row["chars"],
                "sha12": row["sha12"],
            })
    assert len(rows) == 14
    return rows


def signature_rows(blocks: list[dict[str, object]]) -> list[dict[str, object]]:
    fields = ("star_count_phrase", "position_anchor", "brightness_state", "sun_moon", "five_planets", "transient", "timing")
    rows = []
    for field in fields:
        count = sum(int(row[field]) for row in blocks)
        rows.append({"signature": field, "blocks": count, "denominator": len(blocks), "rate": f"{count / len(blocks):.4f}"})
    functions = sorted({str(row["function"]) for row in blocks})
    for function in functions:
        count = sum(row["function"] == function for row in blocks)
        rows.append({"signature": f"function:{function}", "blocks": count, "denominator": len(blocks), "rate": f"{count / len(blocks):.4f}"})
    return rows


def validate(blocks: list[dict[str, object]], mansions: list[dict[str, object]]) -> dict[str, int]:
    assert len(blocks) > 140
    assert len({(row["volume"], row["line"]) for row in blocks}) == len(blocks)
    assert [row["title"] for row in mansions[:7]] == list(EAST)
    assert [row["title"] for row in mansions[7:]] == list(NORTH)
    all_text = "\n".join(load(index) for index in range(1, 5))
    for title in SOUTH + WEST:
        assert not any(row["title"] == title for row in blocks), title
    for phrase in ("东方七宿，三十三星", "北方七宿三十五星", "凡日月五星", "彗孛入中宫"):
        assert phrase in all_text, phrase
    return {word: all_text.count(word) for word in ("化曜", "十干化曜", "甲火", "乙孛", "五星", "二十八宿", "去北辰", "去北极", "彗孛", "客星", "流星")}


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def write_report(blocks: list[dict[str, object]], mansions: list[dict[str, object]], signatures: list[dict[str, object]], counts: dict[str, int]) -> None:
    volume_counts = {volume: sum(row["volume"] == volume for row in blocks) for volume in ("卷上", "卷下")}
    function_counts: dict[str, int] = {}
    for row in blocks:
        function_counts[str(row["function"])] = function_counts.get(str(row["function"]), 0) + 1
    sig = {str(row["signature"]): int(row["blocks"]) for row in signatures}
    lines = [
        "# 《甘石星经》当前电子两卷完整功能蒸馏（Codex）", "", "作者：Codex  ", "日期：2026-08-29  ",
        "底本：`书籍/甘石星经/ch001.txt`—`ch004.txt`（现代EPUB电子转录；无影印本、刊叶、辑佚出处标注）", "",
        "## 一、覆盖与文本身份", "",
        "- 当前4文件全部审计：`ch001`现代简介，`ch002`数字版权，`ch003/004`题作卷上/卷下的星官正文。",
        f"- 正文按短标题机械切成 **{len(blocks)}** 个星官/星区块：卷上{volume_counts['卷上']}、卷下{volume_counts['卷下']}。这里的完整仅指当前两卷电子文本覆盖，不是《甘石星经》原书复原。",
        "- 简介自己承认原书早佚、今存片段，却又把当前文件包装成甘德/石申合编成书；正文无逐条《开元占经》出处、甘氏/石氏标识或版本说明，不能把整卷直接断为战国原文。",
        "- 当前正文的形态是星官名＋星数/相对位置＋职官取象＋明暗动摇＋日月五星客彗守犯占辞，更接近后世星经汇编/辑录层。具体成书层次保持GAP。", "",
        "## 二、范围闭合与缺失", "",
        "正文明确出现“东方七宿”与“北方七宿”，十四宿全部具名：东方角亢氐（电子本作“氏”）房心尾箕，北方斗牛女虚危室壁。十四宿表按规范宿序列示，同时保存原卷行号。", "",
        "| 象限 | 实存 | 应有 | 状态 |", "|---|---:|---:|---|", "| 东方 | 7 | 7 | 闭合 |", "| 北方 | 7 | 7 | 闭合 |", "| 南方 | 0 | 7 | 缺井鬼柳星张翼轸 |", "| 西方 | 0 | 7 | 缺奎娄胃昴毕觜参 |", "",
        "因此当前传本只有二十八宿的一半。平台简介所称甘德五星运行、石申恒星坐标两部分，在正文中也没有作为两个作者分卷出现；五星只作为守、犯、入、合等运行输入散见各星官占辞。", "",
        "## 三、星官块功能统计", "", "| 功能输出 | 块数 |", "|---|---:|",
    ]
    for function, count in sorted(function_counts.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"| `{function}` | {count} |")
    lines += [
        "", "| 输入/操作签名 | 块数 | 占全部 |", "|---|---:|---:|",
    ]
    for key, label in (("star_count_phrase", "星数/星名"), ("position_anchor", "相对位置/入宿度/去极"), ("brightness_state", "明暗色芒移动"), ("sun_moon", "日月食晕"), ("five_planets", "五星守犯"), ("transient", "客彗孛流星"), ("timing", "应期")):
        count = sig[key]
        lines.append(f"| {label} | {count} | {count / len(blocks):.1%} |")
    lines += [
        "", "## 四、完整功能机器", "",
        "**输入：** 固定星官/宿的相对位置、星数与季节属性；星体明暗大小颜色芒角动摇亡移；日月食晕；木火土金水五星的守犯入合逆行；客星、彗孛、流星等瞬变天象。  ",
        "**操作：** 先以星官位置确定观测对象→按明暗、动静、方向、停留天数和来犯天体分类→把星官预绑定的天廷职官/器物/地域事项作为输出域→附加七日、六十日、三年等应期。  ",
        "**输出：** 帝王后妃大臣、战争叛乱刑狱、农业物价饥荒、水旱疫病、道路津梁、边地郡国等军国事项。", "",
        "这里的星官不是纯装饰名：它先承担天空定位对象，再承担事项路由表。例如文昌预绑定文书/百官，贯索预绑定刑狱，库楼/羽林预绑定军备；同一火星守犯因目标星官不同而输出不同事项。", "",
        "## 五、真观测与事项映射必须分账", "",
        "- 星数、相对方向、入某宿若干度、去北辰/北极若干度，以及五星守犯、逆行、彗孛流星，原则上属于`real-observation`或可由天文位置复核的输入。",
        "- 当前文字存在大量OCR/传抄损坏，如“氏宿”应与东方七宿的氐宿关系待影印核字，“去北辰一日二十度”等明显疑误；没有历元、坐标系和星表对应，不能直接当精密现代坐标。",
        "- 把明暗守犯映射成君臣死亡、兵起、米贵或水旱，是`analogical/schematic significator routing`；真实天象输入不自动验证这些断语。",
        "- 整机判为`real-observation + schematic output`的hybrid。", "",
        "## 六、功能化意义", "",
        "最清楚的工程结构是`target star group -> assigned domain -> event carrier -> domain-specific judgment`。固定星官先被派为政治、军事、市场、农业等事项主；行星或瞬变天象再作为事件载体进入该事项域。", "",
        "这与天干化曜共享“给天体/星区分派事项角色”的上位功能，但键不同：本书由真实星官位置与来犯天体触发，化曜由年干关系键给真曜分配官财印等角色。只能判**功能同族B−**，不能据此推出逐项派生。", "",
        "## 七、与天干化曜主线", "",
        f"精确计数：化曜 **{counts['化曜']}**、十干化曜 **{counts['十干化曜']}**、甲火 **{counts['甲火']}**、乙孛 **{counts['乙孛']}**、五星 **{counts['五星']}**、二十八宿 **{counts['二十八宿']}**、去北辰 **{counts['去北辰']}**、去北极 **{counts['去北极']}**、彗孛 **{counts['彗孛']}**、客星 **{counts['客星']}**、流星 **{counts['流星']}**。", "",
        "- **支持（B−）：** 星官事项域＋真实行星/瞬变天象载体构成可观察输入到significator输出的完整样板。",
        "- **不支持（D）：** 无年干→十曜表，无官财印十神重键，无甲火乙孛曜序，不能作为化曜直接母本。",
        "- **断代（GAP）：** 当前电子本不能证明每条文字属于甘德或石申，更不能用现代简介把后世汇编整体前推至战国。",
        "- **宋禁隐藏（GAP）：** 没有宋代法律、改名或技术转写链。",
        "- **跨文明三分法：** 本轮未建立逐技法跨文明可比件，暂列表面相似/共享星占功能，不报希腊同源。", "",
        "## 八、重要纠偏", "",
        "- “中国现存最早星表”是平台简介主张；当前文件没有原书见证链，不能升为本轮结论。",
        "- 本文不是独立五星推步书；没有五星历元、周期参数或位置计算式。",
        "- 文中“木星/火星”等有时指五行季节属性，有时指来守的行星，须由句法区分，不能统一按真曜或统一按五行。",
        "- 北斗“谓之七政”是北斗七星政治功能，不等同日月五星七政体系。",
        "- 东方氐宿在标题写“氏宿”，牵牛未写“牛宿”；本轮按上下文建立规范映射，但保留原题。", "",
        "- 卷上物理次序为角→亢→房→氏→心，房、氐相对规范宿序倒置；本轮不静默改正文次序，十四宿表用原行号暴露该问题。", "",
        "## 九、证据等级", "", "| 主张 | 等级 | 边界 |", "|---|---|---|",
        "| 当前两卷星官块与东方/北方十四宿闭合 | A− | 对仓库电子文本可复现 |",
        "| 真观测输入＋事项路由hybrid | B | 输入结构明示，断语效力未验证 |",
        "| 与化曜属于significator功能同族 | B− | 上位功能相似，键型和角色表不同 |",
        "| 当前两卷就是战国甘德石申原书 | D | 缺版本、逐条出处和南西两方 |",
        "| 直接派生天干化曜 | D | 关键映射全缺 |", "",
        "## 十、复现", "", "```powershell", "python 工具/甘石星经完整蒸馏_codex.py", "```", "",
        "脚本重写三份TSV和本报告，校验星官块唯一性、东方/北方14宿闭合、南方/西方14宿缺失、关键观测锚及化曜精确词。", "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    blocks = build_blocks()
    mansions = mansion_rows(blocks)
    signatures = signature_rows(blocks)
    counts = validate(blocks, mansions)
    write_tsv(BLOCK_TSV, blocks, list(blocks[0]))
    write_tsv(MANSION_TSV, mansions, list(mansions[0]))
    write_tsv(SIGNATURE_TSV, signatures, list(signatures[0]))
    write_report(blocks, mansions, signatures, counts)
    print({"blocks": len(blocks), "mansions": len(mansions), "signatures": len(signatures), "counts": counts})


if __name__ == "__main__":
    main()
