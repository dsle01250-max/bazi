from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "云笈七签"
SOURCE = BOOK / "ch001.txt"
OUT_VOLUMES = BOOK / "卷级索引_20260829_云笈七签_codex.tsv"
OUT_SECTIONS = BOOK / "篇目标记索引_20260829_云笈七签_codex.tsv"
OUT_BEIDOU = BOOK / "北斗九星七元地支审计_20260829_云笈七签_codex.tsv"
OUT_REPORT = BOOK / "蒸馏_20260829_云笈七签当前电子全文_codex.md"

CN = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
VOLUME_RE = re.compile(r"云\s*笈\s*七\s*签\s*·\s*\d+\s*·\s*卷([一二三四五六七八九十百]+)(?:（([上下])）)?\s*([^◎\n]{0,30})")

TOPICS = {
    "cosmology_scripture": r"道德|混元|开辟|劫运|三洞|经教|天尊|老君|灵宝|上清",
    "sun_moon_stars": r"日月|星辰|北斗|南斗|七元|七曜|五星|二十八宿|天枢|天璇|天机|天权|玉衡|开阳|闿阳|摇光",
    "life_fate_register": r"本命|命籍|寿命|延生|延寿|司命|生籍|死籍|禀生|受命",
    "meditation_body": r"存思|内观|守一|魂魄|身神|泥丸|丹田|五脏|九宫",
    "qi_health": r"服气|行气|胎息|导引|按摩|养生|摄生|疗病|绝谷",
    "ritual_precepts": r"斋戒|斋醮|科仪|朝礼|说戒|禁忌|祝|咒|符箓|本命日",
    "alchemy_medicine": r"金丹|内丹|外丹|铅汞|丹砂|方药|服食|药方",
    "talismans_methods": r"符图|符字|真形|秘要|诀法|飞步|步纲|法术",
    "biography_lineage": r"真人|先生|传曰|小传|列仙传|神仙传|洞仙传|感遇传|集仙录",
    "miracle_records": r"灵验|应验|梦|祈雨|救疾|修观|塑像|古钟",
}


def cn_num(s: str) -> int:
    if s == "十":
        return 10
    if "百" in s:
        left, right = s.split("百", 1)
        value = CN.get(left, 1) * 100
        return value + (cn_num(right) if right else 0)
    if "十" in s:
        left, right = s.split("十", 1)
        return CN.get(left, 1) * 10 + CN.get(right, 0)
    return CN[s]


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def cluster(volume: int) -> str:
    ranges = [
        (1, 20, "道教经法与经典"), (21, 25, "天地日月星辰"), (26, 31, "洞天治所与禀生"),
        (32, 36, "杂修摄养"), (37, 41, "斋戒说戒杂法"), (42, 55, "存思秘要魂神"),
        (56, 62, "服气胎息"), (63, 73, "金丹内丹"), (74, 78, "方药服食"),
        (79, 80, "符图"), (81, 83, "庚申三尸"), (84, 86, "尸解"),
        (87, 106, "语论名数与修道论"), (107, 116, "仙真纪传"), (117, 122, "道教灵验记"),
    ]
    return next(name for start, end, name in ranges if start <= volume <= end)


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8-sig")
    matches = list(VOLUME_RE.finditer(text))
    assert matches, "未识别正文卷标"
    starts = [(m, cn_num(m.group(1)), m.group(2) or "") for m in matches]
    # 目录也含“卷”但不带正文页眉“云笈七签 ·页·”，故此处只取正文页眉。
    assert set(v for _, v, _ in starts) == set(range(1, 123))
    assert sum(1 for _, v, _ in starts if v == 113) == 2
    assert len(starts) == 123

    volume_rows: list[dict[str, object]] = []
    section_rows: list[dict[str, object]] = []
    all_topics = Counter()
    for idx, (match, volume, part) in enumerate(starts):
        end = starts[idx + 1][0].start() if idx + 1 < len(starts) else len(text)
        segment = text[match.start() : end]
        topic_counts = {name: len(re.findall(pattern, segment)) for name, pattern in TOPICS.items()}
        all_topics.update(topic_counts)
        marker_count = segment.count("◎")
        submarker_count = segment.count("△")
        header_tail = re.sub(r"\s+", " ", match.group(3)).strip()
        volume_rows.append(
            {
                "volume": volume,
                "part": part or "single",
                "cluster": cluster(volume),
                "header_tail": header_tail,
                "start_char": match.start(),
                "char_count": len(segment),
                "major_markers": marker_count,
                "sub_markers": submarker_count,
                **topic_counts,
            }
        )
        for marker in re.finditer(r"([◎△])\s*([^◎△\n]{1,70})", segment):
            raw = re.sub(r"\s+", " ", marker.group(2)).strip()
            raw = re.split(r"[。！？]", raw, maxsplit=1)[0]
            section_rows.append(
                {
                    "volume": volume,
                    "part": part or "single",
                    "marker": marker.group(1),
                    "offset_in_volume": marker.start(),
                    "title_raw": raw[:100],
                }
            )

    volume_fields = [
        "volume", "part", "cluster", "header_tail", "start_char", "char_count", "major_markers", "sub_markers",
        *TOPICS.keys(),
    ]
    write_tsv(OUT_VOLUMES, volume_fields, volume_rows)
    write_tsv(OUT_SECTIONS, ["volume", "part", "marker", "offset_in_volume", "title_raw"], section_rows)

    physical = ["天枢", "天璇", "天机", "天权", "玉衡", "闿阳", "摇光", "洞明", "隐元"]
    yuan = ["阳明", "阴精", "真人", "玄冥", "丹元", "北极", "天关", "辅", "弼"]
    alternate = ["贪狼", "巨门", "禄存", "文曲", "廉贞", "武曲", "破军", "", ""]
    branches = ["子", "丑亥", "寅戌", "卯酉", "辰申", "巳未", "午", "", ""]
    roles = ["司政主非", "主禄位", "主神仙", "主伐逆", "主命录籍", "主升进", "主天地机运", "主飞仙", "主真仙之官"]
    beidou_rows: list[dict[str, object]] = []
    for ordinal in range(1, 10):
        row = {
            "ordinal": ordinal,
            "physical_star": physical[ordinal - 1],
            "yuan_name": yuan[ordinal - 1],
            "alternate_name": alternate[ordinal - 1] or "not_assigned",
            "birth_branches": branches[ordinal - 1] or "not_assigned",
            "role": roles[ordinal - 1],
            "evidence": "卷24星职" + ("＋卷25生年属星" if ordinal <= 7 else ""),
        }
        beidou_rows.append(row)
    for token in physical + yuan + ["子生人属之", "丑、亥生人属之", "午生人属之"]:
        assert token in text
    # 卷25本身给出七组桥句，不能把双名误判为跨书拼接。
    for token in ["贪狼之讳，阳明之星", "巨门之讳，阴精之星", "禄存真人", "文曲玄冥", "廉贞丹元", "北极之星，破军之讳", "天关之星"]:
        assert token in text
    assert re.search(r"武曲\s*之讳", text)
    write_tsv(
        OUT_BEIDOU,
        ["ordinal", "physical_star", "yuan_name", "alternate_name", "birth_branches", "role", "evidence"],
        beidou_rows,
    )

    body = text[matches[0].start() :]
    exact_terms = [
        "化曜", "十干化曜", "甲火", "乙孛", "贪狼", "巨门", "禄存", "文曲", "廉贞", "武曲", "破军",
        "北斗", "南斗", "本命", "七元", "七曜", "五星", "二十八宿", "宿度", "罗睺", "计都", "月孛", "紫炁",
    ]
    exact_counts = {term: body.count(term) for term in exact_terms}
    cluster_counts = Counter(row["cluster"] for row in volume_rows)
    cluster_chars = Counter()
    for row in volume_rows:
        cluster_chars[str(row["cluster"])] += int(row["char_count"])
    cluster_table = "\n".join(
        f"| {name} | {cluster_counts[name]} | {cluster_chars[name]} |"
        for name in dict.fromkeys(str(row["cluster"]) for row in volume_rows)
    )
    topic_table = "\n".join(f"| `{name}` | {all_topics[name]} |" for name in TOPICS)
    count_text = "、".join(f"{term} **{count}**" for term, count in exact_counts.items())
    beidou_table = "\n".join(
        f'| {r["ordinal"]} | {r["physical_star"]} | {r["yuan_name"]} | {r["alternate_name"]} | {r["birth_branches"]} | {r["role"]} |'
        for r in beidou_rows
    )
    body_q = body.count("?")
    body_replacement = body.count("�")
    report = f'''# 《云笈七签》当前电子全文完整功能蒸馏（Codex）

作者：Codex  
日期：2026-08-29  
底本：`书籍/云笈七签/ch001.txt`，网络TXT整理本；无四库/道藏影印、页码校勘或版本谱。

## 一、覆盖与文本质量

- 当前目录加单一全文文件全部审计。脚本以正文页眉`云笈七签·页·卷X`重建 **1—122卷全号**；卷113分上、下，故为 **123个物理卷段**。
- 正文卷段合计{len(body)}字符，抽得`◎/△`篇目标记 **{len(section_rows)}** 条；它们是电子标记索引，不等同原刻目录层级。
- 文件首含网站广告、整段OCR目录和`Page`分页残留；正文仍有问号{body_q}个、替代字符{body_replacement}个及拆字/OCR异形。当前本可作全文定位与结构蒸馏，不可作逐字校本。
- 题署为宋张君房，但当前电子文件本身不能独立验证1029年编纂、版本祖本和每条引书异文；历史引用须回到可靠点校或影印。

## 二、全书功能簇

| 功能簇 | 物理卷段 | 字符数 |
|---|---:|---:|
{cluster_table}

全书不是单一“占星书”，而是道教类书：经典谱系、宇宙神格、存思服气、斋戒科仪、丹药方术、仙真传记和灵验故事各自有不同证据性质。星辰材料主要集中卷23—25及本命/科仪散段，不能代表全书全部运行逻辑。

## 三、北斗九星与生年地支机器

卷24给物理北斗星→七元神名→职司，卷25给前七元→出生地支。合并的是同书相邻两卷的两个明示表：

| 序 | 北斗星 | 七元名 | 别名 | 生年支 | 职司 |
|---:|---|---|---|---|---|
{beidou_table}

前七星地支折叠为`子 / 丑亥 / 寅戌 / 卯酉 / 辰申 / 巳未 / 午`，即子午单列、其余按轴对称成对。功能合同是：

`出生年支` → `本命七元星君` → `本命日/本命方、饮食醮物与朝礼对象` → `延生、除灾、命籍等宗教输出`。

这是`calendar-schematic`的神格路由：输入为生年地支，不读取出生时北斗或七曜真实位置。七元星君仍是宗教主体与科仪对象，不应简化成纯数学标签。

## 四、卷25内部的“贪巨禄文廉武破”双名桥

当前正文精确计数：贪狼{exact_counts['贪狼']}、巨门{exact_counts['巨门']}、禄存{exact_counts['禄存']}、文曲{exact_counts['文曲']}、廉贞{exact_counts['廉贞']}、武曲{exact_counts['武曲']}、破军{exact_counts['破军']}。

卷25同一段先列“七元真君，阳明阴精，真人玄冥，丹元北极，天关之灵”，继而给“贪狼巨门……禄存文曲……廉贞武曲……破军辅弼”，随后明确写“贪狼之讳，阳明之星；巨门之讳，阴精之星；禄存真人，文曲玄冥；廉贞丹元，武曲之讳；北极之星，破军之讳；天关之星”。因此当前本**能够在书内逐位连接**：

`贪狼→阳明 / 巨门→阴精 / 禄存→真人 / 文曲→玄冥 / 廉贞→丹元 / 武曲→北极 / 破军→天关`。

这撤回“七名为0、只能跨书拼表”的旧判断。证据强度仍限于当前网络TXT的卷25文本；正式历史引证需要可靠点校本或影印复核。双名桥证明的是北斗本命科仪内部的同星异名，不自动推出十干化曜。

## 五、南斗、命籍与生死功能

- 全文北斗{exact_counts['北斗']}、南斗{exact_counts['南斗']}、本命{exact_counts['本命']}。北斗职司包括命录籍、升进、天地机运；南斗在灵验和醮法中承担延生/司命功能。
- 这里的“主死/主生、削死籍/上生籍”属于宗教行政模型：人的寿命被表达为天曹簿籍，可通过斋醮、持戒、功德和本命礼仪申请变更。
- 这与命理预测“从出生参数计算寿限”不是同一操作。前者是祭仪干预和救度，后者是推算；共享命、寿、星词不能抹掉动作差异。

## 六、日月五星的功能层级

- 卷23—25包含日月星辰、二十八宿、北斗九星、飞步、奔辰和五星存思等材料。其主要操作是服日月芒、存思星神、步斗、卧斗、招辰，不是计算黄经的星历。
- “真实日月星辰作为可见对象”与“科仪中按神名/方位存思”同时存在，故应分`observed celestial referent`与`ritualized operation`两层；不能因对象真实就把科仪功效视为天文可验证。
- 当前文本宿度{exact_counts['宿度']}处，但未形成可复算历元/行星位置表；本轮不将其升为七政四余星历输入。

## 七、化曜主线

正文精确词频：{count_text}。

- 化曜、十干化曜、甲火、乙孛均0，没有年干→七政四余→禄暗福耗角色表；本书直接作为化曜母本判D。
- 可证的功能相似是`出生时间键→本命星神→宗教职司/科仪角色`，与“时间键→曜→事项角色”同属上位键控指派功能族，判B。
- 但被指派对象、输入键和输出动作不同：本书是年支→北斗七元→醮祭延生，化曜是年干→真曜载体→命理事项角色。当前没有逐位转换表或传播桥，三分法只能列“表面相似/待判”，不报直接同源。
- 宋代法律与隐藏化：本书恰是宋代官方类书式保存宗教技术的见证，但它本身不能证明占星技法因禁被改名。要成立仍需禁令对象、改写前后文本和技术同构三环；当前为GAP。

## 八、主题矩阵

| 主题 | 词项命中总数 |
|---|---:|
{topic_table}

这些是检索导航，不是统计显著性或思想权重测量；大卷长短和同文引录会影响计数。

## 九、证据等级

| 主张 | 等级 | 边界 |
|---|---|---|
| 当前电子本卷1—122、物理卷段123闭合 | A− | 对仓库文本可复现，非版本校勘 |
| 天枢—阳明九星职司及七元→生年支折叠 | A− | 卷24/25原文表可定位 |
| 年支本命星君是科仪角色路由 | B+ | 输入、对象、动作、输出均明示 |
| 《云笈七签》卷25明载阳明=贪狼等七组双名 | A− | 当前网络TXT有连续桥句，待可靠版本复核 |
| 本书直接包含十干化曜 | D | 四个核心接口为0 |
| 本命七元就是化曜或因宋禁改名 | GAP | 输入键、载体、输出不同且无传播/法律桥 |

## 十、复现

```powershell
python 工具/云笈七签完整蒸馏_codex.py
```

脚本重写123卷段索引、篇目标记、北斗九星七元地支表和本报告，并断言卷号1—122无缺、卷113上下双段、北斗九星、七元地支与七组双名桥关键原句存在。
'''
    OUT_REPORT.write_text(report, encoding="utf-8")
    print({"physical_segments": len(volume_rows), "section_markers": len(section_rows), "body_chars": len(body), "exact_counts": exact_counts})


if __name__ == "__main__":
    main()
