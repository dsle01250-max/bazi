#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J57: Historical Julian JDN dates vs ganzhi/nayin/weekday; 1007 8/9 27 vs 28 falsifier.
No ancient primary-photo transcription beyond sources; the 27-host result is explicitly a model.
Run: python 实验/历推J57_1004_1007_1010具注历积日纳音七曜_420周期与牛女界限_chatgpt.py
"""
from math import lcm, gcd
import json

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
WEEK = ["月","火","水","木","金","土","日"]  # JDN%7 (Monday=0)
CH28 = "角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split()
CH27 = [x for x in CH28 if x!="牛"]
NAYIN_PAIRS = (
    "金 火 木 土 金 火 水 土 金 木 水 土 火 木 水 金 火 木 土 金 火 水 土 金 木 水 土 火 木 水"
).split()  # 甲子/乙丑 through 壬戌/癸亥, 30 pairs

def jdn_julian(y,m,d):
    a=(14-m)//12
    yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jdn_gregorian(y,m,d):
    a=(14-m)//12
    yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045

def ganzhi(jdn):
    idx=(jdn+49)%60  # fixed against 1004 癸酉 AND 1113 戊申, not fitted to 1007
    return STEMS[idx%10]+BRANCHES[idx%12]

def nayin(jdn):
    return NAYIN_PAIRS[((jdn+49)%60)//2]

def week(jdn):
    return WEEK[jdn%7]

def host(day, basis, seed="角"):
    return basis[(basis.index(seed)+day-1)%len(basis)]

def run():
    assert len(CH27)==27 and len(CH28)==28 and len(NAYIN_PAIRS)==30
    anchors = [
        ((840,2,7),2027905,"戊寅","土"),
        ((1004,3,12),2087840,"癸酉","日"),
        ((1007,9,14),2089121,"甲午","日"),
        ((1007,9,18),2089125,"戊戌","木"),
        ((1007,9,22),2089129,"壬寅","月"),
        ((1010,1,23),2089983,"丙辰","月"),
        ((1113,1,14),2127595,"戊申","火")
    ]
    for ymd,n,g,w in anchors:
        jd=jdn_julian(*ymd)
        assert (jd,ganzhi(jd),week(jd))==(n,g,w),(ymd,jd,ganzhi(jd),week(jd))
    assert jdn_gregorian(840,2,11)==jdn_julian(840,2,7)
    assert jdn_gregorian(1007,9,20)==jdn_julian(1007,9,14)
    assert jdn_gregorian(1010,1,29)==jdn_julian(1010,1,23)
    rows=[]
    for day in range(1,9):
        jd=jdn_julian(1007,9,14)+day-1
        rows.append({"lunar_1007_8_day":day,"jdn":jd,"ganzhi":ganzhi(jd),
                     "weekday":week(jd),"nayin":nayin(jd),
                     "same_five_element_glyph":week(jd)==nayin(jd),
                     "27_simple_hypothesis":host(day,CH27),
                     "28_simple_hypothesis":host(day,CH28)})
    assert [r["ganzhi"] for r in rows]==["甲午","乙未","丙申","丁酉","戊戌","己亥","庚子","辛丑"]
    assert [r["weekday"] for r in rows]==list("日月火水木金土日")
    assert [r["nayin"] for r in rows]==list("金金火火木木土土")
    assert sum(r["same_five_element_glyph"] for r in rows)==3
    assert all(r["27_simple_hypothesis"]==r["28_simple_hypothesis"] for r in rows)
    assert [r["27_simple_hypothesis"] for r in rows]==list("角亢氐房心尾箕斗")
    assert host(9,CH27)=="女" and host(9,CH28)=="牛"
    assert gcd(60,7)==1 and lcm(60,7)==420
    target=jdn_julian(1007,9,14)
    seven_wek=[week(target+60*k) for k in range(7)]
    assert len(set(seven_wek))==7 and [ganzhi(target+60*k) for k in range(7)]==["甲午"]*7
    assert nayin(jdn_julian(1010,1,23))=="土" and week(jdn_julian(1010,1,23))=="月"
    print(json.dumps({
        "data_status":"E1_ARITHMETIC_AND_HISTORICAL_CALENDAR_INPUTS_NOT_A_MANUSCRIPT_BLIND_TEST",
        "anchors":[{"julian":f"{y:04}-{m:02}-{d:02}","jdn":j,"sexagenary_day":g,"weekday":w} for (y,m,d),j,g,w in anchors],
        "1007_lunar_month8_first_8_days_conditional_rows":rows,
        "nayin_weekday_same_glyph_8_days":3,
        "period_days":420,"same_ganzhi_seven_weekdays":seven_wek,
        "1007_month8_day9_frozen": {"julian":"1007-09-22","jdn":jdn_julian(1007,9,22),
               "ganzhi":"壬寅","weekday":"月","27_simple":"女","28_simple":"牛",
               "true_Japanese_tithi_table":"UNKNOWN_UNREAD",
               "physical_moon_nakshatra":"UNKNOWN_UNCOMPUTED",
               "ancient_9th_day_ink":"UNREAD"},
        "warnings":["A 1007 photograph is a postcard/reprint of a real artifact, not a manually verified high-resolution transcript.",
                    "Black-nayin vs red-weekday is a text-layer type distinction.",
                    "H27 is a deliberately simplified control and must not be treated as real monthly tithi algorithm."]
    },ensure_ascii=False,indent=2))
if __name__=="__main__":
    run()
