from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STEMS = "甲乙丙丁戊己庚辛壬癸"
ROLES_10 = "禄暗福耗荫贵刑印囚权"
PLANETS_10 = "火孛木金土月水气计罗"
ROLES_4 = ("禄", "权", "科", "忌")
ZIWEI_TABLE = {
    "甲": "廉破武阳", "乙": "机梁紫月", "丙": "同机昌廉", "丁": "月同机巨", "戊": "贪月弼机",
    "己": "武贪梁曲", "庚": "阳武同阴", "辛": "巨阳曲昌", "壬": "梁紫府武", "癸": "破巨阴贪",
}

LAYER_ROWS = (
    ("唐代星命早层", "灵台经", "唐层（现本版本另议）", "无", "无", "0", "否", "飞配诸宫等真曜主星法", "全文检索无化曜/变曜/年干表", "阴性边界"),
    ("辽宋题署层", "星命总括ch002:33", "序自题辽统和二年984；今本实宋元层累", "当生；流年", "当生变曜；流年变星", "术名", "未知", "未给算法", "只证双层术名存在；国师并斥为末", "B术名/GAP算法"),
    ("宋末元题署层", "紫微斗数早期ch002:11", "项目书志暂定宋末元；佚名层累", "本命排盘", "八书化曜", "术名", "未知", "十八飞星虚星盘", "全书未见四化表，不能把书化曜自动等同禄权科忌", "B术名/GAP算法"),
    ("明代汇编层", "张果星宗ch003:465-511", "现传明代汇编；托张果", "出生年干", "十曜全排列十角色", "10", "是", "再读真曜宫位庙旺顺逆", "年干选择十曜循环起点", "A文本/B年代"),
    ("明嘉靖层", "星学大成vol006:57-165", "嘉靖四十二年1563序", "出生年干", "十曜全排列十角色", "10", "是", "再读真曜宫位庙旺顺逆", "保存表并明言所以然无可稽考；十神图为后见解释", "A文本/A年代"),
    ("明嘉靖层", "星学大成vol008", "1563汇编层", "流年地支＋冬至", "十二岁煞变曜", "多标签", "否", "与原命宫及流曜宫位合参", "不是流年干四化", "A文本/A年代"),
    ("明刊定型层", "紫微斗数全书ch072", "明刊影印本；托陈抟", "出生年干", "四星承担禄权科忌", "4", "否", "虚星宫位与格局", "每干查表选四星；不是十曜全排列", "A-影印/A文本"),
    ("明刊定型层", "紫微斗数全书全库", "同上", "流年干", "流年四化", "0", "否", "无具名算法", "未检出流年干重跑ch072的明确规则；现代用法不得倒推", "未建立"),
)


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def validate_sources() -> None:
    lingtai = "".join(path.read_text(encoding="utf-8") for path in (ROOT / "书籍/灵台经").glob("ch*.txt"))
    assert "化曜" not in lingtai and "变曜" not in lingtai
    assert "当生变曜，流年变星" in read("书籍/星命总括/ch002.txt")
    early_ziwei = "".join(path.read_text(encoding="utf-8") for path in (ROOT / "书籍/紫微斗数").glob("ch*.txt"))
    assert "八书化曜" in early_ziwei
    assert all(term not in early_ziwei for term in ("安禄权科忌诀", "甲廉破武阳", "四星变化诀"))
    zhang = read("书籍/张果星宗/ch003.txt")
    assert "诸星起例、以后诸星起例皆从年干为主" in zhang
    assert "禄暗福耗荫" in zhang and "火孛木金土" in zhang
    dacheng = read("书籍/星学大成_新版/vol006.txt")
    assert "十干变曜所以然之理，无可稽考" in dacheng
    assert "禄暗福耗荫贵刑印囚权" in dacheng
    ziwei = read("书籍/紫微斗数全书/ch072.txt")
    assert "甲廉破武阳为伴" in ziwei
    assert "如甲生人廉贞化禄、破军化权、武曲化科、太阳化忌" in ziwei
    ziwei_full = "".join(path.read_text(encoding="utf-8") for path in (ROOT / "书籍/紫微斗数全书").glob("ch*.txt"))
    for explicit_flow_rule in ("流年四化", "流年天干", "流年干四化", "太岁天干四化"):
        assert explicit_flow_rule not in ziwei_full


def write_layer_matrix() -> None:
    out = ROOT / "书籍/_时间干键曜角色年代矩阵_20260830_codex.tsv"
    with out.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("层", "文本定位", "年代边界", "时间键", "角色输出", "角色数", "全载体排列", "执行层", "证据边界", "判级"))
        writer.writerows(LAYER_ROWS)


def write_structural_comparison() -> None:
    rows = []
    for stem_index, stem in enumerate(STEMS):
        ten = {ROLES_10[i]: PLANETS_10[(stem_index + i) % 10] for i in range(10)}
        four = dict(zip(ROLES_4, ZIWEI_TABLE[stem], strict=True))
        rows.append((stem, "十干变曜", 10, "yes", "|".join(f"{role}:{ten[role]}" for role in ROLES_10)))
        rows.append((stem, "紫微四化", 4, "no", "|".join(f"{role}:{four[role]}" for role in ROLES_4)))
        assert len(set(ten.values())) == 10
        assert len(set(four.values())) == 4
    out = ROOT / "书籍/_十干化曜与紫微四化结构对照_20260830_codex.tsv"
    with out.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("年干", "系统", "每干角色数", "载体全排列", "角色指派"))
        writer.writerows(rows)


def main() -> None:
    validate_sources()
    write_layer_matrix()
    write_structural_comparison()
    assert len(LAYER_ROWS) == 8
    print("layers=8 named_only=2 complete_birth_stem_systems=2 flow_stem_four_transform_attested=0")


if __name__ == "__main__":
    main()
