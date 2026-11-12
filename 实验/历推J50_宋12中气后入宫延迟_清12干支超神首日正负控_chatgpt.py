#!/usr/bin/env python3
"""J50: versioned Song (1044), Ming (mid-qi), Qing (1810) Liuren switch protocols.

Evidence (historical texts, not ancient natal-chart blind validation):
- Wujing Zongyao, Siku edition 后集卷20, 12 delayed zodiacal sign ingresses,
  conditional on '庆历四年甲申'. Ordinary edition 后集卷21 has variant errors.
- Liuren Zhinan, vol1: mid-qi general at named solar terms.
- Zhang Chunzhao, Daliuren Xunyuan, dated Jia-qing 15/1810, Chao-shen method.
- Wang Yinglin, Kunxue Jiwen v9 cites Wujing Zongyao *precession* data only.
- Palace Museum: Shunzhi 1/1644 printed astronomical Shixianli artifact.

Mathematical sample holds the text's protocols and simulates elapsed whole
days from qi. The delayed entry times of each term were NOT astronomically
verified; no dated 1636 boundary Liuren divination was found.
"""
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
SONG1044=[
 ("雨水","双鱼","亥",1),
 ("春分","白羊","戌",3),
 ("谷雨","金牛","酉",5),
 ("小满","阴阳(双子)","申",5),
 ("夏至","巨蟹","未",6),
 ("大暑","狮子","午",3),
 ("处暑","双女(室女)","巳",4),
 ("秋分","天秤","辰",8),
 ("霜降","天蝎","卯",10),
 ("小雪","人马","寅",8),
 ("冬至","磨蝎","丑",4),
 ("大寒","宝瓶","子",1),
]
QING1810=[
 # month, general, trigger day branch, inclusive count, stated end day branch
 (1,"亥","亥",6,"辰"),
 (2,"戌","戌",4,"丑"),
 (3,"酉","酉",9,"巳"),
 (4,"申","申",4,"亥"),
 (5,"未","未",7,"丑"),
 (6,"午","午",2,"未"),
 (7,"巳","巳",7,"亥"),
 (8,"辰","辰",3,"午"),
 (9,"卯","卯",8,"戌"),
 (10,"寅","寅",3,"辰"),
 (11,"丑","丑",6,"午"),
 (12,"子","子",1,"子"),
]

def add_branch(b,days):
    return BRANCHES[(BRANCHES.index(b)+days)%12]

def delayed_disagreement(days_after_zhongqi):
    """Protocol-level condition, not Gregorian date of a historical eclipse."""
    assert 0<=days_after_zhongqi<=10
    return sum(0<=days_after_zhongqi<delay
               for _,_,_,delay in SONG1044)

def main():
    assert len(SONG1044)==12
    delays=[x[3] for x in SONG1044]
    assert delays==[1,3,5,5,6,3,4,8,10,8,4,1]
    assert sum(delays)==58
    counts=[delayed_disagreement(d) for d in (0,2,4,7,9,10)]
    assert counts==[12,10,6,3,1,0]
    print("SONG_1044_TRUE-ZODIAC-INGRESS_VS_IMMEDIATE_MIDQI")
    for term,sign,g,days in SONG1044:
        print(term,"zodiac",sign,"general",g,"AFTER_days",days)
    print("CONDITIONAL_DAY_LAG_COUNTS_0_2_4_7_9_10",counts,
          "NO_ACTUAL_1044_INGRESS_HOUR_CHECKED")
    n_inclusive=0;n_exclusive=0
    print("QING_1810_CHAOSHEN_INCLUSIVE-COUNT_ARITHMETIC")
    for month,change,first,n,recorded in QING1810:
        inc=add_branch(first,n-1)
        exc=add_branch(first,n)
        n_inclusive+=(inc==recorded)
        n_exclusive+=(exc==recorded)
        print(month,change,first,n,recorded,"inclusive",inc,"exclusive",exc)
    assert n_inclusive==12 and n_exclusive==0
    assert QING1810[8][0]==9 and QING1810[8][1]=="卯"
    print("QING_1810_TRIALS",n_inclusive,"/12 inclusive vs",n_exclusive,"/12 exclusive")
    print("TEXT_VARIANT_1810_NINTH_MONTH: source writes 戌日戌时",
          "while switching 卯将; DO NOT silently correct.")
    # Temporal & source-unit audit only: no independent modern-year precision test.
    old_solar_su=20-5.84
    yrs=1148
    implied=yrs/old_solar_su
    from_eightyfive=yrs/85
    assert abs(old_solar_su-14.16)<1e-12
    assert abs(implied-81.07344632768)<1e-8
    assert abs((old_solar_su-from_eightyfive)-0.654117647059)<1e-8
    print("WUJING_PRECESSION_SNAPSHOT_old_chinese_du",old_solar_su,
          "implied_years_per_old_du",round(implied,6),
          "stated_years_per_du",85,
          "mismatch_old_du",round(old_solar_su-from_eightyfive,6))
    print("DATED_EVIDENCE: Shunzhi1/1644 Shixianli printed artifact",
          "NOT independently read planetary/qi numerical rows")
    print("BOUNDARY_RESULT_E3: no independently dated 1636 Liuren chart",
          "in the 3 disputed windows. DO NOT transplant 1044 delays into 1636.")
if __name__=="__main__":
    main()
