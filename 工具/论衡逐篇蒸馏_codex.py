#!/usr/bin/env python3
"""Build a complete, reproducible 84-essay digest for the local Lunheng text."""

from __future__ import annotations

import csv
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "书籍" / "论衡_王充" / "全文.txt"
TSV = ROOT / "书籍" / "论衡_王充" / "逐篇索引_20260829_codex.tsv"
REPORT = ROOT / "书籍" / "论衡_王充" / "蒸馏_20260829_论衡_codex.md"
HEADING = re.compile(r"^卷([一二三四五六七八九十]+)·(.+篇)$")


GROUPS = [
    ("命禄气禀与性命", set("逢遇 累害 命禄 气寿 幸偶 命义 无形 率性 吉验 偶会 骨相 初禀 本性 物势 奇怪".split())),
    ("九虚三增与经典批判", set("书虚 变虚 异虚 感虚 福虚 祸虚 龙虚 雷虚 道虚 语增 儒增 艺增 问孔 非韩 刺孟".split())),
    ("天地日月与人才知识", set("谈天 说日 答佞 程材 量知 谢短 效力 别通 超奇 状留".split())),
    ("灾异感应与礼制应变", set("寒温 谴告 变动 明雩 顺鼓 乱龙 遭虎 商虫".split())),
    ("符瑞治世与宣汉", set("讲瑞 指瑞 是应 治期 自然 感类 齐世 宣汉 恢国 验符 须颂 佚文".split())),
    ("死亡鬼妖与薄葬", set("论死 死伪 纪妖 订鬼 言毒 薄葬".split())),
    ("禁忌卜筮祭祀与术数", set("四讳 间时 讥日 卜筮 辨祟 难岁 诘术 解除 祀义 祭意".split())),
    ("知识论书论与自述", set("实知 知实 定贤 正说 书解 案书 对作 自纪".split())),
]

GROUP_IO = {
    "命禄气禀与性命": ("出生禀气、骨相、时遇与社会遭际", "区分才行、命禄、偶遇和外害并互相反证", "说明寿夭贵贱与德才不保持一一对应"),
    "九虚三增与经典批判": ("经传、俗说及圣贤言行故事", "逐条追问物理可能、文义夸饰和证据一致性", "削除虚构、增饰及权威免检"),
    "天地日月与人才知识": ("可见天象、地理尺度及人才知识差异", "以尺度、经验、职业能力和文本互证", "建立自然说明与人才分类"),
    "灾异感应与礼制应变": ("寒温旱涝雷虎虫等异常与政治行为", "比较自然因果、同类感应和仪式应变", "限制天谴说，同时保留部分气类响应"),
    "符瑞治世与宣汉": ("祥瑞、治乱周期与汉代政治材料", "考订瑞应并把自然/时运与德政分账", "为汉朝合法性和颂述提供论证"),
    "死亡鬼妖与薄葬": ("死亡、鬼怪、妖异和丧葬传说", "以形气、知觉条件和证言矛盾排查", "否定死者有知及厚葬收益"),
    "禁忌卜筮祭祀与术数": ("日辰禁忌、卜筮、祟解与祭祀规则", "检查生成规则是否有稳定因果和反例", "保留礼义或概率工具，削除机械禁忌"),
    "知识论书论与自述": ("知识来源、贤者标准、书籍与作者经历", "分闻见/推论/实效，说明论衡写作方法", "给全书的证据观、文本观和作者定位"),
}

KEYWORDS = ["命", "禄", "星", "天", "气", "鬼", "神", "瑞", "灾", "卜", "筮", "祭", "验", "实", "虚"]
EVIDENCE_CUES = ("故曰", "由此言之", "是故", "夫如是", "验", "实", "虚", "何则")


@dataclass(frozen=True)
class Essay:
    ordinal: int
    volume: str
    title: str
    text: str


def normalize_title(title: str) -> str:
    return title[:-1] if title.endswith("篇") else title


def group_for(title: str) -> str:
    bare = normalize_title(title)
    matches = [name for name, titles in GROUPS if bare in titles]
    if len(matches) != 1:
        raise ValueError(f"unclassified or multiply classified title: {title} -> {matches}")
    return matches[0]


def sentences(text: str) -> list[str]:
    return [item.strip() for item in re.split(r"(?<=[。！？])", re.sub(r"\s+", "", text)) if item.strip()]


def pick_evidence(text: str) -> str:
    candidates = sentences(text)
    for cue in EVIDENCE_CUES:
        for sentence in candidates:
            if cue in sentence and 12 <= len(sentence) <= 140:
                return sentence
    return candidates[0][:140] if candidates else ""


def parse() -> list[Essay]:
    lines = SOURCE.read_text(encoding="utf-8", errors="replace").splitlines()
    heads = [(i, HEADING.match(line)) for i, line in enumerate(lines) if HEADING.match(line)]
    essays = []
    for ordinal, (start, match) in enumerate(heads, 1):
        end = heads[ordinal][0] if ordinal < len(heads) else len(lines)
        body_lines = lines[start + 1 : end]
        expected = f"卷{match.group(1)}·{match.group(2)}"
        while body_lines and not body_lines[0].strip():
            body_lines.pop(0)
        if body_lines and body_lines[0].strip() == expected:
            body_lines.pop(0)
        body = "\n".join(body_lines).strip()
        essays.append(Essay(ordinal, match.group(1), match.group(2), body))
    return essays


def validate(essays: list[Essay]) -> None:
    assert len(essays) == 84, f"expected 84 extant essays, got {len(essays)}"
    assert len({essay.title for essay in essays}) == 84
    assert essays[0].title == "逢遇篇" and essays[-1].title == "自纪篇"
    assert all(essay.text for essay in essays)
    assert essays[0].text.startswith("操行有常贤"), "indented duplicate heading was not removed"
    assert sum(len(titles) for _, titles in GROUPS) == 84
    assert {normalize_title(essay.title) for essay in essays} == set().union(*(titles for _, titles in GROUPS))
    # Canary: a fabricated title must fail rather than silently enter "other".
    try:
        group_for("招致篇")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown-title canary did not fail")


def write_tsv(essays: list[Essay]) -> None:
    with TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow([
            "ordinal", "volume", "title", "group", "chars", "opening", "evidence_sentence",
            "input", "operation", "output", *[f"kw_{keyword}" for keyword in KEYWORDS],
        ])
        for essay in essays:
            group = group_for(essay.title)
            inp, operation, output = GROUP_IO[group]
            compact = re.sub(r"\s+", "", essay.text)
            opening = sentences(compact)[0][:120]
            writer.writerow([
                essay.ordinal, essay.volume, essay.title, group, len(compact), opening,
                pick_evidence(compact), inp, operation, output,
                *[compact.count(keyword) for keyword in KEYWORDS],
            ])


def write_report(essays: list[Essay]) -> None:
    counts = Counter(group_for(essay.title) for essay in essays)
    total_chars = sum(len(re.sub(r"\s+", "", essay.text)) for essay in essays)
    lines = [
        "# 《论衡》完整功能蒸馏（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-29  ",
        "底本：`书籍/论衡_王充/全文.txt`（现代电子转录；正文与平台简介分层）",
        "",
        "## 一、覆盖与版本边界",
        "",
        f"- 正文标题机械提取 **{len(essays)}篇**、30卷、去空白约 **{total_chars:,}字**；首篇《逢遇》、末篇《自纪》。",
        "- 平台简介称原目录85篇、《招致》仅存篇目、实存84篇；但当前电子本的可见目录和正文都没有《招致》标题。故只确认**84篇正文闭合**；85篇旧目录关系属于平台说明，未据影印本独立校定。",
        "- 每篇均进入TSV，字段含篇次、卷次、功能组、字符数、首句、证据句、输入-运算-输出及15个关键词计数。分类必须84/84闭合；未知标题canary必须失败，不能静默塞进“其他”。",
        "",
        "## 二、功能分组",
        "",
        "| 功能组 | 篇数 | 输入 → 运算 → 输出 |",
        "|---|---:|---|",
    ]
    for name, _ in GROUPS:
        inp, operation, output = GROUP_IO[name]
        lines.append(f"| {name} | {counts[name]} | {inp} → {operation} → {output} |")
    lines += [
        "",
        "## 三、主线结论：不是笼统反占星，而是重写因果",
        "",
        "### 1. 命禄与星气：保留出生时的天象气禀模型",
        "",
        "> 《命义》：国命系於众星，列宿吉凶，国有祸福；众星推移，人有盛衰。……天施气而众星布精……贵或秩有高下，富或资有多少，皆星位尊卑小大之所授也。",
        "",
        "这里的功能合同很清楚：**父母施气/出生禀气（输入）→众星布精及星位尊卑（配属机制）→寿夭、贵贱、贫富和盛衰（输出）**。王充把寿命更多归入气之厚薄，把富贵等级明确挂到众星之精。因此他批判天人感应，并不等于删除星命；相反，他把星命从有意志的神命改写为出生时的自然气禀。此项是汉代本土星命观的A类文本事实，但没有年干化曜函数，不能直接充当天干化曜母本。",
        "",
        "### 2. 灾异：否定天的意向通信，保留自然征候",
        "",
        "> 《谴告》：夫天无为，故不言，灾变时至，气自为之。……变自见，色自发，占候之家，因以言也。",
        "",
        "其否定对象是“君失政→天有意制造灾异→向君主发告”的通信链。替代模型是：**气变自然发生→占候者观察并解释**。这削掉道德发送者，却未必削掉征候读取。故《论衡》提供的是“意向性脱耦”，不是“天象信息归零”。",
        "",
        "### 3. 卜筮：去神灵化，但未废除兆数解释",
        "",
        "> 《卜筮》先说蓍龟未必神灵、非天地答问，后又说“夫卜筮非不可用，卜筮之人，占之误也”及“兆数无不然，而吉凶失实者，占不巧工也”。",
        "",
        "其机器被改写为：**龟蓍产生兆数→占者按事项解释→行动判断**；天地神灵不再是返回结果的主体。王充一面以“逢/遇”解释吉凶对应，一面仍给高明占释留位置，内部并非现代概率论，也不是全盘废筮。",
        "",
        "### 4. 择日禁忌：用跨事项反例拆解规则任意性",
        "",
        "> 《讥日》：堪舆历，历上诸神非一……王法举事，以人事之可否，不问日之吉凶。……刚柔以慎内外，不论吉凶以为祸福。",
        "",
        "本组常用同一判别器：若沐浴、裁衣、起宅、祭祀的禁忌真由水火、身体尊卑或动土推出，同类事项也应共享规则；文本逐项展示其不闭合。礼制中的刚日/柔日可作为程序分类保留，但不得偷换成祸福因果。",
        "",
        "### 5. 宗法/政治含义：命定不等于道德正当",
        "",
        "《命禄》反复断开德才与官位财富的必然关系；《初禀》又把王命放到胎中初禀，而不是君主后天修德后由天另发任命。此结构一方面维持等级命定，另一方面拆掉“现实富贵必然证明德行”的论证。它可作为汉代宗法政治与星命张力的早期对照，但**不能跨一千年直接证明宋代因禁令而功能隐藏**；宋代链仍须法律、传播和技法改键的时代证据。",
        "",
        "### 6. 化曜专项负结果",
        "",
        "全文精确检索“化曜/变曜/十干化曜/甲火/乙孛”均为0；“禄命”4处、“众星布精”“星位尊卑”各1处。故本书提供的是**星气→身份事项**的功能祖型和本土思想背景，不提供**年干→十曜角色**的具体函数。",
        "",
        "## 四、逐篇索引（84/84）",
        "",
        "| # | 卷·篇 | 功能组 | 字数 | 开篇论题 |",
        "|---:|---|---|---:|---|",
    ]
    for essay in essays:
        compact = re.sub(r"\s+", "", essay.text)
        opening = sentences(compact)[0][:52].replace("|", "｜")
        lines.append(
            f"| {essay.ordinal} | 卷{essay.volume}·{essay.title} | {group_for(essay.title)} | {len(compact)} | {opening} |"
        )
    lines += [
        "",
        "## 五、使用边界",
        "",
        "1. 本文件是全覆盖路由和功能蒸馏，不是《论衡》版本校勘本；异体、脱字和方括校字照电子本保留。",
        "2. “王充反谶纬/反天人感应”不能当作全书统一答案；命禄气禀、自然无为、符瑞宣汉和卜筮概率必须逐组分别判断。",
        "3. 按跨文明三分法，天、星、气、命等共享词汇当前只归**表面相似/共享词汇**，不是化曜或希腊占星同源证据；传播与同源均未判。",
        "4. 逐篇证据句为机器定位辅助，正式论证必须回到全文上下文。",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    essays = parse()
    validate(essays)
    write_tsv(essays)
    write_report(essays)
    print(f"essays={len(essays)} groups={len(GROUPS)} tsv={TSV} report={REPORT}")
    print("group_counts=" + ",".join(f"{name}:{sum(group_for(e.title) == name for e in essays)}" for name, _ in GROUPS))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
