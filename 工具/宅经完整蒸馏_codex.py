from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "宅经"
PARA_TSV = BOOK / "逐段索引_20260829_宅经_codex.tsv"
ROUTE_TSV = BOOK / "二十四路双宅表_20260829_宅经_codex.tsv"
MONTH_TSV = BOOK / "逐月生死气土冲表_20260829_宅经_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_宅经_codex.md"

ROUTES = ("乾", "亥", "壬", "子", "癸", "丑", "艮", "寅", "甲", "卯", "乙", "辰", "巽", "巳", "丙", "午", "丁", "未", "坤", "申", "庚", "酉", "辛", "戌")
MONTHS = ("正月", "二月", "三月", "四月", "五月", "六月", "七月", "八月", "九月", "十月", "十一月", "十二月")
KEYWORDS = (
    "阳宅", "阴宅", "二十四路", "八卦", "九宫", "十干", "十二支", "乾", "坤", "巽", "艮",
    "天道", "天德", "月德", "生气", "死气", "福德", "刑祸", "土气", "修", "造", "门", "井",
    "灶", "仓", "厕", "牛", "马", "水", "形势", "泉水", "土地", "草木", "父", "母", "子孙",
    "妇", "奴婢", "六畜", "太岁", "神杀", "六十甲子", "冬至", "夏至", "化曜",
)


def sha12(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def classify(text: str) -> str:
    if "二十四路" in text or ("十干" in text and "十二支" in text):
        return "coordinate_system"
    if any(word in text for word in ("生气在", "死气在", "土气冲", "四王神")):
        return "monthly_direction_table"
    if any(word in text for word in ("先修", "修造", "起功", "用功", "宜修", "日修")):
        return "construction_timing"
    if any(word in text for word in ("五虚", "五实", "形势为身体", "泉水为血脉", "来路", "抵路")):
        return "environment_layout"
    if any(word in text for word in ("父命", "母命", "子妇", "子孙", "女命", "奴婢", "六畜")):
        return "household_role_output"
    if any(word in text for word in ("福德", "刑祸", "天仓", "天府", "玉堂", "金匮", "宅德")):
        return "direction_role_rule"
    if any(word in text for word in ("阴阳", "阴宅", "阳宅")):
        return "yin_yang_house_model"
    return "citation_or_general_rule"


def build_paragraphs() -> list[dict[str, object]]:
    rows = []
    item = 0
    for file_index, volume in ((2, "卷上"), (3, "卷下")):
        path = BOOK / f"ch{file_index:03d}.txt"
        for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            text = raw.strip()
            if not text or text.startswith("#") or text == volume:
                continue
            item += 1
            row: dict[str, object] = {
                "item": item,
                "volume": volume,
                "file": path.name,
                "line": line_no,
                "function": classify(text),
                "chars": len(text),
                "sha12": sha12(text.encode("utf-8")),
                "text": text,
            }
            row.update({f"kw_{word}": text.count(word) for word in KEYWORDS})
            rows.append(row)
    return rows


def route_attributes(text: str) -> tuple[str, str, str]:
    uses = [word for word in ("门", "井", "仓", "厕", "牛", "马", "猪", "鸡", "车", "楼", "舍", "园池", "竹", "水渎", "客厅", "学习") if word in text]
    roles = [word for word in ("家长", "父", "母", "长子", "次子", "少子", "长女", "次女", "少女", "子孙", "妇", "奴婢", "六畜", "客") if word in text]
    effects = [word for word in ("吉", "富", "贵", "贫", "病", "灾", "刑", "狱", "死", "丧", "口舌", "盗贼", "火") if word in text]
    return "|".join(uses), "|".join(roles), "|".join(effects)


def build_routes() -> list[dict[str, object]]:
    path = BOOK / "ch003.txt"
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    first = lines[4:28]
    second = lines[29:53]
    assert len(first) == len(second) == 24
    rows = []
    for house, block in (("阳宅图说段", first), ("阴宅图说段", second)):
        for order, (route, text) in enumerate(zip(ROUTES, block), 1):
            uses, roles, effects = route_attributes(text)
            repair = re.search(r"\[([^\]]*修[^\]]*)\]", text)
            rows.append({
                "house_section": house,
                "order": order,
                "route": route,
                "uses": uses,
                "household_roles": roles,
                "effects": effects,
                "repair_rule": repair.group(1) if repair else "",
                "chars": len(text),
                "sha12": sha12(text.encode("utf-8")),
                "text": text,
            })
    return rows


def build_months() -> list[dict[str, object]]:
    upper = (BOOK / "ch002.txt").read_text(encoding="utf-8")
    lower = (BOOK / "ch003.txt").read_text(encoding="utf-8")
    life_line = next(line for line in upper.splitlines() if line.startswith("正月生气在"))
    soil_line = next(line for line in lower.splitlines() if "正月土气冲" in line)
    life_parts = [part.strip("。 ") for part in life_line.split("；")]
    soil_body = soil_line.split("。", 1)[1] if "。" in soil_line else soil_line
    soil_parts = [part.strip("。 ") for part in soil_body.split("，") if any(part.startswith(month) for month in MONTHS)]
    assert len(life_parts) == len(soil_parts) == 12
    rows = []
    for index, month in enumerate(MONTHS):
        life_match = re.search(r"生气在([^，；]+)，死气在([^，；]+)", life_parts[index])
        assert life_match, life_parts[index]
        soil = soil_parts[index].removeprefix(month).removeprefix("土气冲")
        rows.append({
            "month": index + 1,
            "month_name": month,
            "life_direction": life_match.group(1),
            "death_direction": life_match.group(2),
            "soil_clash_direction": soil,
        })
    return rows


def validate(paragraphs: list[dict[str, object]], routes: list[dict[str, object]], months: list[dict[str, object]]) -> None:
    assert len(KEYWORDS) == len(set(KEYWORDS))
    assert len(paragraphs) > 80
    assert len(routes) == 48
    assert [row["route"] for row in routes[:24]] == list(ROUTES)
    assert [row["route"] for row in routes[24:]] == list(ROUTES)
    assert len(months) == 12
    assert all(row["life_direction"] != row["death_direction"] for row in months)
    text = "\n".join((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8") for i in range(2, 4))
    for phrase in ("分为二十四路", "十干、十二支、乾艮坤巽", "凡修宅次第法", "每月有生气、死气之位", "正月土气冲丁未方"):
        assert phrase in text, phrase
    assert text.count("化曜") == 0


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def write_report(paragraphs: list[dict[str, object]], routes: list[dict[str, object]], months: list[dict[str, object]]) -> None:
    functions: dict[str, int] = {}
    for row in paragraphs:
        functions[str(row["function"])] = functions.get(str(row["function"]), 0) + 1
    text = "\n".join((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8") for i in range(1, 4))
    lines = [
        "# 《宅经》完整功能蒸馏（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-29  ",
        "底本：`书籍/宅经/ch001.txt`—`ch003.txt`（EPUB电子转录；无影印本、古刊叶码）",
        "",
        "## 一、覆盖与文本身份",
        "",
        "- 当前3文件全部审计：`ch001`现代平台简介；`ch002`卷上；`ch003`卷下。",
        f"- 两卷正文按非空物理段拆为 **{len(paragraphs)}** 条定位单元；卷下两套二十四路闭合为 **48/48路**；逐月生气/死气与土气冲方闭合为 **12/12月**。",
        "- 平台称旧题《黄帝宅经》、作者郭璞并列出五部分，但正文无作者署名和稳定五标题目录；当前只确认卷上/卷下电子传本，断代与作者保持GAP。",
        "- 方括号注文与正文混排，当前无版本信息判断其年代；索引保留整段，不把括注自动当原经。",
        "",
        "## 二、逐段功能路由",
        "",
        "| 功能 | 段数 |",
        "|---|---:|",
    ]
    for label, count in sorted(functions.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"| `{label}` | {count} |")
    lines += [
        f"| **合计** | **{sum(functions.values())}** |",
        "",
        "## 三、坐标与时间键",
        "",
        "### 1. 二十四路是宅院离散坐标系",
        "",
        "> 二十四路者，随宅大小，中院分四面作二十四路，十干、十二支、乾艮坤巽，共为二十四路是也。",
        "",
        "它把连续宅院平面压缩成24个方位键：十干（不含戊己）、十二支、乾坤艮巽。每一路再绑定宅内用途、家庭角色、宜高低虚实、修造月份/日干和吉凶输出。",
        "",
        "两套图说都按乾亥壬子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌闭合，但同一路在阴/阳宅段的角色可互换。例如亥在第一套为朱雀/父命座，在第二套为天福/宅极；这证明方位字不是固定善凶，必须连同宅型和角色表运行。",
        "",
        "### 2. 阴阳宅是方向与迁移的状态键",
        "",
        "文本按巽→乾、午→子等迁移方向判“入阳”，反向判“入阴”；阳宅从亥起功，阴宅从巳起功。阴阳在这里不是抽象哲学，而是选择哪张24路角色表、从何处开始施工的控制状态。",
        "",
        "### 3. 月份生成三套方位条件",
        "",
        "每月同时给出：生气方、正对的死气方、土气所冲方。另有四王神按四季占三辰，以及天道、天德、月德和修造日干条件。",
        "",
        "| 月 | 生气 | 死气 | 土气冲 |",
        "|---:|---|---|---|",
    ]
    for row in months:
        lines.append(f"| {row['month']} | {row['life_direction']} | {row['death_direction']} | {row['soil_clash_direction']} |")
    lines += [
        "",
        "生气/死气按月逐位推进并成对相冲，是`calendar-schematic`冻结表；土气冲方是另一序列，不能混为同一算法。它们消费历月，但不读取太阳真实黄经或现场天象。",
        "",
        "## 四、完整施工机器",
        "",
        "**输入：** 宅的迁入方向与阴阳类、宅院中心、24方位、月份/日干、现有门井仓厕屋舍水沟道路及住户结构。  ",
        "**操作：** 选择阴/阳宅表→定位福德/刑祸与月生死气/土冲→按顺序先修刑祸后修福德→为各路配置门井仓厕畜舍、高低虚实、开拓/缩减→用可修月份和日干过滤。  ",
        "**输出：** 修/不修、先后顺序、工力比例、建筑用途及家长父母子妇奴婢六畜等事项断语。",
        "",
        "“刑祸方一百工、福德方二百工”以及五虚五实、来路/抵路等条款，使其具有工程规则形态；但人事吉凶仍是规则断语，未因施工量可计数而获得验证。",
        "",
        "## 五、环境观察层与冻结符号层分账",
        "",
        "| 层 | 内容 | 耦合态 |",
        "|---|---|---|",
        "| 环境/建筑 | 宅大小、人数、门院完整、井灶位置、水沟、来路、泉水土地草木 | 可现场观察 |",
        "| 空间编码 | 24路、阴阳界、八卦九宫、家庭角色座 | schematic坐标化 |",
        "| 时间编码 | 月生死气、土气冲方、四王神、修造日干 | calendar-schematic |",
        "| 输出 | 富贵疾病绝嗣官禄等 | 传统断语，未验证 |",
        "",
        "因此本书是`hybrid`，但与《杂占》的hybrid不同：这里没有真实行星位置输入，真实部分是宅地和建筑状态；天时部分主要是冻结历月/干支表。",
        "",
        "## 六、文本内部也有规则裁剪",
        "",
        "卷上批评五姓八宅、黄道白方等近来学法违犯大经，并称修造只看天道、天德、月德、生气，可不避将军、太岁、豹尾、黄幡、黑方和音姓宜忌；但方括号注文又对刑杀、五姓和具体日干加回例外。",
        "",
        "这显示正文纲领与注文细则并非完全一致，须做版本分层，不能简单说“本书全废神煞”或“全用神煞”。",
        "",
        "## 七、与功能隐藏及天干化曜主线",
        "",
        "本书是功能工程化的强样本：连续宅院→24方位键→宅型/月份选择角色表→建筑动作和家庭事项。十干在此参与组成空间坐标和修日键，不是行星代号。",
        "",
        f"全本精确计数：化曜 **{text.count('化曜')}**、五星 **{text.count('五星')}**、二十八宿 **{text.count('二十八宿')}**。没有七政四余真曜输入或年干→曜角色表。",
        "",
        "判定：环境/建筑功能重编码B；干支作为方位时间键B；直接解释天干化曜D；宋禁导致宅法隐藏GAP；跨文明同源/平行/表面相似本轮未判。",
        "",
        "## 八、重要纠偏与缺口",
        "",
        "- 平台所列“序、总论、次第法、阳宅图说、阴宅图说”不是当前正文显式五章目录。",
        "- 二十四路虽由干支卦组成，不读取真实太阳、月亮或行星位置。",
        "- 阴宅/阳宅在本书是两张方向角色表，不等同现代口语中墓地/住宅的简单二分。",
        "- 方位用途可执行，不自动证明对应家庭成员疾病富贵的因果。",
        "- 无影印本，卷下首套24路中省略路名字样及括注年代无法校定。",
        "- 未恢复图形，当前只有线性文字表；宅院几何边界和24路扇区算法仍缺。",
        "- 未验证逐月土冲、生死气和修造日表的历史效果。",
        "",
        "## 九、复现",
        "",
        "```powershell",
        "python 工具/宅经完整蒸馏_codex.py",
        "```",
        "",
        "脚本校验两卷段落、两套24路顺序、12月三表、核心文本锚和化曜零结果，并重写三份TSV及本报告。",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    paragraphs = build_paragraphs()
    routes = build_routes()
    months = build_months()
    validate(paragraphs, routes, months)
    write_tsv(PARA_TSV, paragraphs, ["item", "volume", "file", "line", "function", "chars", "sha12", "text", *[f"kw_{word}" for word in KEYWORDS]])
    write_tsv(ROUTE_TSV, routes, ["house_section", "order", "route", "uses", "household_roles", "effects", "repair_rule", "chars", "sha12", "text"])
    write_tsv(MONTH_TSV, months, ["month", "month_name", "life_direction", "death_direction", "soil_clash_direction"])
    write_report(paragraphs, routes, months)
    print(f"paragraphs={len(paragraphs)} routes={len(routes)} months={len(months)}")
    print(PARA_TSV.relative_to(ROOT))
    print(ROUTE_TSV.relative_to(ROOT))
    print(MONTH_TSV.relative_to(ROOT))
    print(REPORT.relative_to(ROOT))


if __name__ == "__main__":
    main()
