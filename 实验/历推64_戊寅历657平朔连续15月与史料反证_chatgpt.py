#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理64：《新唐书》卷25《戊寅历》平朔整数法，657年15个连续朔日。

原文: https://ancient-china-books.github.io/xintangshu/OEBPS/Text/4138.html
历法常数 章岁=676 章月=8361 月法=384075 日法=13006
上元戊寅至武德九年(626)，积164348算外。
本程序只算历史平朔，不把定朔/真合朔、九执、符天历元混为一谈。
绝对日期锚：656-12-18儒略历冬至日的外部天文近似，只用来在
冬至前30日定位与原法天正朔干支相符的唯一日期；不根据657朔日拟合。
数据表只参与结果检验。无恒星坐标，不额外叠加岁差。
"""
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
CHAPTER_YEARS=676
CHAPTER_MONTHS=8361
MONTH_NUMERATOR=384075
DAY_DENOMINATOR=13006
UPPER_EPOCH_YEAR_COUNT_AT_626=164348

# 中国历代朔闰表: https://ytliu0.github.io/ChineseCalendar/table_period_chinese.html?period=tang5
# (儒略历; 不参与基点确定)
EXPECTED=[
("656-11-22","辛酉","656十一月"),
("656-12-22","辛卯","656十二月"),
("657-01-20","庚申","657正月"),
("657-02-19","庚寅","657闰正月"),
("657-03-20","己未","657二月"),
("657-04-19","己丑","657三月"),
("657-05-18","戊午","657四月"),
("657-06-17","戊子","657五月"),
("657-07-17","戊午","657六月"),
("657-08-15","丁亥","657七月"),
("657-09-14","丁巳","657八月"),
("657-10-13","丙戌","657九月"),
("657-11-12","丙辰","657十月"),
("657-12-11","乙酉","657十一月"),
("658-01-10","乙卯","657十二月"),
]

def jdn_jul(y,m,d):
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def jul_from_jdn(j):
    c=j+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    return d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1

def ganzhi(i):
    return STEMS[i%10]+BRANCHES[i%12]

def jdn_ganzhi(j):
    # 项目既有外部连续干支日锚
    return ganzhi((j+49)%60)

def wuyin_year_count(year):
    return UPPER_EPOCH_YEAR_COUNT_AT_626+(year-626)

def wuyin_newmoon_accum(year):
    accum_month=(CHAPTER_MONTHS*wuyin_year_count(year))//CHAPTER_YEARS
    accum_day,minor=divmod(accum_month*MONTH_NUMERATOR,DAY_DENOMINATOR)
    return accum_month,accum_day,minor

def main():
    months,days,minor=wuyin_newmoon_accum(657)
    # Independent winter-solstice vicinity; historic month XI contains 656-12-18.
    winter=jdn_jul(656,12,18)
    candidates=[j for j in range(winter-30,winter+1)
                if (j+49)%60==days%60]
    assert len(candidates)==1
    epoch_jdn=candidates[0]
    assert jul_from_jdn(epoch_jdn)==(656,11,22)
    print("Accumulated year",wuyin_year_count(657))
    print("Accumulated month",months)
    print("Tianzheng accumulated day",days,"remainder",minor,"sexagenary",ganzhi(days%60))
    matches=0
    for k,(date_expected,gz_expected,month_name) in enumerate(EXPECTED):
        q,r=divmod((months+k)*MONTH_NUMERATOR,DAY_DENOMINATOR)
        day=epoch_jdn+(q-days)
        y,m,d=jul_from_jdn(day)
        date=f"{y:d}-{m:02d}-{d:02d}"
        gz=ganzhi(q%60)
        seconds=round(r*86400/DAY_DENOMINATOR)
        clock=f"{seconds//3600:02d}:{seconds%3600//60:02d}:{seconds%60:02d}"
        assert gz==jdn_ganzhi(day)
        assert date==date_expected and gz==gz_expected, (month_name,date,gz)
        matches+=1
        print(k,month_name,date,gz,f"small={r}/{DAY_DENOMINATOR}",f"mean time≈{clock}")
    # Independent original narrative canaries, not fitted:
    # 唐会要: 显庆二年闰正月甲辰望。
    # 旧唐书: 显庆二年二月辛酉；唐书高宗本纪二月癸亥。
    assert jdn_jul(657,3,5)==jdn_jul(657,2,19)+14
    assert jdn_ganzhi(jdn_jul(657,3,5))=="甲辰"
    assert jdn_ganzhi(jdn_jul(657,3,22))=="辛酉"
    assert jdn_ganzhi(jdn_jul(657,3,24))=="癸亥"
    # OUT-OF-SAMPLE: 660正月, 原始657天正锚不重新校正。
    m660,_,_=wuyin_newmoon_accum(660)
    p660,r660=divmod((m660+3)*MONTH_NUMERATOR,DAY_DENOMINATOR)
    p657,r657=divmod((months+4)*MONTH_NUMERATOR,DAY_DENOMINATOR)
    j660=epoch_jdn+(p660-days)
    assert jul_from_jdn(j660)==(660,2,16)
    assert ganzhi(p660%60)=="壬寅"
    assert p660-p657==1063
    assert r660==12937 and r657==11615
    print("Out-of-sample 660-02-16 壬寅: accumulated",p660,
          "small",r660,"delta-days",p660-p657)
    print(f"PASS {matches}/15; independent textual date canaries pass")
    print("NOT CLAIMED: original 657 true conjunction/665 LinDe calendar/tithi equality.")

if __name__=="__main__":
    main()
