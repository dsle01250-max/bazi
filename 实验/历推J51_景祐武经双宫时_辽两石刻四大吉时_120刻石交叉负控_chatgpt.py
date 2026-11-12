#!/usr/bin/env python3
"""J51: distinct Song rules, dated Liao epigraph choices, and transparent
cross-tab accounting from Wu Yu, 2017, Tang-Song four auspicious hours paper.

Source-specific NOT historical solar-position reconstruction:
* Yang Weide Jingyou Liuren Shendingjing received printed text (1939),
  hypothetical winter-solstice day 15 Dou6 -> day21 Dou12 new general.
* Wujing Zongyao Siku Houji 20, distinct monthly general vs si-sha-mo
  group date lists for reference year 1044, not necessarily book print date.
* Liao rubbings quoted in 2017 scholarly paper, local Liao solar-qi calendar
  was approximated using Song records (not an independent Liao astronomical
  date validation). Calculations below verify the *classification protocol*.
No 1044/1045 original stone was imaged by this script; 120 scholarly rows
are not 120 independent holdouts blindly validated here.
"""
MONTH_GENERAL=[
 ("雨水",1),("春分",3),("谷雨",5),("小满",5),
 ("夏至",6),("大暑",3),("处暑",4),("秋分",8),
 ("霜降",10),("小雪",8),("冬至",4),("大寒",1),
]
FOUR_AUSPICIOUS=[
 ("雨水",2),("春分",3),("谷雨",5),("小满",5),
 ("夏至",6),("大暑",3),("处暑",7),("秋分",8),
 ("霜降",10),("小雪",8),("冬至",4),("大寒",1),
]
OLD_MENG="甲丙庚壬"
OLD_ZHONG="乾坤艮巽"
OLD_JI="乙丁辛癸"
GROUP={"孟":OLD_MENG,"仲":OLD_ZHONG,"季":OLD_JI}
# 2017 historian's reclassification retains assumptions, we keep raw cells.
BEFORE={"only_new":2,"only_old":8,"both":4,"neither":2,"uncertain":0}
AFTER={"only_new":47,"only_old":19,"both":28,"neither":7,"uncertain":3}

def song_winter_example(d):
    """d days after hypothetical winter solstice; 1034 vs 1044 vs instant."""
    assert 0<=d<=7
    return ("丑" if d>=6 else "寅",
            "丑" if d>=4 else "寅",
            "丑")

def qichoices(month,after_solar_ingress):
    """Scholarly reconstruction of *seasonal group*, not a complete Liuren board."""
    seasonal_class="孟" if month%3==1 else "仲" if month%3==2 else "季"
    return GROUP[seasonal_class],GROUP[after_solar_ingress]

def main():
    assert len(MONTH_GENERAL)==len(FOUR_AUSPICIOUS)==12
    assert [k for k,v in MONTH_GENERAL]==[k for k,v in FOUR_AUSPICIOUS]
    a=dict(MONTH_GENERAL);b=dict(FOUR_AUSPICIOUS)
    assert sum(a.values())==58 and sum(b.values())==62
    diff={x:(a[x],b[x]) for x in a if a[x]!=b[x]}
    assert diff=={"雨水":(1,2),"处暑":(4,7)}
    print("1044_SAME_BOOK_TWO_OPERATORS","monthly_general_total",sum(a.values()),
          "sisha_auspicious_total",sum(b.values()),"differences",diff,
          "identical_terms",12-len(diff))
    print("WINTER_DAY_AFTER_SOLSTICE: 1034_JINGYOU 1044_WUJING MING_QI_INSTANT")
    for d in range(8):
        print(d,*song_winter_example(d))
    assert song_winter_example(4)==("寅","丑","丑")
    assert song_winter_example(5)==("寅","丑","丑")
    assert song_winter_example(6)==("丑","丑","丑")
    # A.D.1044 Liao stone, lunar fourth month day8 丙:
    # old 4th month = Meng -> [甲丙庚壬]
    # solar qi group before Xiao-Man crossing +5 = Ji -> [乙丁辛癸]
    old1044,new1044=qichoices(4,"季")
    assert "丙" in old1044 and "丙" not in new1044
    print("LIAO_1044_罗汉院八大灵塔记", "四月8_丙时",
          "old_only", "丙" in old1044, "new", "丙" in new1044)
    # A.D.1045 Liao stupa, lunar tenth month day1 丁:
    # old lunar 10th = Meng; new solar group still Ji before Xiaoxue.
    old1045,new1045=qichoices(10,"季")
    assert "丁" not in old1045 and "丁" in new1045
    print("LIAO_1045_潘州卓望山舍利石椁", "十月1_丁时",
          "old", "丁" in old1045, "new_only", "丁" in new1045)
    assert sum(BEFORE.values())==16 and sum(AFTER.values())==104
    assert sum(BEFORE.values())+sum(AFTER.values())==120
    assert AFTER["only_new"]==47 and AFTER["both"]==28
    assert AFTER["only_old"]==19 and AFTER["neither"]==7
    print("WU_YU_2017_RAW_CATEGORIES_before1045",BEFORE,
          "from1045",AFTER,"all",120)
    print("WARNING: 75 'definitely new' in historian synthesis includes 28 'both'",
          "not 75 excluding old; 47 alone discriminate.")
    print("WARNING: actual Liao calendar qi not independently recalculated;",
          "rubbings not examined directly; no E5 diffusion genealogy.")
    print("UNREAD: 1644 Shixianli first-page exact five-planet numbers;",
          "1939 printed Jingyou photo is not 1034 autograph.")
if __name__=="__main__":main()
