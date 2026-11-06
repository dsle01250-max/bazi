#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推39：独立数学基底的比较，不宣称所有历法共享原始历元。
文献与历史条件详见本轮同题备忘。
"""
from math import gcd

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
CHALDEAN = ("Saturn","Jupiter","Mars","Sun","Venus","Mercury","Moon")
WEEK_FROM_SAT = ("Saturn","Sun","Moon","Mars","Mercury","Jupiter","Venus")

def julian_jdn(year, month, day):
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def cyclical_day(jdn, phase=49):
    i=(jdn+phase)%60  # 阶段唯一锚：806-01-24丙寅，禁止当古代历元
    return STEMS[i%10]+BRANCHES[i%12]

def romaka_leap(month):
    return 7*month//228

def jiuzhi_leap(month):
    return (7*month+132)//228

def romaka_days(m,t=0,c=514):
    n=30*(m+romaka_leap(m))+t
    return n-(11*n+c)//703,(11*n+c)%703

def main():
    assert gcd(7,60)==1 and 7*60==420
    assert [CHALDEAN[(24*d)%7] for d in range(7)]==list(WEEK_FROM_SAT)
    # 从Sunday起的行星星期：日月火水木金土
    assert [CHALDEAN[(3+24*d)%7] for d in range(7)] == [
        "Sun","Moon","Mars","Mercury","Jupiter","Venus","Saturn"
    ]

    anchor=julian_jdn(806,1,24)
    assert (anchor,anchor%7,cyclical_day(anchor))==(2015473,5,"丙寅")
    other=julian_jdn(807,2,14)
    assert (other,other%7,cyclical_day(other))==(2015859,6,"壬辰")
    assert (other+420)%7==other%7
    assert cyclical_day(other+420)==cyclical_day(other)
    for i in range(420):
        n=other+i
        assert (n%7,cyclical_day(n))==((n+420)%7,cyclical_day(n+420))
    # 强负控：任意(7相位,60相位)配对都会有420日重复，
    # 故此性质不能用作传播证据。
    for p7 in range(7):
        for p60 in range(60):
            assert ((other+p7)%7,(other+p60)%60)==(
                ((other+420+p7)%7),((other+420+p60)%60)
            )

    # 印度Romaka完整152年=8个19年章，初余514→165。
    m0=152*12
    i0=romaka_leap(m0)
    n0=30*(m0+i0)
    q,r=divmod(11*n0+514,703)
    assert (m0,i0,n0,q,r,n0-q)==(1824,56,56400,883,165,55517)
    # 唐九执相位132下的657→714，得到历史文本候选126（条件接口）。
    m57=57*12
    n57=30*(m57+jiuzhi_leap(m57))
    assert (n57,divmod(11*n57+169,703))==(21150,(331,126))
    # 两历法不可仅凭共7/228、11/703认定是完全同一历元：
    assert r!=169 and (169-r)==4

    print("PASS 古典24行星时循环给日月火水木金土七曜日")
    print("PASS 807-02-14儒略JDN2015859=日曜/壬辰")
    print("PASS 所有420种周/干支相位组合都每420天重复：低判别力负对照")
    print("PASS Romaka514重基至657得165，中国候选169仍差4")
    print("PASS 九执657→714条件余169→126：文化历元仍须锁定")
    print("HOLD 比鲁尼见证与印度原典不算两套独立观测；阿拉伯、希腊原生历元待另建")
    print("HOLD 唐干支本土60日编码、印度曜名与罗马星期同序≠已证单向发明权")

if __name__=="__main__":
    main()
