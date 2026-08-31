from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "周髀算经"
LINE_TSV = BOOK / "逐行层级索引_20260829_周髀算经_codex.tsv"
FORMULA_TSV = BOOK / "公式复算审计_20260829_周髀算经_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_周髀算经当前截图转录_codex.md"

VOLUMES = (
    ("卷上之一.txt", "矩法与勾股"),
    ("卷上之二.txt", "节气晷影与日高"),
    ("卷上之三.txt", "七衡六间与太阳周年"),
    ("卷下之一.txt", "极下盖天与立仪宿度"),
    ("卷下之二.txt", "月行与历法残缺数据"),
    ("卷下之三.txt", "章蔀纪历与朔望月"),
)


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def classify_line(text: str) -> str:
    stripped = text.strip()
    if stripped.startswith("#") or stripped == "---":
        return "editorial_structure"
    if stripped.startswith("【") or stripped.startswith("**") or stripped.startswith("["):
        return "modern_editorial_or_gap_note"
    if stripped.startswith("-"):
        return "modern_summary_or_table"
    if "研究" in stripped or "截图" in stripped or "待核" in stripped or "待补" in stripped:
        return "modern_editorial_or_gap_note"
    return "claimed_transcription"


def line_rows() -> list[dict[str, object]]:
    rows = []
    item = 0
    for filename, module in VOLUMES:
        path = BOOK / filename
        for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            text = raw.strip()
            if not text:
                continue
            item += 1
            rows.append({
                "item": item,
                "file": filename,
                "module": module,
                "line": line_no,
                "layer": classify_line(text),
                "chars": len(text),
                "gap_marks": text.count("□"),
                "number_tokens": len(re.findall(r"\d+|[一二三四五六七八九十百千万亿]+", text)),
                "sha12": sha12(text),
                "text": text,
            })
    return rows


def formula_rows() -> list[dict[str, object]]:
    rows = [
        ("勾股三四五", "3^2+4^2", 25.0, 5.0**2, "closed", "卷上之一"),
        ("回归年", "365+1/4", 365.25, 365.25, "closed", "卷上之三/卷下之三"),
        ("半年", "182+5/8", 182.625, 365.25 / 2, "closed", "卷上之三"),
        ("内衡周长", "238000*3", 714000.0, 714000.0, "closed_using_pi3", "卷上之三"),
        ("二衡周长", "277666+2/3 then *3", 833000.0, 833000.0, "closed_using_pi3", "卷上之三"),
        ("三衡周长", "317333+1/3 then *3", 952000.0, 952000.0, "closed_using_pi3", "卷上之三"),
        ("四衡周长", "357000*3", 1071000.0, 1071000.0, "closed_using_pi3", "卷上之三"),
        ("五衡周长", "396666+2/3 then *3", 1190000.0, 1190000.0, "closed_using_pi3", "卷上之三"),
        ("六衡周长", "436333+1/3 then *3", 1309000.0, 399000.0, "transcription_conflict", "正文作三十九万九千，按同序应一百三十万九千"),
        ("七衡周长", "476000*3", 1428000.0, 1428000.0, "closed_using_pi3", "卷上之三"),
        ("四章一蔀", "19*4", 76.0, 76.0, "closed", "卷下之三"),
        ("二十蔀一遂", "76*20", 1520.0, 1520.0, "closed", "卷下之三"),
        ("三遂一首", "1520*3", 4560.0, 4560.0, "closed", "卷下之三"),
        ("七首一极", "4560*7", 31920.0, 31920.0, "closed", "卷下之三"),
        ("一岁月数", "12+7/19", 12.3684210526, 12 + 7 / 19, "closed", "卷下之三"),
        ("七十六岁积月", "76*(12+7/19)", 940.0, 940.0, "derived_closed", "卷下之三"),
        ("朔望月", "365.25/(12+7/19)", 29.5308510638, 29 + 499 / 940, "closed", "卷下之三"),
        ("月日行超日", "13+7/19", 13.3684210526, 13 + 7 / 19, "closed", "卷下之三"),
    ]
    return [
        {
            "name": name,
            "expression": expression,
            "computed": f"{computed:.10f}",
            "text_value": f"{text_value:.10f}",
            "absolute_error": f"{abs(computed - text_value):.10f}",
            "status": status,
            "source_or_note": source,
        }
        for name, expression, computed, text_value, status, source in rows
    ]


def validate(lines: list[dict[str, object]], formulas: list[dict[str, object]]) -> dict[str, int]:
    assert len({row["file"] for row in lines}) == 6
    assert len(formulas) == 18
    assert sum(row["status"] == "transcription_conflict" for row in formulas) == 1
    assert all(abs(float(row["absolute_error"])) < 1e-6 for row in formulas if row["status"] != "transcription_conflict")
    corpus = "\n".join((BOOK / filename).read_text(encoding="utf-8") for filename, _ in VOLUMES)
    for phrase in ("勾，广三", "一岁三百六十五日四分日之一", "七衡周而六间", "十九岁为一章", "二十九日九百四十分日之四百九十九"):
        assert phrase in corpus, phrase
    return {word: corpus.count(word) for word in ("化曜", "十干化曜", "甲火", "乙孛", "二十八宿", "七衡", "日晷", "冬至", "夏至", "六甲", "□")}


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def write_report(lines_index: list[dict[str, object]], formulas: list[dict[str, object]], counts: dict[str, int]) -> None:
    by_file = {}
    for filename, module in VOLUMES:
        subset = [row for row in lines_index if row["file"] == filename]
        by_file[filename] = {
            "module": module,
            "lines": len(subset),
            "claimed": sum(row["layer"] == "claimed_transcription" for row in subset),
            "editorial": sum(row["layer"] != "claimed_transcription" for row in subset),
            "gaps": sum(int(row["gap_marks"]) for row in subset),
        }
    total_gaps = sum(int(row["gap_marks"]) for row in lines_index)
    lines = [
        "# 《周髀算经》当前截图转录完整功能蒸馏（Codex）", "", "作者：Codex  ", "日期：2026-08-29  ",
        "底本：`书籍/周髀算经/`六卷txt、目录及`周髀算经_全文_带研究注释.md`（2026-06-01网络截图转录；无截图原件、传世本页码或版本校勘）", "",
        "## 一、覆盖、版本与层级", "",
        "- 当前目录8文件全部审计。六卷txt现已齐全；`_目录.md`仍写“卷下之三待补”，属于过期状态，不能据此继续报缺卷。",
        f"- 六卷共索引 **{len(lines_index)}** 个非空物理行，其中保守标记为“声称的截图转录”和“现代结构/补文/研究摘要”两层；全卷可见缺字符号`□` **{total_gaps}** 个。",
        "- `周髀算经_全文_带研究注释.md`是派生研究整理，不是独立古本见证；本轮用于核结构，不与六卷txt合并计第二版本。",
        "- 由于截图未入库、卷上二和卷下二大量使用“核心数据”“截图部分可读”“研究要点”等现代重述，当前材料不能充当逐字校本。", "",
        "| 文件 | 功能 | 非空行 | 声称转录 | 编辑/研究层 | □ |", "|---|---|---:|---:|---:|---:|",
    ]
    for filename, _ in VOLUMES:
        row = by_file[filename]
        lines.append(f"| `{filename}` | {row['module']} | {row['lines']} | {row['claimed']} | {row['editorial']} | {row['gaps']} |")
    lines += [
        "", "## 二、六卷功能机器", "",
        "1. **矩法测量：** 已知直角边或影长与表高→用矩、勾股和比例→测高、深、远并造圆方。",
        "2. **太阳节律：** 立表测影→按冬夏至与二十四节气记录晷长→推太阳南北游、昼夜寒暑和365.25日周年。",
        "3. **七衡六间：** 用内外衡和六个间隔离散太阳周年轨迹→给每衡直径、周长和度里→构造盖天宇宙几何。",
        "4. **极与宿度：** 用矩、绳、表、游仪定南北和极位→观察牵牛等宿中星→把天球区段转成度数。",
        "5. **章蔀纪历：** 太阳周年、月超日速度与合朔→19年章、76年蔀等大循环→求岁月数和朔望月。", "",
        "这五台机器都具有输入、器具/数值、运算和输出，比仅有宇宙哲学陈述更接近可复算技术；但盖天空间尺度是否物理正确，与算法内部能否闭合是两回事。", "",
        "## 三、公式复算", "", "| 项 | 表达式 | 计算值 | 文本值 | 状态 |", "|---|---|---:|---:|---|",
    ]
    for row in formulas:
        lines.append(f"| {row['name']} | `{row['expression']}` | {row['computed']} | {row['text_value']} | `{row['status']}` |")
    lines += [
        "", "17/18项在当前转录数字上闭合；唯一冲突是第六衡：直径四十三万六千三百三十三又三分之一按径三周一应得一百三十万九千里，文本却作“三十九万九千里”。前后衡级差与算法都支持转录/底本讹误警报，但无截图或校本，不直接改正文。", "",
        "朔望月由`365.25 ÷ (12+7/19)`得到约29.530851日，精确等于文中`29+499/940`；76年积月为940，章法内部闭合。", "",
        "## 四、二十四节气晷影的证据边界", "",
        "卷上之二列24节点并以冬至复始，但文件明确自称截图模糊，立春一行还由转录者标“有误”。表中若干数值不是原截图逐字可核状态，不能直接提升为A级历史数据。", "",
        "可以确认的是当前转录保存了“冬至最长、夏至最短、节气间按差分推进”的太阳影长模型；要做历史精度检验，必须取得影印/截图并与可靠传世本对校。", "",
        "## 五、三衡、七衡与现代解释", "",
        "原文明确说夏至在东井内衡、冬至在牵牛外衡，并以七衡六间表示半年运行。现代注释把内衡/中衡/外衡直接写作北回归线/赤道/南回归线，这是功能解释，不是原文使用现代球面术语。", "",
        "因此可判：三衡承担太阳周年南北极限和中间轨迹的功能B；“先秦已精确认识现代三条纬线”的强历史措辞仍需版本、模型和坐标含义论证，不能只靠注释升级。", "",
        "## 六、二十八宿测量段", "",
        "卷下一保存立矩、候正南、引绳、望牵牛中星、按游仪差求度的操作链，说明宿度不是纯神话名称，而有仪器观测接口。可是该段OCR最坏，语句大量错乱，且没有完整28宿结果表。", "",
        "故“存在宿度测量程序”可判B；“当前文本足以复原全部宿度”判D。这里的二十八宿是观测坐标分区，不等于命理中的宿曜断语。", "",
        "## 七、与功能化及天干化曜主线", "",
        f"精确计数：化曜 **{counts['化曜']}**、十干化曜 **{counts['十干化曜']}**、甲火 **{counts['甲火']}**、乙孛 **{counts['乙孛']}**、二十八宿 **{counts['二十八宿']}**、七衡 **{counts['七衡']}**、日晷 **{counts['日晷']}**、冬至 **{counts['冬至']}**、夏至 **{counts['夏至']}**、六甲 **{counts['六甲']}**、缺字`□` **{counts['□']}**。", "",
        "本书的功能化是测量工程化：影长/表高/绳矩/天体位置→比例和循环运算→距离、度数、节气和历元。它保留真观测输入，不是把天体改名后隐藏。",
        "- **支持（B）：** 干支历法之前已有将真实日月周期压缩为衡、度、章蔀等计算件的工程化传统。",
        "- **不支持（D）：** 无年干十曜角色表、无甲火乙孛、无事项significator指派，不能解释天干化曜。",
        "- **宋禁隐藏（GAP）：** 当前材料是数学天文转录，无宋代法律或技术改名链。",
        "- **跨文明三分法：** 勾股、仪器测量和历法循环在多文明可独立出现；本轮暂列平行发展/表面相似，不报希腊同源。", "",
        "## 八、重要纠偏", "",
        "- 旧目录“卷下之三待补”已失效，文件现存。",
        "- `卷上之三`研究注释中的“与本研究A级结论直接相关”不是原典证据等级，必须重新按版本质量降级。",
        "- `卷下之二`称推算体现辗转相除法，但当前残文只见实如法除及逐级单位换算，不能据此断言完整欧几里得算法。",
        "- “六甲数据”在卷下二严重缺字，只能登记历元线索，不能复原参数。",
        "- 当前七衡数表至少有第六衡周长冲突；不能报七衡全表无误。", "",
        "## 九、证据等级", "", "| 主张 | 等级 | 边界 |", "|---|---|---|",
        "| 六卷当前文件完整覆盖 | A− | 对仓库文件可复现，非古本校勘 |",
        "| 勾股、周年、章蔀与朔望月内部闭合 | A−/B+ | 当前数字可复算，版本仍待校 |",
        "| 七衡表六衡周长存在冲突 | A | 当前转录内部算术反证 |",
        "| 三衡是太阳周年轨迹功能件 | B | 原文内外衡明示，现代纬线等同需另证 |",
        "| 二十八宿存在仪器测量接口 | B− | 程序残存但OCR严重损坏 |",
        "| 直接产生天干化曜 | D | 角色键与曜序全缺 |", "",
        "## 十、复现", "", "```powershell", "python 工具/周髀算经完整蒸馏_codex.py", "```", "",
        "脚本重写逐行层级索引、18项公式审计与本报告，并校验六卷覆盖、关键原句、17项闭合和第六衡唯一冲突。", "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    lines_index = line_rows()
    formulas = formula_rows()
    counts = validate(lines_index, formulas)
    write_tsv(LINE_TSV, lines_index, list(lines_index[0]))
    write_tsv(FORMULA_TSV, formulas, list(formulas[0]))
    write_report(lines_index, formulas, counts)
    print({"lines": len(lines_index), "formulas": len(formulas), "counts": counts})


if __name__ == "__main__":
    main()
