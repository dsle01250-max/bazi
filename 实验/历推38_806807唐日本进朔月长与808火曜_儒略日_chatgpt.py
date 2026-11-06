#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推38：806-808唐-日本民用月首边界核验（纯Python标准库）。
日期全部是儒略历！源：日本国立天文台历史历日库、
《旧唐书·宪宗上》及ARC日本《宿曜经》下卷附记。
只验证历史日期资料内部一致性，不把它冒充《九执历》空日参数的证据。
"""

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
WEEK = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

def julian_jdn(year: int, month: int, day: int) -> int:
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def gregorian_jdn(year: int, month: int, day: int) -> int:
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-y//100+y//400-32045

def stem_branch_from_anchor(jdn: int) -> str:
    # 《旧唐书》806正月朔丙寅是独立干支锚，不凭空推全历史零位。
    base=julian_jdn(806,1,24)
    sexagenary=(2+jdn-base)%60
    return STEMS[sexagenary%10]+BRANCHES[sexagenary%12]

def full_date(year,month,day):
    n=julian_jdn(year,month,day)
    return (n,stem_branch_from_anchor(n),WEEK[n%7])

def main():
    # 源典：唐元和元年正月丙寅朔；元和二年正月己丑朔。
    assert full_date(806,1,24)==(2015473,"丙寅","Saturday")
    assert full_date(806,1,25)[1]=="丁卯"
    assert full_date(807,2,11)==(2015856,"己丑","Thursday")
    assert julian_jdn(807,2,11)-julian_jdn(806,1,24)==383
    assert 383%60==23
    # 日方：807正月初一进朔己丑→庚寅。
    assert full_date(807,2,12)==(2015857,"庚寅","Friday")
    assert full_date(807,2,14)==(2015859,"壬辰","Sunday")
    assert julian_jdn(807,2,14)-julian_jdn(807,2,11)==3  # 唐正月初四
    assert julian_jdn(807,2,14)-julian_jdn(807,2,12)==2  # 日正月初三

    tang_dec1=julian_jdn(807,1,13)
    japan_dec1=julian_jdn(807,1,13)
    tang_jan1=julian_jdn(807,2,11)
    japan_jan1=julian_jdn(807,2,12)
    tang_feb1=julian_jdn(807,3,13)
    japan_feb1=julian_jdn(807,3,13)
    # 806十二月大/小互换，807正月小/大反向互换。
    assert tang_dec1==japan_dec1
    assert (tang_jan1-tang_dec1,japan_jan1-japan_dec1)==(29,30)
    assert (tang_feb1-tang_jan1,japan_feb1-japan_jan1)==(30,29)
    assert (tang_feb1-tang_dec1,japan_feb1-japan_dec1)==(59,59)
    assert tang_feb1==japan_feb1
    # 证明这不是永久整日偏移：807二月月首双方重新重合。
    assert japan_jan1-tang_jan1==1
    assert japan_feb1-tang_feb1==0

    # 大同三年二月初七己未；旁注OCR“火背直”疑作火曜直。
    assert full_date(808,3,1)==(2016240,"癸丑","Wednesday")
    assert full_date(808,3,7)==(2016246,"己未","Tuesday")
    assert julian_jdn(808,3,7)-julian_jdn(808,3,1)==6
    # 回归负控：错误套用回推格里历会误判火曜成星期五。
    assert gregorian_jdn(808,3,7)==2016242
    assert WEEK[gregorian_jdn(808,3,7)%7]=="Friday"
    assert julian_jdn(808,3,7)-gregorian_jdn(808,3,7)==4

    print("PASS 唐806元和正月丙寅朔、初二丁卯；807正月己丑朔")
    print("PASS 807日本正月进朔己丑→庚寅；同壬辰日唐初四=日初三")
    print("PASS 806十二月29/30，807正月30/29；两月59天后双方重合")
    print("PASS 808日本二月七日己未=儒略808-03-07=Tuesday(火曜)")
    print("PASS 若误套Gregorian 808-03-07则变Friday，属于错误的时间基准")
    print("HOLD '火背'原字是否'火曜'、'密日'性质、807元日日食回避动机")
    print("HOLD 日本806/807大衍历进朔不得反推为《九执历》429/169原生差值")

if __name__=="__main__":
    main()
