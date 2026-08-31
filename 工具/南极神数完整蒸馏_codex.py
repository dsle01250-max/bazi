from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "南极神数"
OUT_INDEX = BOOK / "条文索引_20260829_南极神数_codex.tsv"
OUT_KEYS = BOOK / "键覆盖审计_20260829_南极神数_codex.tsv"
OUT_DUP = BOOK / "重复条文审计_20260829_南极神数_codex.tsv"
OUT_REPORT = BOOK / "蒸馏_20260829_南极神数当前电子本_codex.md"

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
JIANCHU = "建除满平定执破危成收开闭"
MANSIONS = "角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"
FILES = [BOOK / f"ch{i:03d}.txt" for i in range(4, 16)]

TOPICS = {
    "birth_time": r"时生|时真|刻定|[一二三四五六七八九十]刻|零[一二三四五六七八九十]分",
    "birth_date": r"生辰|初[一二三四五六七八九十]|谷雨|清明|冬至|夏至|节气",
    "siblings": r"兄弟|弟兄|姐妹|姊妹|手足|排行",
    "parents": r"父亲|母亲|双亲|椿萱|堂前",
    "marriage": r"妻|夫|婚|姻缘|鸳鸯|妻宫|夫主",
    "children": r"子息|儿郎|子女|送终|子媳",
    "career_learning": r"文昌|文曲|学堂|文章|功名|龙虎榜|官职",
    "wealth": r"财|田产|家业|衣禄|富贵",
    "health": r"病|疾|药|伤|疮|眼目|血",
    "annual_fortune": r"流年|今岁|今年|去岁|月将",
    "decadal_luck": r"大运|交运|脱运|[甲乙丙丁戊己庚辛壬癸子丑寅卯辰巳午未申酉戌亥]运",
    "lifespan_death": r"大限|寿元|阳寿|幽冥|黄泉|阴府|命归|升天|无常|阎王",
    "stars_spirits": r"五星|星宿|命宫|文星|灾星|凶星|吉星|罗侯|罗睺|计都|紫气|紫炁|官符|丧门|大耗|小耗",
    "bazi_wuxing": r"八字|四柱|五行|伤官|官煞|枭神|格局",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def is_key(line: str) -> bool:
    s = line.strip()
    return bool(re.fullmatch(rf"[{JIANCHU}][^，。！？：；、\s]{{1,3}}", s))


def parse_records(path: Path, branch: str) -> list[dict[str, object]]:
    lines = read(path).splitlines()
    starts = [i for i, line in enumerate(lines) if is_key(line)]
    rows: list[dict[str, object]] = []
    for n, start in enumerate(starts):
        end = starts[n + 1] if n + 1 < len(starts) else len(lines)
        key = lines[start].strip()
        verse_lines = [x.strip() for x in lines[start + 1 : end] if x.strip()]
        text = "".join(verse_lines)
        topics = [name for name, pattern in TOPICS.items() if re.search(pattern, text)]
        suffix = key[1:]
        normalized_suffix = {"氏": "氐", "翌": "翼"}.get(suffix, suffix)
        rows.append(
            {
                "branch": branch,
                "file": path.name,
                "line": start + 1,
                "record_no": n + 1,
                "key": key,
                "jianchu": key[0],
                "mansion_raw": suffix,
                "mansion_normalized": normalized_suffix,
                "mansion_in_28": "yes" if normalized_suffix in MANSIONS and len(normalized_suffix) == 1 else "no",
                "verse_line_count": len(verse_lines),
                "topics": ";".join(topics) if topics else "unclassified",
                "text": text,
            }
        )
    return rows


def write_tsv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    assert all(path.exists() for path in FILES)
    rows: list[dict[str, object]] = []
    for branch, path in zip(BRANCHES, FILES):
        rows.extend(parse_records(path, branch))

    assert len(rows) > 1000
    assert set(r["branch"] for r in rows) == set(BRANCHES)
    assert all(r["jianchu"] in JIANCHU for r in rows)

    fields = [
        "branch", "file", "line", "record_no", "key", "jianchu", "mansion_raw",
        "mansion_normalized", "mansion_in_28", "verse_line_count", "topics", "text",
    ]
    write_tsv(OUT_INDEX, fields, rows)

    key_rows: list[dict[str, object]] = []
    for branch in BRANCHES:
        subset = [r for r in rows if r["branch"] == branch]
        jc = Counter(str(r["jianchu"]) for r in subset)
        mansions = Counter(str(r["mansion_normalized"]) for r in subset if r["mansion_in_28"] == "yes")
        visible_keys = Counter(str(r["key"]) for r in subset)
        key_rows.append(
            {
                "branch": branch,
                "records": len(subset),
                "distinct_visible_keys": len(visible_keys),
                "colliding_visible_keys": sum(1 for count in visible_keys.values() if count > 1),
                "max_records_per_visible_key": max(visible_keys.values()),
                "jianchu_present": len(jc),
                "jianchu_missing": "".join(x for x in JIANCHU if x not in jc) or "none",
                "mansion_present": len(mansions),
                "mansion_missing": "".join(x for x in MANSIONS if x not in mansions) or "none",
                "valid_28_title_records": sum(mansions.values()),
                "nonstandard_title_records": sum(1 for r in subset if r["mansion_in_28"] == "no"),
            }
        )
    write_tsv(
        OUT_KEYS,
        ["branch", "records", "distinct_visible_keys", "colliding_visible_keys", "max_records_per_visible_key", "jianchu_present", "jianchu_missing", "mansion_present", "mansion_missing", "valid_28_title_records", "nonstandard_title_records"],
        key_rows,
    )

    groups: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        groups[str(row["text"])].append(row)
    duplicate_groups = sorted((g for g in groups.values() if len(g) > 1), key=lambda g: (-len(g), str(g[0]["text"])))
    dup_rows: list[dict[str, object]] = []
    for group_no, group in enumerate(duplicate_groups, 1):
        dup_rows.append(
            {
                "group": group_no,
                "copies": len(group),
                "branches": "".join(sorted({str(r["branch"]) for r in group}, key=BRANCHES.index)),
                "keys": ";".join(f'{r["branch"]}:{r["key"]}' for r in group),
                "text": group[0]["text"],
            }
        )
    write_tsv(OUT_DUP, ["group", "copies", "branches", "keys", "text"], dup_rows)

    topic_counts = Counter()
    for row in rows:
        for topic in str(row["topics"]).split(";"):
            topic_counts[topic] += 1
    jianchu_counts = Counter(str(r["jianchu"]) for r in rows)
    valid_titles = sum(1 for r in rows if r["mansion_in_28"] == "yes")
    nonstandard = len(rows) - valid_titles
    distinct_keys = len({(r["branch"], r["key"]) for r in rows})
    visible_key_counts = Counter((str(r["branch"]), str(r["key"])) for r in rows)
    colliding_keys = sum(1 for count in visible_key_counts.values() if count > 1)
    max_key_multiplicity = max(visible_key_counts.values())
    repeated_records = sum(len(g) for g in duplicate_groups)
    missing_key_cells = 12 * 12 * 28 - distinct_keys
    exact_counts = {
        term: sum(read(path).count(term) for path in FILES)
        for term in ["化曜", "十干化曜", "甲火", "乙孛", "五星", "二十八宿", "建除", "罗侯", "罗睺", "计都", "命宫", "四柱", "八字", "流年", "大限", "□", "■"]
    }

    table = "\n".join(
        f'| {r["branch"]} | {r["records"]} | {r["distinct_visible_keys"]} | {r["colliding_visible_keys"]} | {r["max_records_per_visible_key"]} | {r["jianchu_present"]} | {r["mansion_present"]} | {r["nonstandard_title_records"]} |'
        for r in key_rows
    )
    topic_table = "\n".join(f"| `{k}` | {v} |" for k, v in topic_counts.most_common())
    count_text = "、".join(f"{k} **{v}**" for k, v in exact_counts.items())
    jc_text = "、".join(f"{k}{jianchu_counts[k]}" for k in JIANCHU)

    report = f'''# 《南极神数》当前电子本完整功能蒸馏（Codex）

作者：Codex  
日期：2026-08-29  
底本：`书籍/南极神数/`目录、`ch001—015.txt`；当前仅有现代整理电子文本，无影印、版心、叶码或可校版本。

## 一、版本和覆盖

- 当前16文件全部审计：`ch001`现代平台简介、`ch002`现代编辑说明、`ch003`现代前言，`ch004—015`为子至亥十二部条文。
- 前言自称全书两卷：卷一“钥卷”含十八幅星盘秘图，卷二为十二部条文；**当前仓库只有卷二条文，卷一钥卷完全缺失**。因此当前本不是算法全本，不能从结果条文反推唯一排盘法。
- 张果老作者、唐代成书、“五大神数”分类和预测精度均只见现代简介/前言，缺古本题署、序跋及独立目录学证据，作者年代判C/GAP。
- 编辑说明承认简繁转换、横排重标点、模糊字以`□/■`表示；正文实计`□`{exact_counts['□']}、`■`{exact_counts['■']}，但无原页可回校。

## 二、条文结构机械闭合

脚本以“建除十二辰首字＋1—3字宿名”识别标题，共抽得 **{len(rows)}** 条。每条是标题键加若干韵文断语，而不是推导步骤。

| 部 | 条文 | 不同可见键 | 冲突键 | 单键最多条文 | 建除种数 | 合法28宿种数 | 非标准标题 |
|---|---:|---:|---:|---:|---:|---:|---:|
{table}

全书建除首字计数：{jc_text}。十二建除都出现，但每部不是12×28全表；按`部×建除×宿`理想笛卡尔积应4032格，实际不同可见键只有 **{distinct_keys}**，至少 **{missing_key_cells}** 格无条文。更关键的是，**{colliding_keys}** 个可见键各自挂有多条记录，单键最多 **{max_key_multiplicity}** 条。因此“部＋建除＋宿”既不满射也不单射，不足以选出唯一条文。现代前言的“每部由建除十二辰与二十八星宿组成”只能理解为部分键类型说明，不能误报十二套完整336格表。

标题中 **{valid_titles}/{len(rows)}** 条后缀可规范为单个二十八宿名；其余 **{nonstandard}** 条含OCR异体、错字或非单宿后缀。脚本只做显然的`氏→氐、翌→翼`规范化，原字段永久保留，不静默修订。

## 三、真正保存的功能合同

当前条文层可证的机器是：

`十二支部键＋建除键＋宿键` → `得到多条候选记录桶` → `尚缺的图位/度数/序号选择键` → `唯一韵文` → `出生时刻、六亲、婚姻、排行、运程、流年、疾病、寿限等事项输出`。

前言另声称完整系统应为：

`四柱八字` → `转为五星/十八星图` → `推出大运流年` → `落入部×建除×宿键` → `查询条文`。

但箭头中“八字如何转五星”“十八图怎样定部、建除、宿及同键下具体条文”的卷一算法不在当前材料内。连条文检索后半段也只能定位候选桶，不能唯一出值；排盘和消歧均为GAP。把条文标题直接当完整算法，会把残缺索引误当生成器。

## 四、输出事项谱

| 机器标签 | 命中条数 |
|---|---:|
{topic_table}

同一条可命中多个事项。该谱说明条文主要承担人生命题的固定输出，并不证明断语准确。尤其精确到亲属人数、死亡年龄和疾病的断言没有样本、盲法或误差台账，预测效力不得由文体确定性推得。

## 五、重复与文本生成

- 完全相同断语形成 **{len(duplicate_groups)}** 个重复组，涉及 **{repeated_records}** 条记录；详见重复审计TSV。
- 重复断语可落在不同部、不同建除宿键下，说明“键→唯一语义”并非一一映射；条文库包含模板复用、抄录重复或多键同输出。
- 因卷一缺失，不能判断重复是算法有意合并、传抄增殖还是现代整理重排。重复审计只报告文本事实，不据此猜唯一母表。

## 六、星曜和化曜主线

精确词频：{count_text}。

- 正文反复说“五星神书”，并偶见罗侯计都、命宫等星命词，但没有真实黄经、宫度、历元或星历输入。当前条文中的星曜是输出语言或缺失钥卷的接口痕迹，不能据此称现存卷为real-coupled星盘。
- **化曜、十干化曜、甲火、乙孛均为0**；没有年干→十曜→禄暗福耗等角色表。直接作为天干化曜母本判D。
- 可作功能参考的是“复杂出生输入被压缩为离散地址，再从地址路由事项断语”的工程形式，判B；但具体压缩函数缺失，不能把“隐藏”叙述升级为已经复原。
- 前言“将四柱卦象隐藏在建除十二辰与二十八星宿星图中”是现代编者的功能说明，不是宋代法律下改名的历史证据。宋禁→隐藏→本书的因果链仍为GAP。

## 七、证据判级

| 主张 | 等级 | 边界 |
|---|---|---|
| 当前十二部条文与{len(rows)}条索引覆盖 | A− | 对仓库电子文本可复现，非古本校勘 |
| 条文层是三键候选桶＋缺失选择维的检索库 | A− | 1888条只占686键，冲突键可复算 |
| 完整系统还需缺失的十八星图钥卷 | B+ | 现代前言明说，但钥卷不存 |
| 当前本可复原四柱→五星→条文算法 | D | 核心转换规则缺失 |
| 当前本直接包含十干化曜 | D | 四个精确接口词均为0 |
| 唐张果老原作、宋禁迫使功能隐藏 | C/GAP | 只有现代归属和解释，无传播法律链 |

## 八、复现

```powershell
python 工具/南极神数完整蒸馏_codex.py
```

脚本重写逐条索引、十二部键覆盖、重复条文审计与本报告，并断言十二部齐全、条文数大于1000、每条标题首字属于十二建除。
'''
    OUT_REPORT.write_text(report, encoding="utf-8")
    print({"records": len(rows), "distinct_keys": distinct_keys, "duplicates": len(duplicate_groups), "valid_titles": valid_titles, "topics": dict(topic_counts)})


if __name__ == "__main__":
    main()
