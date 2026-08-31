#!/usr/bin/env python3
"""Distill the local Taiping Jing compilation with source-layer accounting."""

from __future__ import annotations

import csv
import hashlib
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "书籍" / "太平经" / "全文.txt"
TSV = ROOT / "书籍" / "太平经" / "分部索引_20260829_codex.tsv"
REPORT = ROOT / "书籍" / "太平经" / "蒸馏_20260829_太平经_codex.md"
STRICT = re.compile(
    r"^(?:(?:太平经·)?([甲乙丙丁戊己庚辛壬癸])部"
    r"(?:不分卷|之[一二三四五六七八九十百]+|[一二三四五六七八九十百]+至[一二三四五六七八九十百]+)"
    r"（(.+)）|附录·太平经佚文)$"
)

TAG_TERMS = {
    "承负司命与善恶簿籍": ("承负", "司命", "命籍", "青录", "黑文", "善恶", "福", "罪"),
    "守一养生与医疗": ("守一", "长生", "寿", "病", "医", "针", "灸", "精", "神", "食气"),
    "帝王三纲与太平政治": ("帝王", "人君", "君臣", "三纲", "百姓", "民", "治", "太平"),
    "灾异历数与占候": ("灾异", "瑞应", "占", "候", "阳九", "百六", "甲申", "历", "推算", "五星", "星宿"),
    "阴阳五行与气类感应": ("阴阳", "五行", "元气", "三气", "四时", "感动", "相应", "天人"),
    "经书传授与核验": ("经", "书", "文", "师", "弟子", "传", "验", "实核", "不失铢分"),
    "财用生产与社会救济": ("财", "富", "贫", "衣食", "仓", "田", "商", "救", "女", "鳏寡"),
}
KEYWORDS = [
    "承负", "司命", "命", "寿", "本命", "守一", "太平", "帝王", "三纲", "灾异",
    "瑞应", "占", "候", "历", "五星", "星宿", "阴阳", "五行", "四时", "甲申",
    "阳九", "百六", "生年", "生日", "化曜", "十干化曜",
]
CITATION_MARKERS = ("《三洞珠囊》", "《上清道类事相》", "《云笈七签》", "引《太平经》", "佚文")


@dataclass(frozen=True)
class Block:
    physical_id: int
    heading: str
    part: str
    volume_scope: str
    text: str
    sha12: str


def compact(text: str) -> str:
    return re.sub(r"\s+", "", text)


def parse() -> list[Block]:
    lines = SOURCE.read_text(encoding="utf-8", errors="replace").splitlines()
    heads: list[tuple[int, re.Match[str]]] = []
    for index, line in enumerate(lines):
        if line != line.strip():
            continue
        match = STRICT.match(line)
        if match:
            heads.append((index, match))
    blocks = []
    for physical_id, (start, match) in enumerate(heads, 1):
        end = heads[physical_id][0] if physical_id < len(heads) else len(lines)
        heading = lines[start].strip()
        body_lines = lines[start + 1 : end]
        while body_lines and not body_lines[0].strip():
            body_lines.pop(0)
        if body_lines and body_lines[0].strip() == heading:
            body_lines.pop(0)
        body = "\n".join(body_lines).strip()
        part = match.group(1) or "附录"
        volume_scope = match.group(2) or "佚文"
        digest = hashlib.sha256(compact(body).encode("utf-8")).hexdigest()[:12]
        blocks.append(Block(physical_id, heading, part, volume_scope, body, digest))
    return blocks


def source_layer(block: Block) -> str:
    if block.part == "附录":
        return "modern_editorial_appendix"
    if block.part in {"甲", "乙", "辛", "壬", "癸"}:
        return "taipingjing_chao_or_substitute_layer"
    return "extant_daozang_or_hejiao_reconstruction"


def tag_scores(text: str) -> dict[str, int]:
    value = compact(text)
    return {tag: sum(value.count(term) for term in terms) for tag, terms in TAG_TERMS.items()}


def dominant_tag(text: str) -> str:
    scores = tag_scores(text)
    return max(scores, key=lambda tag: (scores[tag], -list(TAG_TERMS).index(tag)))


def first_sentence(text: str, limit: int = 100) -> str:
    value = compact(text)
    sentence = re.split(r"(?<=[。！？])", value)[0]
    return sentence[:limit]


def validate(blocks: list[Block]) -> None:
    assert len(blocks) == 69, f"expected 69 physical blocks, got {len(blocks)}"
    headings = Counter(block.heading for block in blocks)
    assert len(headings) == 68, f"expected 68 canonical units, got {len(headings)}"
    assert headings["己部之十二（卷九十七）"] == 2
    assert all(count == 1 for heading, count in headings.items() if heading != "己部之十二（卷九十七）")
    assert blocks[0].heading == "甲部不分卷（卷一至十七）"
    assert blocks[-1].heading == "附录·太平经佚文"
    assert all(block.text for block in blocks)
    assert not any("庚部之十一" in block.heading or "卷一百十三" in block.heading for block in blocks)
    # Canary: indented TOC headings must not be parsed as physical blocks.
    assert not STRICT.match("    甲部不分卷（卷一至十七）")


def canonical_blocks(blocks: list[Block]) -> list[Block]:
    seen = set()
    result = []
    for block in blocks:
        if block.heading in seen:
            continue
        seen.add(block.heading)
        result.append(block)
    return result


def write_tsv(blocks: list[Block]) -> None:
    first_id: dict[str, int] = {}
    with TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow([
            "physical_id", "heading", "part", "volume_scope", "source_layer", "duplicate_of",
            "sha12", "chars", "dominant_tag", "tag_scores", "citation_marker_count", "opening",
            *[f"kw_{keyword}" for keyword in KEYWORDS],
        ])
        for block in blocks:
            duplicate_of = first_id.get(block.heading, "")
            first_id.setdefault(block.heading, block.physical_id)
            value = compact(block.text)
            scores = tag_scores(block.text)
            writer.writerow([
                block.physical_id, block.heading, block.part, block.volume_scope, source_layer(block),
                duplicate_of, block.sha12, len(value), dominant_tag(block.text),
                ";".join(f"{tag}:{score}" for tag, score in scores.items()),
                sum(block.text.count(marker) for marker in CITATION_MARKERS), first_sentence(block.text),
                *[value.count(keyword) for keyword in KEYWORDS],
            ])


def write_report(blocks: list[Block]) -> None:
    canonical = canonical_blocks(blocks)
    part_counts = Counter(block.part for block in canonical)
    tag_counts = Counter(dominant_tag(block.text) for block in canonical)
    physical_chars = sum(len(compact(block.text)) for block in blocks)
    canonical_chars = sum(len(compact(block.text)) for block in canonical)
    lines = [
        "# 《太平经》完整功能蒸馏（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-29  ",
        "底本：`书籍/太平经/全文.txt`（《太平经合校》系统的现代电子转录，非单一时代连续原本）",
        "",
        "## 一、覆盖与版本边界",
        "",
        f"- 物理正文块 **{len(blocks)}**，去重后的规范单元 **{len(canonical)}**（67个部卷单元＋1个佚文附录）。物理文本约{physical_chars:,}字；规范文本约{canonical_chars:,}字。",
        "- `己部之十二（卷九十七）`在文件中整段出现两次，TSV保留两条物理记录并用`duplicate_of`连接；学术计数只取首条。",
        "- `庚部之十一（卷一百十三）`不见；庚部十三至十四、己部九至十等以合卷单元保存。故不能用“72章”替代当前文件实际边界。",
        "- 文件附录自述：今《道藏》残本含57卷实存正文及《太平经钞》；甲部佚失后由《灵素紫文》补入，王明又据多种引书校补。故甲乙辛壬癸不分卷层、丙至庚残卷层、引书补文和现代附录必须分账。",
        "",
        "### 规范单元按部闭合",
        "",
        "| 部 | 单元数 |",
        "|---|---:|",
    ]
    for part in "甲乙丙丁戊己庚辛壬癸":
        lines.append(f"| {part} | {part_counts[part]} |")
    lines.append(f"| 附录 | {part_counts['附录']} |")
    lines += [
        "",
        "## 二、功能路由",
        "",
        "主标签由固定词组计数产生，只作精读路由；一个单元可同时包含多个机器。",
        "“灾异历数与占候”主标签计数为0，只表示它未成为任何整部单元的最高分标签；阳九、甲申、历纪、五星等原文命中及关键段落仍须单独精读，不能把0解释为内容不存在。",
        "",
        "| 主标签 | 单元数 |",
        "|---|---:|",
    ]
    for tag in TAG_TERMS:
        lines.append(f"| {tag} | {tag_counts[tag]} |")
    lines += [
        "",
        "## 三、关键结论",
        "",
        "### 1. 旧结论需要拆层修正",
        "",
        "Claude-A旧备忘把《太平经》概括为“承负＋司命＋守一的宗教伦理决定论，非推算术”。承负主轴成立，但对**当前合校本整体**而言过强：文件确有出生年月日时、阳九百六/甲申灾期、漏刻历纪、五星占候和统计式效验。正确修正不是反过来说“东汉已有成熟个人命理”，而是：",
        "",
        "- **伦理改命层**：先人承负＋本人善恶→司命青录/黑文与命籍→寿夭、灾福；守一和积善可移籍增寿。",
        "- **国家灾期层**：阳九百六、大小甲申、历数和三光列星→灾变与圣君出世窗口。",
        "- **占候层**：五星/德星等监察王政，王相休废等气类对应帝王、宰辅、后宫、百姓。",
        "- **个人出生键层**：庚部十二以生年支、生日及月建王相等关系进入司候/录籍，输出寿命长短、德性与禄命；这是片段化的个人历法推命规则。",
        "- **养生操作层**：守一、悬象、四时五色、二十四时气、针灸脉度→疾病与延寿输出。",
        "- **版本限制**：最醒目的精确生辰和甲申灾期位于甲部替补/钞录层；庚部十二虽属现存道藏/合校重建层，其具体年代仍待版本校勘。两者都不能未经校勘倒灌为东汉《太平青领书》原貌。",
        "",
        "### 2. 确有个人出生键推算片段，但尚非闭合的子平式命盘",
        "",
        "> 甲部：太岁丙子兆气，皇平元年甲申成形，上和七年庚寅九月三日甲子卯时……育于……  ",
        "> 戊部：星数之度，各有其理……皆知吉凶所起，故置历纪。三百六十日，大小推算……二十四气前后……百刻为期。",
        "> 庚部之十二（卷一百十四）：命在子午，其命自长……虽见王相月建……生日直之天戊日，复直岁生，是为大德之人……禄命自当……年在寅中，命亦复长……申为其冲……故令小寿。",
        "",
        "庚部十二给出可直接拆解的个人规则：**生年支＋生日＋月建王相/冲合（输入）→司候与录籍（操作/状态）→寿命长短、德性和禄命（输出）**。因此，旧说“《太平经》只有伦理决定论、没有个人推算”在当前合校本文本层面已被反证。",
        "",
        "但该规则仍是片段：未见四柱全量输入、日主十神、年干十曜或事项宫位的闭合排盘。甲部精确生辰主要是圣传纪年，阳九甲申主要是集体灾期；附录另引《内品修真秘诀》在“本命之日”行法，属于后期引书层，不能与庚部十二合并成同一时代系统。故可确认的是**当前汇编含个人出生键推算**；它是否属于早期《太平青领书》，仍为版本年代未决。",
        "",
        "### 3. 功能机器不是单向决定论，而是可干预簿籍系统",
        "",
        "主合同是：**先人行为与当事人行为（输入）→承负累积、神吏监察、司命登记（状态机）→寿夭灾福与子孙结果（输出）→守一/积善/传经（反馈干预）**。这与《论衡》先天气禀不可更改明显不同；两书不能合称一个“汉代命不可算共识”。",
        "",
        "### 4. 宗法与宗教并非简单对抗",
        "",
        "文本把父母、君臣、师弟子、男女和君臣民三统映射到天地阴阳中和，再用承负把一代行为传给后世。它不是绕开宗法，而是把宗法伦理接入天曹簿籍和灾异反馈，使宗教奖惩成为维护三纲与国家太平的工程。故“合法神学”更适合描述其功能；是否被宋代法律收编或隐藏，仍需宋代材料，不能从东汉/后出道经层直接跳推。",
        "",
        "### 5. 化曜专项",
        "",
        "精确词“化曜/十干化曜”为0。现本有七曜、五星、德星/武星/柔星等政治significator，也有干支灾期和圣人生辰，但没有**年干→十曜→禄官印等事项角色**的闭合表。按三分法，此处属于**同功能线索/待传播判定**，不能报作化曜同源母本。",
        "",
        "## 四、规范单元索引（68/68）",
        "",
        "| # | 标题 | 来源层 | 字数 | 主标签 | 开篇 |",
        "|---:|---|---|---:|---|---|",
    ]
    for index, block in enumerate(canonical, 1):
        opening = first_sentence(block.text, 48).replace("|", "｜")
        lines.append(
            f"| {index} | {block.heading} | {source_layer(block)} | {len(compact(block.text))} | "
            f"{dominant_tag(block.text)} | {opening} |"
        )
    lines += [
        "",
        "## 五、使用边界",
        "",
        "1. 本蒸馏覆盖当前电子合校本，不是东汉原本校勘；任何断代主张必须回到具体部卷与引书来源。",
        "2. TSV中的主标签是路由器，不替代逐段语义；命中同词不自动等于同一技法。",
        "3. 伦理改命、国家灾期、占候、养生和个人命盘是不同输出对象，不得合并成一个“推命术”。",
        "4. 与Claude-A旧备忘的分歧仅登记于本文件，不改写其产物，交由后续版本学和用户裁决。",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    blocks = parse()
    validate(blocks)
    write_tsv(blocks)
    write_report(blocks)
    canonical = canonical_blocks(blocks)
    print(f"physical={len(blocks)} canonical={len(canonical)} tsv={TSV} report={REPORT}")
    print("parts=" + ",".join(f"{part}:{sum(b.part == part for b in canonical)}" for part in "甲乙丙丁戊己庚辛壬癸"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
