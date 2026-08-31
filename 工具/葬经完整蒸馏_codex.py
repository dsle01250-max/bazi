from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "葬经"
ROOT_TSV = BOOK / "原文句段索引_20260829_葬经_codex.tsv"
COMMENTARY_TSV = BOOK / "译文注讲29组索引_20260829_葬经_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_葬经_codex.md"

KEYWORDS = (
    "生气", "风", "水", "土", "势", "形", "支", "垄", "穴", "葬", "阴阳", "五行", "四势",
    "青龙", "白虎", "朱雀", "玄武", "方位", "土圭", "岁时", "三吉", "六凶", "阳宅", "阴宅",
    "罗盘", "理气", "消砂", "纳水", "分金", "建筑", "工厂", "天干", "地支", "化曜",
)


def sha12(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def compact(text: str) -> str:
    return re.sub(r"[^\u3400-\u9fffA-Za-z0-9]", "", text)


def function(text: str) -> str:
    if any(word in text for word in ("土圭", "方位", "玉尺", "远迩", "遐迩", "深浅")):
        return "measurement_siting"
    if any(word in text for word in ("不可葬", "凶宅", "六凶", "五害", "破死", "灭亡", "凶")):
        return "exclusion_failure"
    if any(word in text for word in ("青龙", "白虎", "朱雀", "玄武", "四势", "龙虎")):
        return "four_forms_protection"
    if any(word in text for word in ("水", "得水", "界水", "藏风", "风水")):
        return "water_wind_qi_control"
    if any(word in text for word in ("势", "形", "山", "支", "垄", "冈", "阜")):
        return "terrain_form"
    if any(word in text for word in ("父母", "本骸", "遗体", "鬼福", "感而应")):
        return "ancestor_descendant_response"
    if any(word in text for word in ("生气", "阴阳", "土", "云", "雨")):
        return "qi_cosmology"
    if any(word in text for word in ("岁时", "合朔", "三吉")):
        return "ritual_timing"
    return "burial_omen"


def build_root_rows() -> list[dict[str, object]]:
    text = (BOOK / "ch004.txt").read_text(encoding="utf-8")
    body = text.split("【《葬经》原文】", 2)[-1].strip()
    pieces = [piece.strip() for piece in re.split(r"(?<=[。！？])", body) if compact(piece)]
    rows = []
    for index, piece in enumerate(pieces, 1):
        row: dict[str, object] = {
            "segment": index,
            "function": function(piece),
            "chars": len(piece),
            "sha12": sha12(piece.encode("utf-8")),
            "text": piece,
        }
        row.update({f"kw_{word}": piece.count(word) for word in KEYWORDS})
        rows.append(row)
    return rows


def build_commentary_rows() -> list[dict[str, object]]:
    lines = (BOOK / "ch005.txt").read_text(encoding="utf-8").splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith("◇原文：")]
    root = compact((BOOK / "ch004.txt").read_text(encoding="utf-8"))
    rows = []
    for index, start in enumerate(starts, 1):
        end = starts[index] if index < len(starts) else len(lines)
        quote = lines[start].split("◇原文：", 1)[1].strip()
        block = [line.strip() for line in lines[start + 1:end] if line.strip()]
        details = [line.removeprefix("【详解】").strip() for line in block]
        explanation = " ".join(details)
        qcompact = compact(quote)
        exact = bool(qcompact and qcompact in root)
        modern_terms = [word for word in ("阳宅", "工厂", "飞机场", "办公大楼", "现代", "罗盘", "理气", "消砂", "纳水", "分金", "建筑") if word in explanation]
        row: dict[str, object] = {
            "group": index,
            "quote": quote,
            "explanation": explanation,
            "root_exact_compact": "yes" if exact else "no",
            "function": function(quote),
            "modern_extension": "yes" if modern_terms else "no",
            "modern_terms": "|".join(modern_terms),
            "quote_chars": len(quote),
            "explanation_chars": len(explanation),
            "sha12": sha12((quote + "\n" + explanation).encode("utf-8")),
        }
        row.update({f"kw_{word}": (quote + explanation).count(word) for word in KEYWORDS})
        rows.append(row)
    return rows


def validate(root_rows: list[dict[str, object]], commentary_rows: list[dict[str, object]]) -> None:
    assert len(KEYWORDS) == len(set(KEYWORDS))
    assert len(root_rows) > 80
    assert [row["segment"] for row in root_rows] == list(range(1, len(root_rows) + 1))
    assert len(commentary_rows) == 29
    assert [row["group"] for row in commentary_rows] == list(range(1, 30))
    assert len({row["sha12"] for row in commentary_rows}) == 29
    root = (BOOK / "ch004.txt").read_text(encoding="utf-8")
    commentary = (BOOK / "ch005.txt").read_text(encoding="utf-8")
    for phrase in ("葬者，藏也，乘生气也", "气乘风则散界水则止", "得水为上，藏风次之", "山之不可葬者五", "穴有三吉"):
        assert phrase in root, phrase
    for phrase in ("工厂、商店、车站、码头、飞机场", "方，即理气", "罗盘的始祖"):
        assert phrase in commentary, phrase
    assert (root + commentary).count("化曜") == 0


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def write_report(root_rows: list[dict[str, object]], commentary_rows: list[dict[str, object]]) -> None:
    exact = sum(row["root_exact_compact"] == "yes" for row in commentary_rows)
    modern = sum(row["modern_extension"] == "yes" for row in commentary_rows)
    functions: dict[str, int] = {}
    for row in root_rows:
        functions[str(row["function"])] = functions.get(str(row["function"]), 0) + 1
    all_text = "\n".join((BOOK / f"ch{i:03d}.txt").read_text(encoding="utf-8") for i in range(1, 6))
    lines = [
        "# 《葬经》完整功能蒸馏（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-29  ",
        "底本：`书籍/葬经/ch001.txt`—`ch005.txt`（现代数字出版EPUB转录；无影印本、古刊叶码）",
        "",
        "## 一、覆盖与版本分层",
        "",
        "- 当前5文件全部审计：`ch001`平台营销简介，`ch002`2011数字版权信息，`ch003`现代“五大核心理论”摘要，`ch004`短原文，`ch005`现代译文注讲。",
        f"- `ch004`按句末标点拆为 **{len(root_rows)}** 个原文句段；`ch005`闭合为 **29/29组**“原文＋详解”。",
        f"- 29组引文去标点规范化后，只有 **{exact}/29** 能作为连续字符串直接回钩`ch004`；其余包含异文、增删、重排或来自另一传本，须版本校勘。",
        f"- **{modern}/29**组详解含阳宅、工厂、机场、罗盘、理气、消砂纳水、建筑等明确现代/后起扩展词；这些属于接受史，不能倒灌为原经。",
        "- “郭璞撰”在当前材料只见平台与数字版权题署；没有晋本、早期引录或古刊见证，本轮不作作者年代升级。",
        "",
        "## 二、原文功能分布",
        "",
        "该分类以句段为检索单位，不把句段当独立统计样本。",
        "",
        "| 功能 | 句段 |",
        "|---|---:|",
    ]
    for label, count in sorted(functions.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"| `{label}` | {count} |")
    lines += [
        f"| **合计** | **{sum(functions.values())}** |",
        "",
        "## 三、原经的工程合同",
        "",
        "### 1. 生气是地中流动状态，不是星曜代号",
        "",
        "> 阴阳之气，噫而为风，升而为云，降而为雨，行乎地中则为生气。  ",
        "> 土者气之体……气者水之母……土形气行。",
        "",
        "原文把土、地势、水和风组织为一套地表/地下过程模型：土承载气，气沿地势运行，在势止处聚集；风使其散，水界使其止。无论这一自然理论是否符合现代地学，它在文本内部有明确的输入、状态和边界条件。",
        "",
        "### 2. 选址算法是“追起点—识来势—找停止—检查聚散”",
        "",
        "**输入：** 山地/平地、脉骨、远势近形、土质、水流、四周砂体。  ",
        "**运算：** 原其起、乘其止；势与形顺逆；水是否回环止来龙；风口是否使气散；支龙/垄龙分别取巅/麓；深浅、方位、远近调整。  ",
        "**输出：** 可葬/不可葬、穴位位置、深浅与工程修整。",
        "",
        "文本有实际测量接口“土圭测其方位，玉尺度其远迩”，但没有提供完整仪器刻度、坐标算法或罗盘盘层；后注将土圭直接解释成罗盘始祖，是解释层。",
        "",
        "### 3. 得水、藏风和四势是聚气控制件",
        "",
        "> 风水之法，得水为上，藏风次之。",
        "",
        "得水不是抽象吉名，而是用水使来势停止并聚集；藏风是防止生气扩散。青龙、白虎、朱雀、玄武在原文中对应穴位左、右、前、后形势及其抱卫/开泄状态，是地形角色，而不是要求观测四个真实天体。",
        "",
        "### 4. 失败条件和工程约束明确存在",
        "",
        "五类不可葬山为童、断、石、过、独；另有土干湿砂砾、龙虎缺陷、明堂开泄、势形逆反等负条件。三吉包括时机、阴阳土质、目力工力；六凶还包括岁时乖、能力与工程规模不匹配、僭逼及怪变。",
        "",
        "这说明系统不只是形似断语，也包含排除条件、测量、施工与错误诊断。",
        "",
        "### 5. 从地形到后代祸福是另一层因果跳跃",
        "",
        "> 人受体于父母，本骸得气，遗体受应。  ",
        "> 气感而应，鬼福及人。",
        "",
        "原文以同气感应连接祖先遗骸和后人，再输出贵寿贫富与政治等级。这个输出不是由地形测量自然推出；需要独立验证，不能因为前半段能观察地形水势，就把后半段人事应验一并判为实测。",
        "",
        "## 四、现代注讲做了哪些重编",
        "",
        "1. 把“葬/藏”扩展到阳宅、工厂、商店、车站、码头、机场和城市。",
        "2. 把生气解释成类似具体物质、同频电波和阴阳斗争，并用现代科学措辞包装。",
        "3. 把原文“方”系统化为理气，把土圭连到罗盘，把形势术扩成格龙、消砂、纳水、立向、分金和建筑设计。",
        "4. 把四势、五土、长生十二宫等接到后世风水术语体系。",
        "",
        "这些扩展对研究现代风水解释史有价值，但不是`ch004`原文直接证据。尤其“潜科学”“同频率电波”只是注者比喻，不能提升为科学验证。",
        "",
        "## 五、与功能隐藏和天干化曜主线的关系",
        "",
        "《葬经》提供了一个清晰的工程化过程：连续地形与水势→势/形/支/垄/四势等中间标签→选址、深浅、施工和人事输出。这能证明传统术数会把自然环境压缩成可操作符号。",
        "",
        f"但全本精确计数：化曜 **{all_text.count('化曜')}**、天干 **{all_text.count('天干')}**、地支 **{all_text.count('地支')}**。没有年干角色键、七政四余真曜或甲火乙孛序。",
        "",
        "判定：环境功能工程化B；四势名称的地形角色化B；直接解释天干化曜D；宋禁导致风水/命理隐藏GAP；跨文明同源/平行/表面相似本轮未判。",
        "",
        "## 六、重要纠偏",
        "",
        "- `ch003`所称“生气/得水/形势/神砂/地气五论”是现代摘要，不是原文目录。",
        "- 青龙白虎朱雀玄武在本文是穴位四周地形职能，不是真星输入。",
        "- 原文有土圭和玉尺，不等于已经出现后世多层罗盘。",
        "- 原文以阴宅葬骸为中心；把所有生活生产空间纳入阳宅，是现代详解扩展。",
        "- 地形观察可操作，不自动验证“遗骸同气感应后代”的人事因果。",
        "",
        "## 七、诚实缺口",
        "",
        "- 无影印、古刊或异本，无法校定`ch004`与29组引文的差异。",
        "- 作者郭璞及成书年代未完成版本学验证。",
        "- 原文句段按现代标点机械切分，句数不是古代篇章数。",
        "- 未进行地形、土壤、水文或后代人事的实证检验。",
        "- 未恢复土圭、玉尺和岁时选择的完整算法。",
        "- 现代注讲作者、年代和所据版本在当前文件中未说明。",
        "",
        "## 八、复现",
        "",
        "```powershell",
        "python 工具/葬经完整蒸馏_codex.py",
        "```",
        "",
        "脚本校验原文核心锚、29组连续注讲、现代扩展canary和化曜零结果，并重写两份TSV及本报告。",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    root_rows = build_root_rows()
    commentary_rows = build_commentary_rows()
    validate(root_rows, commentary_rows)
    write_tsv(ROOT_TSV, root_rows, ["segment", "function", "chars", "sha12", "text", *[f"kw_{word}" for word in KEYWORDS]])
    write_tsv(
        COMMENTARY_TSV,
        commentary_rows,
        [
            "group", "quote", "explanation", "root_exact_compact", "function", "modern_extension", "modern_terms",
            "quote_chars", "explanation_chars", "sha12", *[f"kw_{word}" for word in KEYWORDS],
        ],
    )
    write_report(root_rows, commentary_rows)
    print(
        f"root_segments={len(root_rows)} commentary_groups={len(commentary_rows)} "
        f"exact={sum(r['root_exact_compact'] == 'yes' for r in commentary_rows)} "
        f"modern={sum(r['modern_extension'] == 'yes' for r in commentary_rows)}"
    )
    print(ROOT_TSV.relative_to(ROOT))
    print(COMMENTARY_TSV.relative_to(ROOT))
    print(REPORT.relative_to(ROOT))


if __name__ == "__main__":
    main()
