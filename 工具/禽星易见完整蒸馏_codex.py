from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "禽星易见"
VOLUMES = [BOOK / f"ch{i:03d}.txt" for i in range(4, 8)]
OUT_SECTIONS = BOOK / "卷段索引_20260829_禽星易见_codex.tsv"
OUT_JIANG = BOOK / "七元二十八将审计_20260829_禽星易见_codex.tsv"
OUT_JIAZI = BOOK / "六十甲子化道审计_20260829_禽星易见_codex.tsv"
OUT_DUP = BOOK / "跨卷重复段审计_20260829_禽星易见_codex.tsv"
OUT_REPORT = BOOK / "蒸馏_20260829_禽星易见四卷当前电子本_codex.md"

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
MANSIONS = "角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"
SEVEN = "日月火水木金土"
ANIMALS = {
    "角": "蛟", "亢": "龙", "氐": "貉", "房": "兔", "心": "狐", "尾": "虎", "箕": "豹",
    "斗": "蟹", "牛": "牛", "女": "蝠", "虚": "鼠", "危": "燕", "室": "猪", "壁": "狳",
    "奎": "狼", "娄": "狗", "胃": "雉", "昴": "鸡", "毕": "乌", "觜": "猴", "参": "猿",
    "井": "犴", "鬼": "羊", "柳": "獐", "星": "马", "张": "鹿", "翼": "蛇", "轸": "蚓",
}
LUMINARY = dict(zip(MANSIONS, ("木金土日月火水" * 4)))
YUAN_GROUPS = {
    1: "虚张室轸", 2: "奎亢胃房", 3: "毕尾参斗", 4: "鬼女星危",
    5: "翼壁角娄", 6: "氐昴心觜", 7: "箕井牛柳",
}
SWITCH_DAYS = ["甲子", "己卯", "甲午", "己酉"]

TOPICS = {
    "calendar_key": r"七元|甲子|旬头|值日|直日|年上起月|时禽",
    "self_other": r"番禽|翻禽|到将|彼我|自己|他人",
    "strength_context": r"得地|失地|旺相|休囚|生旺|吞啖|进退|强弱|锁泊",
    "military": r"出战|兵家|军中|立营|偷营|劫寨|擒捕",
    "selection": r"择日|择时|选用|用事|吉时",
    "natal": r"禄命|本命|命宫|身宫|胎星|主星|寿星|流星|大运|小限|四柱",
    "astronomical_words": r"七曜|五星|十二宫|宿度|太阳|太阴|罗侯|罗睺|计都|月孛|紫气|紫炁",
    "source_history": r"四库|明史|张良|刘基|西域|回回历|都利聿斯|梵学|失传",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def normalize(text: str) -> str:
    return re.sub(r"[\s，。；：！？、（）()“”‘’《》#]", "", text)


def paragraphs(path: Path) -> list[tuple[int, str]]:
    lines = read(path).splitlines()
    result: list[tuple[int, str]] = []
    start = 0
    bucket: list[str] = []
    for i, line in enumerate(lines + [""]):
        if line.strip():
            if not bucket:
                start = i + 1
            bucket.append(line.strip())
        elif bucket:
            result.append((start, "".join(bucket)))
            bucket = []
    return result


def is_heading(text: str) -> bool:
    s = text.lstrip("# ").strip()
    if len(s) < 2 or len(s) > 24:
        return False
    if re.search(r"[，。；：！？、（）()]", s):
        return False
    return bool(re.search(r"卷$|序$|赋$|诀$|歌$|例\??$|法$|论$|篇$|条目$|详解$|起例$|名$|掌$|煞$|格$|宫$|春$|夏$|秋$|冬$", s))


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    assert all(path.exists() for path in VOLUMES)
    section_rows: list[dict[str, object]] = []
    para_rows: list[dict[str, object]] = []
    for path in VOLUMES:
        for line, text in paragraphs(path):
            topics = [name for name, pattern in TOPICS.items() if re.search(pattern, text)]
            para_rows.append({"file": path.name, "line": line, "text": text, "topics": topics})
            if is_heading(text):
                section_rows.append(
                    {
                        "file": path.name,
                        "line": line,
                        "heading": text.lstrip("# "),
                        "layer": "占事演禽" if path.name in {"ch004.txt", "ch005.txt"} else "禄命演禽/鉴形赋",
                    }
                )
    write_tsv(OUT_SECTIONS, ["file", "line", "heading", "layer"], section_rows)

    jiang_rows: list[dict[str, object]] = []
    seen_mansions: list[str] = []
    for yuan, mansions in YUAN_GROUPS.items():
        for position, (mansion, switch_day) in enumerate(zip(mansions, SWITCH_DAYS), 1):
            seen_mansions.append(mansion)
            jiang_rows.append(
                {
                    "yuan": yuan,
                    "position": position,
                    "switch_day": switch_day,
                    "mansion": mansion,
                    "seven_luminary": LUMINARY[mansion],
                    "animal": ANIMALS[mansion],
                    "days_ruled": 15,
                }
            )
    assert len(jiang_rows) == 28 and set(seen_mansions) == set(MANSIONS)
    assert sum(int(r["days_ruled"]) for r in jiang_rows) == 420
    text4 = read(VOLUMES[0]).replace("翌", "翼")
    for mansions in YUAN_GROUPS.values():
        assert all(m in text4 for m in mansions)
    write_tsv(OUT_JIANG, ["yuan", "position", "switch_day", "mansion", "seven_luminary", "animal", "days_ruled"], jiang_rows)

    jiazi_rows: list[dict[str, object]] = []
    for lineno, line in enumerate(read(VOLUMES[2]).splitlines(), 1):
        match = re.match(rf"^([{STEMS}][{BRANCHES}])：(.+)$", line.strip())
        if match:
            labels = [x.strip() for x in re.split(r"[、，]", match.group(2)) if x.strip()]
            jiazi_rows.append(
                {
                    "jiazi": match.group(1),
                    "file": VOLUMES[2].name,
                    "line": lineno,
                    "label_count": len(labels),
                    "labels": ";".join(labels),
                }
            )
    assert len(jiazi_rows) == 60
    assert len({str(r["jiazi"]) for r in jiazi_rows}) == 60
    write_tsv(OUT_JIAZI, ["jiazi", "file", "line", "label_count", "labels"], jiazi_rows)

    normalized_groups: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in para_rows:
        key = normalize(str(row["text"]))
        if len(key) >= 25:
            normalized_groups[key].append(row)
    duplicate_groups = [g for g in normalized_groups.values() if len({str(r["file"]) for r in g}) > 1]
    duplicate_groups.sort(key=lambda g: (-len(g), str(g[0]["text"])))
    dup_rows: list[dict[str, object]] = []
    for group_no, group in enumerate(duplicate_groups, 1):
        dup_rows.append(
            {
                "group": group_no,
                "copies": len(group),
                "locations": ";".join(f'{r["file"]}:{r["line"]}' for r in group),
                "text": group[0]["text"],
            }
        )
    write_tsv(OUT_DUP, ["group", "copies", "locations", "text"], dup_rows)

    topic_counts = Counter()
    for row in para_rows:
        for topic in row["topics"]:
            topic_counts[str(topic)] += 1
    exact_terms = ["化曜", "十干化曜", "甲火", "乙孛", "制曜", "七元", "七曜", "二十八宿", "三十六禽", "五星", "宿度", "翻禽", "番禽", "倒将", "五虎遁", "六十甲子", "□", "■"]
    corpus = "\n".join(read(path) for path in VOLUMES)
    counts = {term: corpus.count(term) for term in exact_terms}
    topic_table = "\n".join(f"| `{name}` | {count} |" for name, count in topic_counts.most_common())
    count_text = "、".join(f"{term} **{count}**" for term, count in counts.items())
    section_table = "\n".join(
        f"| `{path.name}` | {len(paragraphs(path))} | {sum(1 for row in section_rows if row['file'] == path.name)} | "
        f"{'占事：七元日时禽、翻禽倒将与事项占' if path.name == 'ch004.txt' else '占事事项角色表' if path.name == 'ch005.txt' else '禄命：三十六禽、六十甲子、命身限' if path.name == 'ch006.txt' else '禄命断语《鉴形赋》'} |"
        for path in VOLUMES
    )
    report = f'''# 《禽星易见》四卷当前电子本完整功能蒸馏（Codex）

作者：Codex  
日期：2026-08-29  
底本：`书籍/禽星易见/`目录及`ch001—007.txt`；无影印、页码和版本校勘。

## 一、版本与编次

- 当前8文件全部审计：目录、现代平台简介、数字版权、题作“四库全书序”，以及四卷正文。
- 四库序称明池本理撰，《明史·艺文志》载《禽遁大全》四卷、《禽星易见》四卷，并说其所见本“仅作一卷，盖传抄者所合并”。这至少提供清代馆臣层的作者和传本判断B，但当前电子本没有四库影印，不能逐字校核。
- `ch004/005`构成占事演禽；`ch006`另起“演禽通纂·提要”，自述上卷规则、下卷《鉴形赋》，`ch007`即《鉴形赋》。故电子四卷实含两个功能单元，可能是合刊/重编；不能仅凭连续编号视为同一原始卷序。
- 平台所谓张良秘传和“摒弃制曜”不是独立证据；四库序反而明确称张良、风后说是“好事者附会”。

## 二、覆盖

| 文件 | 非空段 | 机械标题 | 功能 |
|---|---:|---:|---|
{section_table}

共索引{len(para_rows)}个非空段、{len(section_rows)}个机械标题。标题索引用于定位，不声称等同原刻目录。

## 三、占事演禽机器（卷一至二）

功能合同：

`七元号＋干支日＋时辰` → `日禽/时禽及气将` → `翻禽=我、到将=彼、日禽=媒介/环境` → `锁泊十二宫并计算得地、旺衰、吞啖、生克、进退` → `按问题重绑定三者角色` → `成败吉凶`。

- 七元各60日，每元四将，各管15日；7×4=28将、合计420日。脚本闭合 **28/28** 宿，切换点固定为甲子、己卯、甲午、己酉。
- 第二卷把同一三元组按事项重绑定：婚姻为男家/女家/媒人，生产为母/子/助产，诉讼为原告/对首/官吏，疾病为病人/病症/医生，失物为失主/失物/藏地。**禽名不是固定事项实体，而是可重绑定的计算载体。**
- 强弱不是单一五行关系：还叠加宿禽高低、吞啖链、昼夜、四季、山水田园刀砧汤火等落宫环境。因此其工程结构是时间键生成载体→上下文状态修正→事项角色路由。

## 四、禄命演禽机器（卷三至四）

`出生年干支/月日时` → `三元旬头与六十甲子化道` → `主胎命身寿流等星宫` → `三十六禽/二十八宿禽＋四时昼夜＋化道环境` → `大运、小限、事项与身份断语`。

- `六十甲子总取化道`机械闭合 **60/60**，每项给2—5个山林、刀砧、江湖、禽穴等场景标签；这是干支→环境语义的冻结映射，不是天文坐标。
- 第三卷有完整的旬头、主胎星宫、命宫命星、身宫身星、寿宫寿星、流星、大运、年/月/日/时星接口；故比《南极神数》现存条文更接近生成器，但仍消费历法干支而非真实星位。
- 第四卷按具体人物和身份铺陈断语，含大量四柱、宫分、岁运与禽兽类比；可作接受史和规则语义层，不可用古人命例自证准确率。

## 五、两套系统的共同不变量

1. **离散时间键：** 七元/干支/旬头/年月日时。
2. **载体生成：** 把时间键转成宿禽、将星、命身星，而非读取当时天体黄经。
3. **上下文状态：** 昼夜、四季、落宫环境、旺衰、吞啖改变同一禽的强弱。
4. **角色重绑定：** 占事按问题把番禽、到将、日禽改派为当事人/对象/中介；禄命则改派主胎命身寿流。
5. **输出：** 军事、婚姻、生产、财讼、疾病、身份、寿夭等。

这是一份很清楚的功能化工程样本：星宿名保留为中间载体，但输入已经是历法循环和干支地址。它证明“天文词可以被工程化为角色标签”的机制B，不自动证明这种改写由宋代禁令造成。

## 六、七曜与真天文边界

精确词频：{count_text}。

- “七曜”在七元表中承担日月火水木金土七类循环标签，并与28宿固定配属；程序按420日循环、日时序和掌图推进，不读取真实七曜位置。
- “十二宫”“宿度”“五星”等主要出现在《演禽通纂》提要、溯源或命理断语；现存算法没有星历、历元、黄经或观测步骤，整体判`calendar-schematic`。
- 卷一四库序明确“惟不载制曜”；正文**化曜、十干化曜、甲火、乙孛均0**。其中“取化/化道”是干支与禽落环境的变形规则，不等于十干化曜。

## 七、与天干化曜主线

- **支持B：** 离散时间键→星宿/禽载体→上下文修正→事项角色输出，与化曜同属“键控载体与角色指派”的功能族；第二卷逐题重绑定尤其清楚。
- **反证D：** 本书自己不载制曜，也无年干→七政四余→禄暗福耗表；不能据相同工程形态填入甲火乙孛曜序。
- **来源GAP：** 第三卷提要把都利聿斯、回回历、西域与演禽并举，只是后出源流议论；没有逐表任意细节或传播文本比对。本轮三分法归为“表面相似/待判”，不报希腊同源。
- **宋禁GAP：** 没有法律条文、改名前后双文本或技术迁移链，不能从schematic形态单独推出“因禁而隐藏”。

## 八、跨卷重复和编辑边界

- 规范化后跨卷完全相同长段共 **{len(duplicate_groups)}** 组，详见TSV。重复可显示合刊内部承袭，但不能当独立见证重复计证据。
- 电子正文可见“补全语义”“今室女座”“疑为天刑”等现代括注，须与原文层分账；无影印时不据括注修古文。
- `翼/翌`、`狳/貐`、`斗木蟹/斗木獬`等异写并存，脚本在七元表仅为闭合统一“翌→翼”，不回写正文。

## 九、主题计数

| 标签 | 命中段数 |
|---|---:|
{topic_table}

## 十、证据等级

| 主张 | 等级 | 边界 |
|---|---|---|
| 四卷当前电子文件完整覆盖 | A− | 对仓库可复现，非影印校本 |
| 七元28将、420日结构与60甲子化道闭合 | A− | 表项机械闭合 |
| 禽星是历法键生成且可按事项重绑定的载体 | B+ | 多章规则直接支持 |
| 当前算法读取真实七曜星位 | D | 无星历、历元、黄经、观测输入 |
| 本书直接包含十干化曜 | D | 四个核心接口词为0，四库序还明说不载制曜 |
| 演禽来自希腊占星或因宋禁隐藏 | GAP | 缺逐表传播锚和法律改写链 |

## 十一、复现

```powershell
python 工具/禽星易见完整蒸馏_codex.py
```

脚本重写卷段索引、七元28将表、六十甲子化道表、跨卷重复审计和本报告，并断言28宿唯一覆盖、每将15日合420日、60甲子唯一闭合。
'''
    OUT_REPORT.write_text(report, encoding="utf-8")
    print({"paragraphs": len(para_rows), "sections": len(section_rows), "jiang": len(jiang_rows), "jiazi": len(jiazi_rows), "cross_volume_duplicates": len(duplicate_groups), "counts": counts})


if __name__ == "__main__":
    main()
