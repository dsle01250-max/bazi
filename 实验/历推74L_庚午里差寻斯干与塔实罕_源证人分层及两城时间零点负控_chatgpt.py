#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推74L / 2026-11-07：寻找《庚午元历》里差参考点历史证据与独立反证。

历史源图（版别不混）：
 * 清文渊阁四库《元史》卷56第31a WYG0293-0146c原叶已于73L目读
   “以塔實罕城為準”。
 * 通行点校《元史》卷56写“以尋斯干城為準”。
 * 耶律楚材署名《湛然居士集·进西征庚午元历表》有“驻跸寻斯干城”
   和“西域中原地里殊远，创立里差以增损之”；
   此为署名文集传本，不等于本研究亲见1220年作者手稿。
 * 元《元朝名臣事略》征引《燕居丛谈》同样记寻斯干，
   但文本共用传统和引用链存在，不能计2次独立天文实测。
 * 郭津嵩2021《中华文史论丛》专论将里差化简为万里约一时（2h）。
   这项算法无须经度概念才能成立；接触西域知识和传入经度算法是
   两个层级，不能由交流环境推断传输已证。

新可核明代画像（尚未亲目卷56本叶！）：
 京都大学吉田南总合图书馆馆藏《元史》RB00031730（36册）
 第11册为卷56—59，网址：
 https://rmda.kulib.kyoto-u.ac.jp/item/rb00031730?page=1342
 这套旧板递修刻本（洪武序、嘉靖至万历补板）与前73L人文研
 史-I-2-73属于不同馆藏；**不能凭书目断定卷56的里差页是洪武原板**。
 不能把本次数字入口当成已辨明代“尋斯干/塔實罕”读字。
 应进一步直接取第11册卷56该叶图并审版心补刊记。

地理输入**仅为敏感性实验**，不等于元代勘里法的真实量：
 * 当代Tashkent 69.250E / Samarkand 66.959E（Getty TGN）
 * 清《皇舆西域图志》卷45“七百余里”只作700古里代入举例，
   古里单位、取经路程、城址古今、历史名称均需分开。
 * 采用之前61L/72L报告的五个模型日期的日内比例，先做
   大幅度日界变化检验；**不重新叠加里差到已锚定的历史JDN**。
 * 该五比例仅是上轮冻结模型数值摘要，保留12位小数；
   跨日判别离边界有充分余度，不等于原始完整分秒复现。

证据关系：作者署名文集证作历地点，卷56算法条证参考点，
历史两者可不同；现代地名对译也需核古音/史料。
"""
from fractions import Fraction as F

DAY=F(5230)
COEFF=F(4359,100000)
COMPETING={
    "元史通行点校卷56": "寻斯干城",
    "清文渊阁元史56第31a叶实图": "塔實罕城",
    "湛然居士集署名进历表作历地点": "寻斯干城",
    "元朝名臣事略引燕居丛谈的作历背景": "寻斯干城",
}
EVIDENCE={
    "元史通行点校卷56": "CRITICAL_TEXT_NOT_ORIGINAL_GLYPH",
    "清文渊阁元史56第31a叶实图": "QING_GLYPH_DIRECTLY_SEEN",
    "湛然居士集署名进历表作历地点": "ATTRIBUTED_TEXT_TRADITION",
    "元朝名臣事略引燕居丛谈的作历背景": "EARLY_CITATION_TRADITION",
    "京都吉田南元史RB00031730第11册卷56": "MING_BOOK_RECORD_AND_TARGET_VOLUME_ONLY",
    "京都人文研史-I-2-73元史卷56": "MING_PLATE_LAYER_REPORT_NOT_EYE_CHECKED",
}
LONGITUDE={
    "Samarkand_Getty":F("66.959"),
    "Tashkent_Getty":F("69.250"),
}
# Day fractions recorded to 12 decimal digits in 72L, NOT historical local dawn/dusk.
STAGES=[
    ("朔",       "1297-09-18", F("0.219593924964")),
    ("上弦",     "1297-09-25", F("0.493832100237")),
    ("望",       "1297-10-02", F("0.286340059761")),
    ("下弦",     "1297-10-09", F("0.920229288066")),
    ("次朔",     "1297-10-17", F("0.846857084380")),
]

def licha_parts(li):
    assert li>=0
    return F(li)*COEFF

def licha_days(li):
    return licha_parts(li)/DAY

def minutes(days):
    return days*24*60

def check():
    assert len(COMPETING)==4
    assert COMPETING["清文渊阁元史56第31a叶实图"]!=COMPETING["元史通行点校卷56"]
    assert COMPETING["湛然居士集署名进历表作历地点"]==COMPETING["元朝名臣事略引燕居丛谈的作历背景"]
    assert not any(x=="MING_GLYPH_DIRECTLY_SEEN" for x in EVIDENCE.values())
    # No inferred claim that literary provenance establishes the literal algorithm
    # reference of the lost 1220 authorial hand manuscript.
    assert not any(x=="AUTHOR_AUTOGRAPH_EYE_CHECKED" for x in EVIDENCE.values())

    # Check units: 10000 historical li = ~2 traditional hours = ~120 modern minutes.
    assert licha_parts(10000)==F("435.9")
    assert F("119.99")<minutes(licha_days(10000))<F("120.02")
    assert F("239.99")<minutes(licha_days(20000))<F("240.05")
    print("MODEL_ARCHETYPE",float(minutes(licha_days(10000))),
          "modern minutes per 10000 old li; structural approximation to 1 shichen")
    print("MODEL_TWO_ZONES",float(minutes(licha_days(20000))),"modern minutes per 20000 old li")

    # Site-identity hypothesis uses CURRENT geographic points, no historical
    # distance survey, no altitude/latitude changes, not a Yuan result.
    dlong=LONGITUDE["Tashkent_Getty"]-LONGITUDE["Samarkand_Getty"]
    longitude_time_mins=dlong*4
    old_700li_mins=minutes(licha_days(700))
    assert dlong==F("2.291")
    assert longitude_time_mins==F("9.164")
    assert F(8)<old_700li_mins<F(9)
    print("MODERN_LONGITUDE_DIFF_DEGREES",float(dlong),
          "modern_ideal_solar_minutes",float(longitude_time_mins))
    print("HYPOTHETICAL_700_ANCIENT_LI_MINUTES",float(old_700li_mins))
    print("DIFFERENCE_BETWEEN_TWO_UNRELATED_UNITS_MINUTES",
          float(longitude_time_mins-old_700li_mins))
    print("WARNING numeric proximity IS NOT historical equivalence or diffusion evidence")

    # Threshold test on five retained 72L phase fractions. The times are
    # freeze-model local indices, not astronomical UT or historical civil clocks.
    near=min(min(f,1-f) for _,_,f in STAGES)
    assert near>F("0.079")
    for li in (700,1000,10000,20000):
        d=licha_days(li)
        shifted_plus=[date for name,date,f in STAGES if f+d>=1]
        shifted_minus=[date for name,date,f in STAGES if f-d<0]
        print("CONDITIONAL_LI_SHIFT",li,
              "days",float(d),"minutes",float(minutes(d)),
              "plus_crosses_day",shifted_plus,
              "minus_crosses_day",shifted_minus)
        if li in (700,1000):
            assert not shifted_plus and not shifted_minus
        elif li==10000:
            assert shifted_plus==["1297-10-09"] and not shifted_minus
        elif li==20000:
            assert shifted_plus==["1297-10-09","1297-10-17"] and not shifted_minus
    print("MINIMUM_FROZEN_PHASE_MARGIN_TO_DAY_BOUNDARY",float(near),
          "days; 700 old li scenario cannot change any of five date indices")
    print("HOLD Ming engraved target glyph for 里差 city; Kyoto vol11 page not inspected")
    print("HOLD 4.29 vs4.39 autumn first day source glyph: Qing leaf 24b unavailable")
    print("HOLD whether 700 Qing li can be identified with historical Yuan distances")
    print("HOLD prior JDN anchor may ALREADY include geographic base; do not add twice")
    print("PASS evidence-level matrix and conditional year1297 day-boundary controls")
if __name__=="__main__":
    check()
