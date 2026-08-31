from __future__ import annotations

import csv
import hashlib
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "Brihat_Parashara_Hora_Shastra"
SOURCE = BOOK / "ch001.txt"
NAV = BOOK / "_目录.md"
CHAPTER_TSV = BOOK / "章节索引_20260829_BPHS_codex.tsv"
CLUSTER_TSV = BOOK / "功能簇表_20260829_BPHS_codex.tsv"
EDITOR_TSV = BOOK / "编者增补审计_20260829_BPHS_codex.tsv"
KEYWORD_TSV = BOOK / "关键词接口审计_20260829_BPHS_codex.tsv"
REPORT = BOOK / "蒸馏_20260829_BPHS当前45章英译全文_codex.md"


CLUSTERS = [
    (1, 2, "神学宇宙论与九曜化身", "宇宙生成、毗湿奴化身与九曜的神学本体"),
    (3, 4, "九曜与十二宫基础", "活动graha、27宿、12rashi、Lagna及星曜/星座属性"),
    (5, 5, "特殊上升点", "Bhava/Ghati/Vighati等时间换算生成的特殊Lagna"),
    (6, 8, "分盘与星座照射", "十六分盘、分盘尊贵度及rashi drishti"),
    (9, 10, "出生凶险与解消", "早夭/父母风险组合及由吉曜、强命主等形成的抵消条件"),
    (11, 24, "十二宫事项与宫主", "十二bhava事项表、逐宫占断和宫主落宫组合"),
    (25, 25, "非发光点与子曜", "Dhuma等计算点、Gulika/Mandi及其宫位输出"),
    (26, 28, "相位与强度评价", "graha drishti、Shadbala、Ishta/Kashta强弱量化"),
    (29, 33, "Pada与Karaka角色层", "Bhava Pada、Upapada、Argala、行星角色与Karakamsha"),
    (34, 42, "Yoga组合断法", "Yoga Karaka、Nabhasha、月日王权财富贫困等组合分类"),
    (43, 44, "寿限与死亡角色", "寿命估计及Maraka行星的选择与时期触发"),
    (45, 45, "行星状态Avastha", "状态计算与九曜在各状态下的事项输出"),
]

KEYWORDS = [
    "Lagn", "grah", "rashi", "Nakshatra", "bhava", "dasha", "Vimshottari", "Yoga",
    "Rahu", "Ketu", "exaltation", "debilitation", "Drikganit", "latitude", "degree",
    "[addition", "Santhanam", "Yavanas", "year", "longevity", "king", "wealth",
]


def cluster_for(chapter: int) -> tuple[str, str]:
    for start, end, name, summary in CLUSTERS:
        if start <= chapter <= end:
            return name, summary
    raise AssertionError(chapter)


def page_at(text: str, pos: int) -> int:
    pages = list(re.finditer(r"^=== p(\d+) ===\s*$", text[:pos], flags=re.M))
    return int(pages[-1].group(1)) if pages else 1


def clean_body(text: str) -> str:
    return re.sub(r"^=== p\d+ ===\s*$", "", text, flags=re.M).strip()


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8-sig")
    nav = NAV.read_text(encoding="utf-8-sig")
    headings = list(re.finditer(r"^Chapter (\d+)\s*\n([^\n]+)", text, flags=re.M))
    nums = [int(m.group(1)) for m in headings]
    assert nums == list(range(1, 46)), nums
    pages = [int(x) for x in re.findall(r"^=== p(\d+) ===\s*$", text, flags=re.M)]
    assert pages == list(range(1, 104)), (pages[:3], pages[-3:], len(pages))
    assert "103页" in nav and "文本层完整" in nav

    chapter_rows: list[dict[str, object]] = []
    chapter_texts: dict[int, str] = {}
    for i, m in enumerate(headings):
        ch = int(m.group(1))
        start = m.start()
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        raw = text[start:end]
        body = clean_body(raw)
        chapter_texts[ch] = body
        start_page = page_at(text, start)
        end_page = page_at(text, end - 1)
        cluster, summary = cluster_for(ch)
        additions = len(re.findall(r"\[addition[^\]]*\]", body, flags=re.I))
        chapter_rows.append(
            {
                "章": ch,
                "标题": m.group(2).strip(),
                "起页": start_page,
                "止页": end_page,
                "字符数": len(body),
                "功能簇": cluster,
                "功能摘要": summary,
                "编者增补标记数": additions,
                "Lagn": len(re.findall(r"\bLagn\b", body, flags=re.I)),
                "grah": len(re.findall(r"\bgrahas?\b|\bgrah\b", body, flags=re.I)),
                "dasha": len(re.findall(r"\bdashas?\b|\bdasa\b", body, flags=re.I)),
            }
        )
    write_tsv(
        CHAPTER_TSV,
        ["章", "标题", "起页", "止页", "字符数", "功能簇", "功能摘要", "编者增补标记数", "Lagn", "grah", "dasha"],
        chapter_rows,
    )

    cluster_rows: list[dict[str, object]] = []
    for start, end, name, summary in CLUSTERS:
        subset = [r for r in chapter_rows if start <= int(r["章"]) <= end]
        cluster_rows.append(
            {
                "功能簇": name,
                "章节": f"{start}-{end}" if start != end else str(start),
                "章数": len(subset),
                "字符数": sum(int(r["字符数"]) for r in subset),
                "摘要": summary,
                "输入": "出生时地、真实/表列星位、Lagna、rashi、bhava与关系状态",
                "操作": "分盘、相位、强度、角色、组合、时期或状态分类",
                "输出": "按宫位与生活事项生成的条件式判断",
            }
        )
    write_tsv(CLUSTER_TSV, ["功能簇", "章节", "章数", "字符数", "摘要", "输入", "操作", "输出"], cluster_rows)

    editor_rows: list[dict[str, object]] = []
    editor_pattern = re.compile(r"\[(addition[^\]]*|Note[^\]]*|Translator[^\]]*)\]", flags=re.I)
    for ch, body in chapter_texts.items():
        for match in editor_pattern.finditer(body):
            excerpt = body[match.start() : match.start() + 220].replace("\n", " ")
            editor_rows.append({"章": ch, "标记": match.group(0), "片段": excerpt})
    write_tsv(EDITOR_TSV, ["章", "标记", "片段"], editor_rows)

    keyword_rows: list[dict[str, object]] = []
    for term in KEYWORDS:
        count = len(re.findall(re.escape(term), text, flags=re.I))
        chapters = [str(ch) for ch, body in chapter_texts.items() if re.search(re.escape(term), body, flags=re.I)]
        keyword_rows.append({"词项": term, "次数": count, "命中章": ",".join(chapters)})
    write_tsv(KEYWORD_TSV, ["词项", "次数", "命中章"], keyword_rows)

    assert len(chapter_rows) == 45
    assert sum(int(r["章数"]) for r in cluster_rows) == 45
    assert chapter_rows[0]["标题"] == "The Creation"
    assert chapter_rows[-1]["标题"] == "Avasthas of Grahas"
    assert not any("dasha" in str(r["标题"]).lower() for r in chapter_rows)
    assert len(editor_rows) == len(re.findall(r"\[addition[^\]]*\]", text, flags=re.I))
    exact = Counter({term: len(re.findall(re.escape(term), text, flags=re.I)) for term in KEYWORDS})
    sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    table = "\n".join(
        f"| {r['功能簇']} | {r['章节']} | {r['章数']} | {r['字符数']} | {r['摘要']} |" for r in cluster_rows
    )
    chapter_titles = "\n".join(
        f"| {r['章']} | {r['标题']} | {r['起页']}-{r['止页']} | {r['功能簇']} |" for r in chapter_rows
    )

    REPORT.write_text(
        f"""# 《Brihat Parashara Hora Shastra》当前45章英译全文蒸馏（Codex，2026-08-29）

> 作者：Codex  
> 对象：`书籍/Brihat_Parashara_Hora_Shastra/ch001.txt`  
> 来源层：用户上传PDF的PyMuPDF文本层提取，Hermes 2026-08-26入库  
> 关联：`备忘/增量备忘_20260826_洋侧源典对验_hermes.md`  
> 边界：补全文覆盖，不重做Hermes八锚对验，不把两份分析计为两个文本见证。

## 一、版本与完整性审计

- 当前提取文件 SHA-256：`{sha}`，页框 `p1-p103` **103/103连续**，章节标题 `Chapter 1-45` **45/45连续**。
- `_目录.md` 所称“文本层完整”可落实为：当前PDF的103页和45章提取闭合；它不自动证明该PDF等于所有梵本、重刊或更长BPHS传统的完整形态。
- 当前文本从 Chapter 1 `The Creation` 起，到 Chapter 45 `Avasthas of Grahas` 止。本报告称“全文”仅指这个入库版本，不外推为BPHS全部版本的终极全本。
- 45个章题中没有独立Dasha章；`dasha`虽在正文出现 **{exact['dasha']}** 次，`Vimshottari`仅 **{exact['Vimshottari']}** 次，多为局部提及。当前文件不足以代表BPHS传统的完整时期系统，这是作品级实质缺口，不是索引遗漏。
- 文中存在至少 **{len(editor_rows)} 个显式方括号编者/译者增补标记**，包括Santhanam增补；另有现代天文学解释。它们必须与经文译文分层，不能倒灌为帕罗奢原文。

## 二、功能簇总表

| 功能簇 | 章节 | 章数 | 字符数 | 摘要 |
|---|---:|---:|---:|---|
{table}

12簇合计45章，闭合当前版本。

## 三、全书工程化机器

### 3.1 输入层

出生时间与地点用于确定Lagna；行星、交点、27宿、12rashi与12bhava提供位置状态。Chapter 3明确要求按Drikganit取得给定时刻星位，并用地点相关的rashi rising durations求出生Lagna，说明其底盘依赖真实时地和天体位置。

### 3.2 运算层

运算不是单一一张表，而是多层流水线：黄道与地平上升点→分盘→相位→强度→宫与宫主→Pada/Karaka角色重键→Yoga组合→寿限/Maraka/状态。每一层保留或压缩前层信息，再路由到事项判断。

### 3.3 输出层

输出覆盖身体、财富、手足、父母、婚姻、子女、职业、权力、疾病、寿命等生活域。章11-24按bhava分题，章29-33重算角色参照，章34-42用组合模式汇总，章43-44讨论寿限/死亡角色的时期触发，章45加入状态条件；但当前版本没有独立Dasha系统章。

## 四、耦合态分层

- **real-coupled底盘**：真实时地、Lagna、graha位置、rashi、nakshatra、相位和部分强度。
- **derived astronomical**：分盘、特殊Lagna、Pada、强度值等由真实底盘计算的派生量。
- **schematic/semantic routing**：自然吉凶、宫义、Karaka事项角色、Yoga名称和生活域输出。
- 整机因此是 `real-coupled astronomical base + derived symbolic significator routing`，不能简化成纯天文，也不能说成纯符号查表。

## 五、与中国功能化框架的比较边界

### 5.1 可以比较的功能

BPHS与中国七政四余都具备真实星位底盘、宫位事项、强弱尊贵、相位/照射、角色主星和时期层。这些是可逐技法比较的功能接口。

### 5.2 不能据此直接推出的关系

共享“宫位管事项、行星有强弱、时间主星轮值”等上位功能，单独看可能是同源、平行或表面相似，必须依赖任意细节锚逐项裁决。Hermes已用旺度差异证明：旺宫共有而判别力低，日/木/土的具体旺度才有分支鉴别力。本批只登记该既有结论，不重复升级。

### 5.3 化曜

英文文本中当然没有中文术语“化曜/甲火/乙孛”。功能上，BPHS有graha→事项角色、宫主、Karaka和Dasha，但没有中国式“年干十键→十曜角色表→禄暗福耗”的同型输入/转换表。因此：

- BPHS可作为行星significator与time-lord功能比较源，判 **A（源典功能存在）**。
- “BPHS直接产生天干化曜”判 **D**；不能靠功能相似跨越键型和转换表缺口。
- 吠陀材料经何种文本进入中国、哪些层被本土年干重键，须逐技法传播锚；不得把整个BPHS批量宣布为化曜母本。

## 六、版本混层与可用性

- 显式编者增补：{len(editor_rows)}处；`Santhanam`精确出现 **{exact['Santhanam']}** 次，`[addition`出现 **{exact['[addition']}** 次。
- 现代解释可帮助理解算法，却不能当古代原文断代证据。
- 本批建立章节定位和功能合同；若要逐字征引梵文本体，仍需具体英译版本书目信息、梵文校本和对应偈号复核。

## 七、45章索引

| 章 | 标题 | 页框 | 功能簇 |
|---:|---|---:|---|
{chapter_titles}

## 八、证据分级

- **A-（当前电子版本结构）**：103页连续、45章连续、章节与功能簇闭合。
- **A（文本明示功能）**：Lagna/星位/分盘/相位/强度/bhava/Karaka/Yoga/寿限/Avastha等组件存在。
- **B+（整机功能模型）**：真实天文底盘与派生significator路由组合成混合系统。
- **D**：BPHS直接等于或直接生成中国年干化曜。
- **GAP**：当前英译的完整书目信息、梵文逐偈校勘、缺失的独立Dasha章节体系、与中国化曜之间的具体转换文本。

## 九、产物

- `章节索引_20260829_BPHS_codex.tsv`：45章页界、标题、字符数、功能簇及接口计数。
- `功能簇表_20260829_BPHS_codex.tsv`：12簇输入→操作→输出。
- `编者增补审计_20260829_BPHS_codex.tsv`：显式方括号增补定位。
- `关键词接口审计_20260829_BPHS_codex.tsv`：主要技术词及命中章。
- `工具/BPHS完整蒸馏_codex.py`：复现脚本与闭合断言。
""",
        encoding="utf-8",
    )
    print(
        {
            "pages": len(pages),
            "chapters": len(chapter_rows),
            "clusters": len(cluster_rows),
            "editorial_markers": len(editor_rows),
            "keywords": dict(exact),
        }
    )


if __name__ == "__main__":
    main()
