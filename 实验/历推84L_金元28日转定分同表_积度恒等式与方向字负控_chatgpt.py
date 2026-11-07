#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推84L：金史22 / 元史56 月离逐日转定分全28行与转积度累计的E1可证伪测试。
来源：金《金史》卷22完整表：skqs.dazhishi.com/show_gryomnvmya.html；
元《元史》卷56点校本：https://zh.wikisource.org/wiki/元史/卷056；
金现代印刷全文PDF（非早期古刻）：
https://photoapps.yd.chaoxing.com/MobileApp/GDSL/pdf/gddj/1315447.pdf
（PDF p.133–137零起页截图核过；不同现代版仍存在少数字形异文。）

**证据边界**：脚本的数据为两套电子整理本，不代表两部明代原叶逐字比对。
“28/28一致”指日行转定分整数；积度是这些整数的派生列，不能
重复当作28个独立算法指纹；日损益、朓朒符号有少数校本异文。
作者：ChatGPT-Web 2026-11-08。
"""
from fractions import Fraction as F

# Two separate transcriptions are deliberately kept as two arrays (not aliased).
JIN_DAILY_SPEED = (
    1468,1457,1442,1422,1399,1373,1347,1321,1295,1271,1247,1228,1214,1204,
    1208,1219,1236,1258,1281,1307,1333,1359,1384,1408,1431,1449,1463,1472
)
YUAN_DAILY_SPEED = (
    1468,1457,1442,1422,1399,1373,1347,1321,1295,1271,1247,1228,1214,1204,
    1208,1219,1236,1258,1281,1307,1333,1359,1384,1408,1431,1449,1463,1472
)
# (day, Gold + Yuan accumulated degree BEFORE that day, hundredth-of-old-degree).
# These ancient table entries are calculated from sum speeds[:day-1], not independent.
PRE_REGISTERED = {
    1: dict(speed=1468,accum=0,rate=("益",513),direction="朓",running=0),
    6: dict(speed=1373,accum=7188,rate=("益",141),direction="朓",running=1968),
    19: dict(speed=1281,accum=23609,rate=("益",219),direction="朒",running=1788),
    26: dict(speed=1449,accum=33112,rate=("损",438),direction="朒",running=1224),
    27: dict(speed=1463,accum=34561,rate=("损",493),direction="朒",running=786),
}
ANCIENT_PRINT_STATUS = {
 "gold_ming_witness_target_leaves": "NOT_ACQUIRED",
 "jin_qing_siku_22_original_28_table": "NOT_VIEWED_AS_ORIGINAL_LEAVES",
 "yuan_ming_witness_target_leaves": "NOT_ACQUIRED",
 "yuan_qing_siku_56_some_prior_target_leaves": "PARTLY_READ_IN_73_76L",
 "gold_modern_printed_pdf_134_138": "SCREENSHOT_VIEWED_NOT_ANCIENT_PRINT",
}

def prior_accum(table):
    p=0
    for a in table:
        yield p
        p+=a

def main():
    assert len(JIN_DAILY_SPEED)==len(YUAN_DAILY_SPEED)==28
    assert JIN_DAILY_SPEED==YUAN_DAILY_SPEED
    ja=tuple(prior_accum(JIN_DAILY_SPEED))
    ya=tuple(prior_accum(YUAN_DAILY_SPEED))
    assert ja==ya
    for day,expect in PRE_REGISTERED.items():
        assert JIN_DAILY_SPEED[day-1]==expect["speed"]
        assert YUAN_DAILY_SPEED[day-1]==expect["speed"]
        assert ja[day-1]==expect["accum"]
        print(f"CHECK day={day:2} speed={expect['speed']} accumulated={expect['accum']/100:.2f} rate={expect['rate']} {expect['direction']}{expect['running']}")
    assert ja[25]==33112 and ja[26]==34561 and ja[27]==36024
    assert sum(JIN_DAILY_SPEED)==37496
    assert sum(JIN_DAILY_SPEED[:27])==36024
    # Day2 朓513 and Day3 朓982=513+469 -> Gold day1 "益512" in a modern
    # type-set edition / OCR is inconsistent; "益513" supported by skqs/Yuan/accum.
    assert 513+469==982
    assert 512+469!=982
    # Lunar '朒' continuity: day15=117 day16=622, day18=1479 day19=1788.
    assert 117+505==622 and 1479+309==1788
    # Day26 accumulation from first25 is an independent internal arithmetic check
    # on small ancient text glyphs, not an independent manuscript witness.
    assert sum(JIN_DAILY_SPEED[:25])==33112
    assert sum(JIN_DAILY_SPEED[:26])==34561
    # Gold and Yuan period are *not* equal. Ancient small remainder differences:
    gold_turn=F(144110)+F(6066,10000)
    yuan_turn=F(144110)+F(6020,10000)+F(60,1000000)
    diff=gold_turn-yuan_turn
    assert diff==F(227,50000)
    assert F(0)<diff
    seconds=diff*F(86400,5230)
    assert F(749,10000)<seconds<F(751,10000)
    assert ANCIENT_PRINT_STATUS["gold_ming_witness_target_leaves"]=="NOT_ACQUIRED"
    print("PASS full 28/28 independent electronic day-speed integer sequences; zero differing values.")
    print("PASS all 28 beginning-of-day cumulative degrees derived by exact summation.")
    print("CAUTION cumulative match is NOT 28 additional independent parameter matches.")
    print("PASS ancient period delta days",diff/F(5230), "modern seconds",float(seconds))
    print("CAUTION signs at Yuan day16/day19 and Gold day1 gain are editorial witness conflicts.")
    print("OPEN ancient original-leaf authentication & actual period-length eclipse event test.")

if __name__=="__main__":
    main()
