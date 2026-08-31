from __future__ import annotations

import csv
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "地理峦头诀"
MODULE_TSV = BOOK / "功能模块索引_20260829_地理峦头诀_codex.tsv"
TEST_TSV = BOOK / "五俗三畏判别器表_20260829_地理峦头诀_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_地理峦头诀当前手抄转录_codex.md"


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def load(index: int) -> str:
    return (BOOK / f"ch{index:03d}.txt").read_text(encoding="utf-8")


def lines_by_number() -> dict[int, str]:
    return {number: line.strip() for number, line in enumerate(load(3).splitlines(), 1) if line.strip()}


def build_modules() -> list[dict[str, object]]:
    lines = lines_by_number()
    specs = (
        ("总诀", "水口与关拦", (5,), "water_gate_screen"),
        ("总诀", "来龙星体与行度", (7,), "dragon_form_screen"),
        ("总诀", "穴形与局势", (9,), "site_form_screen"),
        ("五俗", "五俗引", (13,), "methodological_preface"),
        ("五俗", "尽龙", (17,), "reject_end_of_ridge_rule"),
        ("五俗", "龙虎钳口", (21,), "reject_symmetric_clamp_rule"),
        ("五俗", "两水合襟", (25,), "reject_water_confluence_rule"),
        ("五俗", "顶正星峰", (29,), "reject_center_peak_rule"),
        ("五俗", "阔大明堂", (33,), "reject_large_hall_rule"),
        ("三畏", "三畏引", (37,), "risk_first_preface"),
        ("三畏", "到头硬直", (41,), "hard_straight_risk"),
        ("三畏", "穴前倾泻", (45,), "drainage_risk"),
        ("三畏", "顺砂过堂", (49, 51), "downstream_sand_risk"),
    )
    rows = []
    for item, (section, title, line_numbers, function) in enumerate(specs, 1):
        text = "\n".join(lines[number] for number in line_numbers)
        rows.append({
            "item": item,
            "section": section,
            "title": title,
            "line_start": line_numbers[0],
            "line_end": line_numbers[-1],
            "function": function,
            "chars": len(text),
            "observable_terms": sum(text.count(word) for word in ("水", "山", "砂", "龙", "穴", "明堂", "高", "低", "左", "右", "来", "去")),
            "outcome_terms": sum(text.count(word) for word in ("富", "贵", "贫", "绝", "败", "人丁", "财", "发福", "官")),
            "sha12": sha12(text),
            "text": text.replace("\n", " / "),
        })
    return rows


def build_tests() -> list[dict[str, object]]:
    rows = [
        ("五俗", "尽龙", "龙脉尽头必结穴", "尽处常散漫、龙虎不包、明堂空旷；作者称腰结与余枝亦可结", "查余气、包裹、明堂与停息，不以是否尽头单判"),
        ("五俗", "龙虎钳口", "龙虎左右对称钳抱才是穴", "大地可有龙无虎、长短不齐或外山回护；对称大明堂亦有败例", "看砂水顺逆和下手一边兜收，不以形似钳口单判"),
        ("五俗", "两水合襟", "两水交会处必是穴", "交会正中常山嘴尖、水直泄、龙虎过长；合水也可只是枝脚", "检查来龙结作和转折拦收，必要时取合处左右而非正中"),
        ("五俗", "顶正星峰", "端正山峰必须正中下穴", "粗硬直泻可能煞当头；真实穴可在角、耳、肩井、翼阿等偏处", "联合来龙缓急与左右砂水，按煞所在侧向偏移"),
        ("五俗", "阔大明堂", "明堂越宽阔越吉", "太阔则风散气、水无界；作者举大地前局紧密或不见田水反例", "看内局、界水、砂拱和水口闭藏，宽度不能脱离聚气条件"),
        ("三畏", "到头硬直", "直脉可作下笋穴", "枪头、鼠尾、覆钟、绷面等硬直形态被列为停息不足", "先检平正、柔缓和停息；硬直作为淘汰条件"),
        ("三畏", "穴前倾泻", "水略有小弯即可视为曲水有情", "近水看似弯，登穴远望仍可能整体直泻", "改变观察尺度，从穴位高处复核是否有十余丈交织和砂拦"),
        ("三畏", "顺砂过堂", "见左右砂即可称护卫", "顺逆取决于水来去；上手顺砂越堂会形成退神", "先确定水流方向，再判下手进神是否收紧水口；逆局另论"),
    ]
    return [
        {"group": group, "name": name, "rejected_heuristic": rejected, "counterevidence": evidence, "replacement_test": replacement}
        for group, name, rejected, evidence, replacement in rows
    ]


def validate(modules: list[dict[str, object]], tests: list[dict[str, object]]) -> dict[str, int]:
    assert len(modules) == 13
    assert len(tests) == 8
    assert sum(row["section"] == "五俗" for row in modules) == 6
    assert sum(row["section"] == "三畏" for row in modules) == 4
    text = "\n".join(load(index) for index in range(1, 5))
    for phrase in ("五俗示戒", "三畏者何", "顺逆二字", "先观水口", "穴不必泥两水合襟"):
        assert phrase in text, phrase
    return {word: text.count(word) for word in ("五星", "九星", "太阳", "太阴", "日月", "化曜", "十干化曜", "甲火", "乙孛", "二十八宿", "罗盘", "天干", "地支")}


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def write_report(modules: list[dict[str, object]], tests: list[dict[str, object]], counts: dict[str, int]) -> None:
    lines = [
        "# 《地理峦头诀》当前手抄转录完整功能蒸馏（Codex）", "", "作者：Codex  ", "日期：2026-08-29  ",
        "底本：`书籍/地理峦头诀/ch001.txt`—`ch004.txt`（现代电子转录；无手抄本图像、抄录年代、叶码或校勘记）", "",
        "## 一、覆盖与文本身份", "",
        "- 当前4文件全部审计：`ch001`平台简介，`ch002`现代前言，`ch003`主体诀文，`ch004`导航。",
        "- 前言称本地姜名梁凿贵、清末民初化州人，并称录自所得一本无书名手抄本；但没有手抄本影像、持有人、抄者、录入者或地方文献旁证。因此只能确认**现代转录自称层**，不能独立坐实作者与年代。",
        f"- 主体闭合为 **{len(modules)}** 个功能模块：总诀3、五俗引＋五俗6、三畏引＋三畏4。五俗与三畏的八个具体条目另建判别器表。", "",
        "## 二、完整功能机器", "",
        "**输入：** 水口开闭、山脉来去与停息、脉体粗细硬软、龙虎案砂长短、明堂尺度、水流方向和曲直、穴位附近高低平坦。  ",
        "**操作：** 先从水口逆追来龙→检过峡、开帐、停息与包裹→识别窝钳乳突等候选穴→用五俗排除单一形状教条→用三畏优先淘汰硬直、倾泻和顺砂过堂→按来龙与砂水关系偏移或保留候选点。  ",
        "**输出：** 可追/勿观、正下/侧下、可葬/弃置，以及富贵科甲、人丁财禄或败绝等传统断语。", "",
        "前半部分可以形成现场勘察和候选点筛选流程；从地貌形态跳到后代富贵贫绝则是另一层因果主张，不能因前半段可观察而一并验证。", "",
        "## 三、五俗＋三畏是一组反教条判别器", "", "| 组 | 条目 | 被拒绝的单键规则 | 替代判据 |", "|---|---|---|---|",
    ]
    for row in tests:
        lines.append(f"| {row['group']} | {row['name']} | {row['rejected_heuristic']} | {row['replacement_test']} |")
    lines += [
        "", "八条具有共同结构：`popular single cue -> counterexample -> contextual variables -> revised decision`。作者不是简单反对尽龙、龙虎、合水、明堂等概念，而是反对把其中任一项当充分条件。", "",
        "尤其“穴前倾泻”要求从水边近看切换到穴位高处远看，是明确的**观察尺度翻面canary**；“顺砂过堂”要求先确定水来去，说明同一砂形随方向键改变角色。", "",
        "## 四、形势观察与象征标签分账", "",
        "| 层 | 内容 | 性质 |", "|---|---|---|",
        "| 现场输入 | 山、水、坡度、硬软、曲直、左右、开闭、距离 | 可观察，部分可测量 |",
        "| 形态分类 | 龙、虎、帐、峡、窝钳乳突、明堂、水口 | 工程化地貌标签 |",
        "| 星名形体 | 贪狼、廉贞、文曲、太阳、金水、五星九星 | 山形/格名标签，不读取真星位 |",
        "| 决策 | 追踪、舍弃、正下、偏下、剪砂、取下手 | 可执行操作 |",
        "| 人事输出 | 王侯、科甲、富贵、人丁、败绝 | 传统断语，未验证 |", "",
        "因此本书是以现实地形为输入的`environment-coupled`系统，但其星名主要是形态分类器。`太阳金水出科甲`中的太阳不是出生时太阳黄经；`五星入庙`也没有庙旺度数或行星计算。", "",
        "## 五、功能化与隐藏主线", "",
        "这本书提供一种不同于化曜的工程化：把复杂连续地貌压缩成龙穴砂水、星峰和进退神等中间标签，再用反例和方向条件筛选。标签的功能是减少现场判断复杂度，而不是隐藏某颗真实行星。", "",
        f"精确词计数：五星 **{counts['五星']}**、九星 **{counts['九星']}**、太阳 **{counts['太阳']}**、太阴 **{counts['太阴']}**、日月 **{counts['日月']}**、化曜 **{counts['化曜']}**、十干化曜 **{counts['十干化曜']}**、甲火 **{counts['甲火']}**、乙孛 **{counts['乙孛']}**、二十八宿 **{counts['二十八宿']}**、罗盘 **{counts['罗盘']}**、天干 **{counts['天干']}**、地支 **{counts['地支']}**。", "",
        "- **支持（B）：** 星曜名可被工程化为山形角色标签，且同一形状必须连同方向、尺度和邻接条件运行。",
        "- **不支持（D）：** 无真曜坐标、无年干→曜角色表、无甲火乙孛，不能作为天干化曜母本或化曜消砂实例。",
        "- **宋禁隐藏（GAP）：** 当前自称清末民初手抄传统，无法律、改名或连续传承证据，不能证明宋代占星被隐藏成峦头。",
        "- **跨文明三分法：** 当前只有普遍的地形分类功能，暂列表面相似，不报希腊或其他文明同源。", "",
        "## 六、文本与数据问题", "",
        "- `ch003`有“红**妓女”“水**锁完固”等残留星号，疑为平台脱敏或格式损坏，不据此校字。",
        "- 正文有“掏泥/坭/泥”“及弟/及第”“日月镇守”等异文或讹字，无影印本不能统一。",
        "- 引《疑龙经》《葬经》及多条“古人曰”，但无卷页和版本；只能当本文内部引用，不能自动给本书断代。",
        "- 作者所称覆验千余处、应验如影响均无独立样本台账，只判C级自述，不当效力数据。",
        "- 当前正文只见五俗与三畏，前言没有原手抄本完整目录，无法判断是否尚有缺页。", "",
        "## 七、证据等级", "", "| 主张 | 等级 | 边界 |", "|---|---|---|",
        "| 当前转录13模块与五俗三畏闭合 | A− | 对仓库文本可复现 |",
        "| 八条反单键判别器结构 | B | 原文有反例和替代条件 |",
        "| 星名是山形标签而非真曜输入 | B | 全文无星历接口，语境为形峦 |",
        "| 本地姜作者及清末民初手抄身份 | C | 仅现代前言自述 |",
        "| 地貌必然导致后代富贵败绝 | D/未验证 | 无独立效果数据 |",
        "| 由天干化曜隐藏转写而来 | D | 关键键型与传播链均缺 |", "",
        "## 八、复现", "", "```powershell", "python 工具/地理峦头诀完整蒸馏_codex.py", "```", "",
        "脚本重写两份TSV和本报告，校验13模块、五俗三畏8条、核心原句及化曜/真曜接口词项。", "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    modules = build_modules()
    tests = build_tests()
    counts = validate(modules, tests)
    write_tsv(MODULE_TSV, modules, list(modules[0]))
    write_tsv(TEST_TSV, tests, list(tests[0]))
    write_report(modules, tests, counts)
    print({"modules": len(modules), "tests": len(tests), "counts": counts})


if __name__ == "__main__":
    main()
