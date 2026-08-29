from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "先秦汉原典"
OUT_FILES = BOOK / "文件身份索引_20260829_先秦汉原典合辑_codex.tsv"
OUT_UNITS = BOOK / "单元索引_20260829_先秦汉原典合辑_codex.tsv"
OUT_REPORT = BOOK / "蒸馏_20260829_先秦汉原典专题合辑_codex.md"

TOPICS = {
    "calendar_astronomy": r"历|岁|月|日|闰|朔|晦|冬至|夏至|星|宿|北斗|斗柄|七政|五星|天文",
    "wuxing_yinyang": r"五行|阴阳|木德|火德|土德|金德|水德|相生|相胜",
    "ritual_government": r"礼|官|王|帝|政|祭|祀|封禅|宗法|嫡|太子",
    "fate_divination": r"命|卜|筮|占|龟|蓍|吉|凶|灾|异",
    "agriculture_phenology": r"农|田|稼|物候|雁|鸟|草|木|虫|风|雨|霜|雪",
}

IDENTITY = {
    "白虎通义.txt": ("current_full_text", "汉代经学问答电子本；含现代平台包装，无版本影印"),
    "尔雅释天第八_岁阳岁阴月阳月名+西陆昴大火大辰十二次.txt": ("explicit_excerpt", "《尔雅·释天》第八主题节录，含Claude-A入库说明"),
    "管子·五行第四十一.txt": ("explicit_excerpt", "《管子·五行》第四十一全文式节录，含现代研究说明"),
    "归藏.txt": ("modern_compilation", "平台混编：归藏辑佚、连山、古三坟、易经等并置，不能整体当秦简《归藏》"),
    "鹖冠子.txt": ("current_full_text", "三卷十九篇电子本，含现代平台包装"),
    "尚书·洪范.txt": ("explicit_excerpt", "《尚书·洪范》核心节录，含现代分节与研究说明"),
    "史记_经典全集.txt": ("current_full_text", "130卷电子本，含平台简介、目录和重复正文标题，无权威底本信息"),
    "史记·封禅书_五德终始节录.txt": ("explicit_excerpt", "《史记·封禅书》五德终始/七政主题节录，非全篇"),
    "史记历书第四_太初改历诏+历术甲子篇+绝地天通+三正.txt": ("explicit_excerpt", "《史记·历书》主题节录，非全篇"),
    "通占大象历星经.txt": ("duplicate_mirror", "与独立目录《通占大象历星经》同一电子文本包装，24章已有逐章蒸馏"),
    "夏小正.txt": ("current_full_text", "十二月物候历电子本，含现代平台长简介"),
    "周礼.txt": ("current_full_text", "六官电子本，含现代平台简介、目录和重复正文标题"),
}


CN = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "○": 0, "零": 0}


def cn_num(value: str) -> int:
    value = value.replace("○", "零")
    if value == "十":
        return 10
    if "百" in value:
        left, right = value.split("百", 1)
        return CN.get(left, 1) * 100 + (cn_num(right) if right else 0)
    if "十" in value:
        left, right = value.split("十", 1)
        return CN.get(left, 1) * 10 + CN.get(right, 0)
    if len(value) > 1:
        return int("".join(str(CN[c]) for c in value))
    return CN[value]


def write_tsv(path: Path, fields: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def last_unique_matches(text: str, pattern: re.Pattern[str], key_fn) -> list[tuple[re.Match[str], object]]:
    chosen = {}
    for match in pattern.finditer(text):
        chosen[key_fn(match)] = match
    return sorted(((match, key) for key, match in chosen.items()), key=lambda pair: pair[0].start())


def topic_counts(segment: str) -> dict[str, int]:
    return {name: len(re.findall(pattern, segment)) for name, pattern in TOPICS.items()}


def add_units(rows: list[dict[str, object]], filename: str, text: str, matches, layer: str) -> None:
    for idx, (match, key) in enumerate(matches):
        end = matches[idx + 1][0].start() if idx + 1 < len(matches) else len(text)
        segment = text[match.start():end]
        title = re.sub(r"\s+", " ", match.group(0)).strip()
        rows.append({
            "file": filename,
            "unit_key": key,
            "title": title[:100],
            "layer": layer,
            "start_char": match.start(),
            "char_count": len(segment),
            **topic_counts(segment),
        })


def main() -> None:
    files = sorted(BOOK.glob("*.txt"), key=lambda p: p.name)
    assert {p.name for p in files} == set(IDENTITY), "目录文件集合发生变化，须重新判身份"
    texts = {p.name: p.read_text(encoding="utf-8-sig") for p in files}

    file_rows = []
    for path in files:
        text = texts[path.name]
        kind, note = IDENTITY[path.name]
        file_rows.append({
            "file": path.name,
            "identity": kind,
            "chars": len(text),
            "lines": text.count("\n") + 1,
            "question_marks": text.count("?"),
            "replacement_chars": text.count("�"),
            "化曜": text.count("化曜"),
            "十干化曜": text.count("十干化曜"),
            "甲火": text.count("甲火"),
            "乙孛": text.count("乙孛"),
            "note": note,
        })
    write_tsv(OUT_FILES, list(file_rows[0]), file_rows)

    unit_rows: list[dict[str, object]] = []
    shiji = texts["史记_经典全集.txt"]
    shiji_re = re.compile(r"^史记卷([一二三四五六七八九十百○零]+)·([^\n]+)$", re.M)
    shiji_matches = last_unique_matches(shiji, shiji_re, lambda m: cn_num(m.group(1)))
    assert [key for _, key in shiji_matches] == list(range(1, 131))
    add_units(unit_rows, "史记_经典全集.txt", shiji, shiji_matches, "current_full_text")

    zhouli = texts["周礼.txt"]
    zhouli_titles = ["天官冢宰第一", "地官司徒第二", "春官宗伯第三", "夏官司马第四", "秋官司寇第五", "冬官考工记第六"]
    zhouli_re = re.compile(r"^(" + "|".join(zhouli_titles) + r")$", re.M)
    zhouli_matches = last_unique_matches(zhouli, zhouli_re, lambda m: zhouli_titles.index(m.group(1)) + 1)
    assert len(zhouli_matches) == 6
    add_units(unit_rows, "周礼.txt", zhouli, zhouli_matches, "current_full_text")

    heguan = texts["鹖冠子.txt"]
    heguan_titles = ["博选", "着希", "夜行", "天则", "环流", "道端", "近迭", "度万", "王鈇", "泰鸿", "泰录", "世兵", "备知", "兵政", "学问", "世贤", "天权", "能天", "武灵王"]
    heguan_re = re.compile(r"^(" + "|".join(heguan_titles) + r")第([一二三四五六七八九十]+)$", re.M)
    heguan_matches = last_unique_matches(heguan, heguan_re, lambda m: cn_num(m.group(2)))
    assert [key for _, key in heguan_matches] == list(range(1, 20))
    add_units(unit_rows, "鹖冠子.txt", heguan, heguan_matches, "current_full_text")

    xia = texts["夏小正.txt"]
    month_re = re.compile(r"^夏小正:\s*(正|二|三|四|五|六|七|八|九|十|十一|十二)月：", re.M)
    month_map = {"正": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10, "十一": 11, "十二": 12}
    xia_matches = [(m, month_map[m.group(1)]) for m in month_re.finditer(xia)]
    assert [key for _, key in xia_matches] == list(range(1, 13))
    add_units(unit_rows, "夏小正.txt", xia, xia_matches, "current_full_text")

    baihu = texts["白虎通义.txt"]
    baihu_re = re.compile(r"^\s*○([^\n]+)$", re.M)
    baihu_matches = [(m, idx) for idx, m in enumerate(baihu_re.finditer(baihu), 1)]
    assert len(baihu_matches) >= 35
    add_units(unit_rows, "白虎通义.txt", baihu, baihu_matches, "current_full_text")

    guicang = texts["归藏.txt"]
    guicang_re = re.compile(r"^([^\n【]{1,12})【卦([一二三四五六七八九十]+)】$", re.M)
    guicang_matches = last_unique_matches(guicang, guicang_re, lambda m: cn_num(m.group(2)))
    # 目录及正文标题重复；取每个卦号最后一次正文标题。当前缺乾一、恒三十二。
    assert [key for _, key in guicang_matches] == [n for n in range(1, 65) if n not in {1, 32}]
    add_units(unit_rows, "归藏.txt", guicang, guicang_matches, "modern_compilation")

    for filename in [
        "尔雅释天第八_岁阳岁阴月阳月名+西陆昴大火大辰十二次.txt",
        "管子·五行第四十一.txt", "尚书·洪范.txt",
        "史记·封禅书_五德终始节录.txt",
        "史记历书第四_太初改历诏+历术甲子篇+绝地天通+三正.txt",
        "通占大象历星经.txt",
    ]:
        text = texts[filename]
        fake = re.match(r"", text)
        assert fake is not None
        add_units(unit_rows, filename, text, [(fake, "whole_file")], IDENTITY[filename][0])

    write_tsv(OUT_UNITS, list(unit_rows[0]), unit_rows)

    identities = Counter(row["identity"] for row in file_rows)
    exact = Counter()
    for text in texts.values():
        for term in ["化曜", "十干化曜", "甲火", "乙孛", "北斗", "七政", "五星", "二十八宿", "太岁", "月建", "岁阳", "岁阴", "月阳", "五行"]:
            exact[term] += text.count(term)
    report = f'''# 《先秦汉原典》专题合辑完整功能蒸馏（Codex）

作者：Codex  
日期：2026-08-29  
范围：`书籍/先秦汉原典/`现存12个TXT；这是现代研究合辑，不是一部古书。

## 一、覆盖与身份

- 12/12文件全部登记：当前完整电子本{identities['current_full_text']}、明确节录{identities['explicit_excerpt']}、现代混编{identities['modern_compilation']}、重复镜像{identities['duplicate_mirror']}。
- 机械重建《史记》130/130卷、《周礼》六官6/6、《鹖冠子》19/19篇、《夏小正》12/12月；《白虎通义》按`○`篇目标记索引；《归藏》混编本去除目录/正文重复后有62个带卦号单元，缺乾一与恒三十二，不把平台包装宣称当版本事实。
- 全部电子文本无可靠影印页码和版本谱；“当前完整”只指仓库文件内部结构，不等于传世校本或先秦原貌。
- 《通占大象历星经.txt》是独立目录24章电子文本的合并镜像，已有逐章蒸馏，本合辑不把它计作第二独立见证。

## 二、逐文件功能合同

| 文件 | 输入 | 操作/编码 | 输出 | 边界 |
|---|---|---|---|---|
| 《史记》 | 年月日、天象、制度与历史事件 | 本纪/表/书/世家/列传编排；历书推步、天官分野、封禅五德解释 | 历史次序、国家制度、灾异政治意义 | 130卷电子本；版本未校 |
| 《周礼》 | 王国空间、官职、时令、祭祀和观象事务 | 六官分署；冯相保章观岁星日月星辰、辨四时邦国分野 | 礼制行政与国家观象职责 | 官制文本，不是个人命盘算法 |
| 《夏小正》 | 每月星象、斗柄、物候、农事 | 按十二月并列昏旦星见、动植物状态和政令 | 农时与祭祀行动 | 观象/物候历；现代简介的夏代断年不由文本自证 |
| 《鹖冠子》 | 天文、地理、四时、度数与民情 | 把“度/一/法”转作政治秩序模型；环流篇斗柄四指季节 | 君臣治理、兵政与制度判断 | 黄老政治论，不是星命排盘 |
| 《白虎通义》 | 经义、天象五行、亲属与爵制 | “为何”问答把自然分类映射为礼制、宗法和王权规范 | 汉代经学制度解释 | 可研究合法政治神学；不直接证明宋代隐藏化 |
| 《尔雅·释天》节录 | 岁、月、星次名称 | 岁阳10、岁阴12、月阳10、月名12等并列命名 | 历法词汇分类 | 主题节录，须回全本校引 |
| 《管子·五行》节录 | 日至、五行、时令 | 五行各御时段、政令随时推进 | 农政/王政时序 | 当前带现代“十月历铁证”说明；强起源论另证 |
| 《洪范》节录 | 五行、五纪、庶征 | 九畴分类和政德—征应框架 | 王政、稽疑、福极 | 核心节录，非《尚书》全本 |
| 《史记》两节录 | 太初历、岁阳岁阴、五德终始、封禅材料 | 年/月/日多套命名；五德为王朝合法性解释 | 改历、纪年和政治正统 | 与130卷《史记》内容重叠，不作额外独立见证 |
| 《归藏》平台混编 | 多种易类/辑佚材料 | 卦象、筮辞及后世汇编重排 | 占筮与文本保存 | 混入连山、古三坟、易经；卦题仅62/64，不能整体称秦简《归藏》 |

## 三、功能层结论

1. **观测/历法工程层**：史记历书天官书、夏小正、周礼冯相保章消费真实年月、昏旦星见、斗柄或日月五星，属于`real-observation/calendar-coupled`输入。
2. **国家角色路由层**：观测结果进入王朝改历、农时、官署、分野、封禅和灾异解释；这是`天象/时令→国家事项角色→政令或正统输出`，不是个人出生盘。
3. **分类代数层**：五行、阴阳、岁阳岁阴、月阳月名把时间和性质离散编码，为后世功能重键提供本土语言资源；但共享五行/干支词不等于十干化曜已经存在。
4. **宗法政治神学层**：《白虎通义》的亲属、爵制、嫡嗣与天人比附可证明汉代经学如何把自然秩序合法化为政治秩序；它不能单独证明宋代因占星禁令把技法隐藏成子平。
5. **证据去重**：合辑内《史记》两节录从130卷本抽取；《通占》为另一目录镜像。它们可作定位便利，统计证据时只能算原书一个见证。

## 四、化曜主线

全合辑精确词频：化曜{exact['化曜']}、十干化曜{exact['十干化曜']}、甲火{exact['甲火']}、乙孛{exact['乙孛']}、北斗{exact['北斗']}、七政{exact['七政']}、五星{exact['五星']}、二十八宿{exact['二十八宿']}、太岁{exact['太岁']}、月建{exact['月建']}、岁阳{exact['岁阳']}、岁阴{exact['岁阴']}、月阳{exact['月阳']}、五行{exact['五行']}。

- 四个化曜接口均为0，合辑不能直接提供`年干→曜→禄暗福耗`母表，判D。
- 可证的是更早的功能组件：时间命名键、五行分类、天象事项significator与国家角色册。它们是本土功能化基础设施，判B+；从这些组件到宋代十干化曜仍缺“组合时间、逐位转换、连续文本”三环。
- 三分法归类为**表面相似/待判**：与希腊占星是否同源本轮不判；先秦汉原典只能作为本土基线，防止把共有的天象→事项角色功能误认成外传专属指纹。

## 五、证据等级

| 主张 | 等级 | 边界 |
|---|---|---|
| 当前《史记》130卷、《周礼》六官、《鹖冠子》19篇、《夏小正》12月结构闭合 | A− | 仓库电子文本可复现，非版本校勘 |
| 岁阳/岁阴/月阳等是并列时间命名层 | A− | 当前节录可定位，正式引用回原典版本 |
| 合辑显示先秦汉已有观象→国家事项角色路由 | B+ | 多书功能层交叉，预测效力不在此证明 |
| 这些角色路由直接产生十干化曜 | D | 四个核心接口为0且无逐位表 |
| 宋禁促成子平/化曜隐藏改写 | GAP | 本合辑不含宋法条、改写前后文本链 |

## 六、复现

```powershell
python 工具/先秦汉原典合辑完整蒸馏_codex.py
```

脚本固定12文件身份集合，重写文件身份表和单元索引，并断言史记130卷、周礼六官、鹖冠子19篇、夏小正12月闭合。
'''
    OUT_REPORT.write_text(report, encoding="utf-8")
    print({"files": len(file_rows), "units": len(unit_rows), "shiji": len(shiji_matches), "zhouli": len(zhouli_matches), "heguan": len(heguan_matches), "xia": len(xia_matches), "baihu": len(baihu_matches), "guicang_hexagrams": len(guicang_matches), "exact": dict(exact)})


if __name__ == "__main__":
    main()
