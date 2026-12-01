#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理48：辽、金、西夏、宋、蒙古—元历元注册表。

本文件是史料登记与来源分层工具，不把各历法强制换算成一个统一“历元”。
特别区分：
1. 远距演纪上元 / 近距立元；
2. 正式颁行 / 竞争方案 / 未行用 / 原书失传；
3. 天文观测锚点 / 计算起点 / 民用历日样本；
4. 原典记载 / 后世转述 / 现代重建。

不将历元积年直接转换为公元前日期；不同历法的“算”“年”“日法”不预设同单位。
"""

from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass(frozen=True)
class EpochRecord:
    key: str
    polity: str
    calendar: str
    epoch_type: str
    anchor: str
    accumulated_years: Optional[int]
    divisor: Optional[int]
    adoption: str
    status: str
    source: str
    notes: str


RECORDS: Tuple[EpochRecord, ...] = (
    EpochRecord(
        "tang_jiuzhi_657", "唐", "九执历", "原历元",
        "显庆二年丁巳岁二月朔；具体地方时版本须分账",
        None, None, "唐代输入；后续跨域传播材料见日本宿曜文书",
        "历元年代已锁定；具体亚历山大/长安参数版本待分",
        "《开元占经》卷104；李淑浩、钮卫星2026",
        "不得与符天历660年锚点合并；历元日标签和地方时仍须核。"
    ),
    EpochRecord(
        "tang_futian_660", "唐/日本传播链", "符天历", "独立天文日期锚",
        "660-02-16儒略历；JDN 1962169",
        None, None, "日本957年传入；1113/1268文书提供后续日期校验",
        "现代天文重建锚；不是九执历元",
        "Yiengpruksawan 2018 p.392转述Nakayama/JPL",
        "前推格里历为660-02-19；不得将日期体系标签混淆。"
    ),
    EpochRecord(
        "tang_dayan_oldtang", "唐", "大衍历", "远距演纪上元",
        "阏逢困敦（甲子）；距开元十二年甲子",
        96666174, None, "728年颁行",
        "《旧唐书》卷34文本读数",
        "《旧唐书》卷34",
        "《新唐书》电子文本见96696174，差30000；保留异文，不静默合并。"
    ),
    EpochRecord(
        "tang_dayan_newtang_variant", "唐", "大衍历", "远距演纪上元异文",
        "阏逢困敦（甲子）；距开元十二年甲子",
        96696174, None, "728年颁行",
        "《新唐书》电子文本读数；待版本核字",
        "《新唐书》卷28上电子文本",
        "与《旧唐书》相差30000；不据电子文本单独裁定原刻。"
    ),
    EpochRecord(
        "liao_tiaoyuan", "辽（承五代后晋历）", "乙未元历/调元历",
        "近距上元",
        "唐天宝十四载乙未（755）；雨水为正月中气",
        None, None, "辽初约947—994行用",
        "马重绩原文明确；辽史记其行用",
        "马重绩《上调元新历疏》；《辽史》卷历象志",
        "不是远古上元；原文虽称“上元”，本质为近距历元。"
    ),
    EpochRecord(
        "liao_daming", "辽", "大明历（祖冲之系统）",
        "远距甲子上元",
        "上元甲子至刘宋大明七年癸卯（463）",
        51939, None, "辽圣宗统和十二/十三年（994/995）改用",
        "历志明确其法本祖冲之甲子元历",
        "《辽史》历志；《宋书》祖冲之历法",
        "辽大明历原书不存；不可与金杨级大明历因同名而认作同一参数组。"
    ),
    EpochRecord(
        "jin_daming_yangji", "金", "大明历（杨级）",
        "远距历元",
        "天会五年丁未造；天会十五年始颁",
        383768657, 5230, "1137年始颁",
        "金史直接记载",
        "《金史》卷21历上",
        "《金史》称其所本未详，或因宋纪元历增损；后世校勘认为其历元可重截。"
    ),
    EpochRecord(
        "jin_daming_zhaozhiwei", "金", "重修大明历（赵知微）",
        "截取近距演纪上元",
        "上元甲子距大定庚子（1180）",
        88639656, 5230, "大定十一年历成；终金行用",
        "《金史详校》说明为杨级历元的近距截取，算法实质相同",
        "《金史》卷21；《金史详校》卷3上",
        "与杨级原始大积年分开记录，不能当成全新独立天文系统。"
    ),
    EpochRecord(
        "jin_yelulv_yiwei", "金", "乙未历（耶律履）",
        "竞争方案的远距上元",
        "大定二十年庚子（1180）为校验终点",
        40452126, 20690, "未曾行用",
        "《元史》卷53登记；积年存在文本异文",
        "《元史》卷53；二手资料另见40453020等读数",
        "不得将未行用方案当作金朝官方历法；异文须回原本校勘。"
    ),
    EpochRecord(
        "song_jiyuan", "宋", "崇宁纪元历",
        "远距演纪上元",
        "上章执徐；距元符三年庚辰（1100）",
        28613460, 7290, "崇宁五年（1106）颁行",
        "《宋史》卷79直接记载",
        "《宋史》卷79",
        "至崇宁五年积28613466；保留原典岁名与积年口径。"
    ),
    EpochRecord(
        "song_tongtian", "宋", "统天历",
        "短距甲子上元",
        "距绍熙五年甲寅（1194）",
        3830, 12000, "庆元五年（1199）造；实际行用与后续参照需分开",
        "《宋史》卷84直接记载",
        "《宋史》卷84；《元史》卷53",
        "至庆元己未积3835；属短距上元，不等于没有上元。"
    ),
    EpochRecord(
        "song_kaixi", "宋", "开禧历",
        "远距甲子上元",
        "距开禧三年丁卯（1207）",
        7848183, 16900, "开禧三年造；后续行用",
        "《宋史》卷84、元史历志有记载；积年版本有差",
        "《宋史》卷84；《元史》卷53",
        "《宋史》与《元史》数字需并列校勘，不先强行统一。"
    ),
    EpochRecord(
        "song_chengtian", "宋", "成天历",
        "远距甲子上元",
        "距咸淳七年辛未（1271）",
        71758147, 7420, "咸淳七年造，行用四年",
        "《宋史》卷84、元史历志有记载",
        "《宋史》卷84；《元史》卷53",
        "注意《宋史》卷84与《元史》卷53个别积年数字有差。"
    ),
    EpochRecord(
        "xixia_1094", "西夏", "1094历日/星历样本", "实物日期锚；历元未知",
        "1094年样本；朔闰表01-19日期标签为儒略历候选",
        None, None, "西夏本地历日环境；1132前后制度环境不同",
        "原始积日与原算法尚缺；外部日期仅作条件校验",
        "彭向前、李晓玉2009；项目1094历日备忘",
        "不得直接把宋纪元历或660符天历元填入西夏历元字段。"
    ),
    EpochRecord(
        "xixia_1171", "西夏", "1171夏汉合璧历日", "实物样本/周期锚",
        "1171历日；七元甲子420日循环复算样本",
        None, None, "1132后西夏本地历日阶段",
        "420日周期样本通过；历元绝对日期仍须独立核验",
        "彭向前、李晓玉2009；项目七元甲子实验",
        "七元周期是循环索引，不自动等于历法上元或天文历元。"
    ),
    EpochRecord(
        "xixia_1210", "西夏", "皇建元年庚午具注历残片", "实物时间记录锚",
        "1210年；日栏含日出入方位与昼夜时刻",
        None, None, "西夏本地具注历",
        "文书定年已由历法考证；历元常数未知",
        "张建2022，俄藏Инв.No.2546",
        "应作为日界、昼夜时刻和地方观测研究样本，不冒充历元数值。"
    ),
    EpochRecord(
        "mongol_xizheng_gengwu", "蒙古", "西征庚午元历（耶律楚材）",
        "上元/中元双锚",
        "中元庚午；推上元庚子天正十一月朔旦冬至",
        None, None, "西征期间提出；未颁行",
        "元史直接记载；包含东西里差修正",
        "《元史》卷52",
        "里差是地方经度/时间差的重要历史证据；不等于已确认命宫采用真太阳时。"
    ),
    EpochRecord(
        "yuan_wannian_1267", "元", "札马鲁丁万年历", "历元未知",
        "至元四年（1267）进呈",
        None, None, "世祖稍颁行",
        "原书不复传；不能从伊斯兰历的一般规则代填",
        "《元史》卷52、卷53",
        "与后来回回历不能自动视为同一套完整参数。"
    ),
    EpochRecord(
        "yuan_shoushi", "元", "授时历", "近距实测立元",
        "至元十八年辛巳（1281）为元；前冬至观测锚在至元十七年庚辰",
        None, None, "1280冬至历成；1281颁行",
        "原典明言积年、日法不用；以实测应数起算",
        "《元史》卷52、卷53、卷54",
        "1280冬至为观测锚，1281辛巳为正式立元，二者不可混写。"
    ),
    EpochRecord(
        "huihui_calendar_599", "元代输入/明代保存", "回回历法", "独立历元与地方时间制",
        "隋开皇己未（599）；《明史》称西域阿喇必年",
        None, None, "洪武初得书于元都；后入钦天监",
        "明代追述；不可等同1267万年历或622希吉来纪元",
        "《明史》卷37",
        "360度、十二宫、春分起、午正起时、午初四刻属前日；具体日界解释仍待原术。"
    ),
)


WINTER_SOLSTICE_COMPARISON = {
    "events": 49,
    "source": "《元史》卷52《授时历议》",
    "reported_matches": {
        "大衍历": 32,
        "宣明历": 26,
        "纪元历": 35,
        "统天历": 38,
        "大明历": 34,
        "授时历": 39,
    },
    "yuan_argument_excludes_or_reclassifies": 10,
    "yuan_claim_after_reclassification": "授时历余三十九事皆中",
    "warning": "49事统计与元史编者对其中10事的日度失行/史官依时历书等解释，属于元代内部论证，不是现代独立精度评测。",
}

PRECESSION_MODULE_LINEAGE = {
    "dayan_years_per_degree": 82,
    "kaiyuan_distance_years": 55,
    "tongtian_years_per_degree": 67,
    "shoushi_years_per_degree": 66,
    "source": "《元史》卷52《授时历议·岁余岁差》",
    "interpretation": "元史明确记统天历参考大衍岁差率及开元所距之差，折取后定67年/度；授时以实测关系定约66年/度。",
    "scope": "岁差模块的跨代比较/校准链；不证明整部历法同源或整套算法继承。",
}


SHOUSHI_INTERVAL_VARIANTS = (
    {
        "source": "《元史》卷52《授时历议·岁余岁差》",
        "start": "刘宋大明壬寅（462）",
        "endpoint": "至元戊寅（1278）",
        "elapsed_years": 816,
        "status": "由原文年份相减得到；原文未在此句明写816",
    },
    {
        "source": "《元史》郭守敬传",
        "start": "宋大明壬寅（462）",
        "endpoint": "原文称“距至今日”",
        "elapsed_years": 810,
        "status": "原文记810年；与传记叙述新历完成时间需校勘",
    },
    {
        "source": "邢云路《古今律历考》卷65",
        "start": "大明壬寅（462）",
        "endpoint": "至元十八年辛巳（1281）",
        "elapsed_years": 819,
        "status": "后世反算采用819年",
    },
    {
        "source": "《续通志》历术考验段",
        "start": "宋大明壬寅（462）",
        "endpoint": "原文称“距至今”",
        "elapsed_years": 819,
        "status": "后世编纂文本同见819；可能承同一计算传统，不能视为独立实测",
    },
)


SHOUSHI_CALIBRATION = {
    "measured_solstice_anchors": 6,
    "first_anchor": "刘宋大明壬寅（462）",
    "later_endpoint": "至元戊寅（1278）",
    "derived_year_length_days_yuanshi": 365.2425,
    "derived_precession_rate_years_per_degree_yuanshi": 66,
    "later_ming_critique": "邢云路《古今律历考》卷65复算为365.242653；这是后世复核异说，不能直接当现代真值。",
    "source": "《元史》卷52《授时历议·岁余岁差》；邢云路《古今律历考》卷65",
    "warning": "六个实测冬至锚点与49项历史历法对照是两个不同数据集，不得合并。"
}



def by_key(key: str) -> EpochRecord:
    matches = [record for record in RECORDS if record.key == key]
    if len(matches) != 1:
        raise KeyError(key)
    return matches[0]


def validate_registry() -> None:
    assert by_key("tang_dayan_oldtang").accumulated_years == 96666174
    assert by_key("tang_dayan_newtang_variant").accumulated_years == 96696174
    assert (
        by_key("tang_dayan_newtang_variant").accumulated_years
        - by_key("tang_dayan_oldtang").accumulated_years
        == 30000
    )
    assert by_key("liao_tiaoyuan").anchor.startswith("唐天宝十四载乙未")
    assert by_key("liao_daming").accumulated_years == 51939
    assert by_key("jin_daming_yangji").accumulated_years == 383768657
    assert by_key("jin_daming_zhaozhiwei").accumulated_years == 88639656
    assert by_key("jin_yelulv_yiwei").adoption == "未曾行用"
    assert by_key("song_jiyuan").accumulated_years == 28613460
    assert by_key("song_tongtian").accumulated_years == 3830
    assert by_key("xixia_1094").accumulated_years is None
    assert by_key("xixia_1171").accumulated_years is None
    assert by_key("xixia_1210").accumulated_years is None
    assert by_key("yuan_shoushi").accumulated_years is None
    assert WINTER_SOLSTICE_COMPARISON["events"] == 49
    assert WINTER_SOLSTICE_COMPARISON["reported_matches"]["授时历"] == 39
    assert WINTER_SOLSTICE_COMPARISON["yuan_argument_excludes_or_reclassifies"] == 10
    assert SHOUSHI_CALIBRATION["measured_solstice_anchors"] == 6
    assert SHOUSHI_CALIBRATION["derived_year_length_days_yuanshi"] == 365.2425
    assert SHOUSHI_CALIBRATION["derived_precession_rate_years_per_degree_yuanshi"] == 66
    assert tuple(x["elapsed_years"] for x in SHOUSHI_INTERVAL_VARIANTS) == (816, 810, 819, 819)


def main() -> None:
    validate_registry()
    print("历元记录数:", len(RECORDS))
    for r in RECORDS:
        print(
            f"{r.key:30s} | {r.polity:12s} | {r.calendar:22s} | "
            f"积年={r.accumulated_years!s:>10s} | 状态={r.status}"
        )
    print("\n《元史》卷52冬至比较:", WINTER_SOLSTICE_COMPARISON)
    print("\n授时历多年代实测校准:", SHOUSHI_CALIBRATION)
    print("\n授时历跨期积年异文:", SHOUSHI_INTERVAL_VARIANTS)
    print("\n岁差模块跨代比较链:", PRECESSION_MODULE_LINEAGE)
    print("\nPASS: 核心数值、未决字段与不行用状态断言通过。")
    print("LIMIT: 本脚本是史料注册表，不是各历法算法的完整复算器。")


if __name__ == "__main__":
    main()
