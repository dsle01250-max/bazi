#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""宿曜经汉文28月内／日本27月内／西夏1171连续28日三算子。
原文来源和逻辑：参见同名20261105中文备忘；仅Python标准库。
"""
from datetime import date
X28 = list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
X27 = [s for s in X28 if s != "牛"]
TANG28 = "虚 室 奎 胃 毕 参 鬼 星 翼 角 氐 心".split()
JAPAN27 = "室 奎 胃 毕 参 鬼 张 角 氐 心 斗 虚".split()
MONTHS = [
    (6, "毕", 30, False),  # 六月宿=反推值，非原文读数
    (7, "参", 29, True), (8, "井", 29, True),
    (9, "鬼", 30, True), (10, "星", 29, True),
    (11, "张", 30, True), (12, "轸", 29, True),
]
def month_host(order, firsts, month, day):
    assert 1 <= month <= 12 and 1 <= day <= 30
    return order[(order.index(firsts[month-1])+day-1)%len(order)]
def jdn(year,month,day,gregorian=False):
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-(y//100 if gregorian else 0)+(y//400 if gregorian else 0)-(32045 if gregorian else 32083)
def main():
    assert len(X28)==len(set(X28))==28 and len(X27)==len(set(X27))==27
    assert (month_host(X28,TANG28,9,1),month_host(X28,TANG28,9,9),month_host(X28,TANG28,9,15),month_host(X28,TANG28,9,29)) == ("翼","箕","室","翼")
    assert (month_host(X27,JAPAN27,9,1),month_host(X27,JAPAN27,9,9),month_host(X27,JAPAN27,9,15)) == ("氐","危","昴")
    predictions=[]
    for cur,nxt in zip(MONTHS,MONTHS[1:]):
        expected=X28[(X28.index(cur[1])+cur[2])%28]
        assert expected==nxt[1],(cur,nxt,expected)
        if cur[3]: predictions.append((cur[0],nxt[0],expected))
    assert len(predictions)==5
    observed=[t[1] for t in MONTHS[1:]]
    assert sum(month_host(X28,TANG28,m,1)==v for m,v,_,_ in MONTHS[1:])==0
    assert sum(month_host(X27,JAPAN27,m,1)==v for m,v,_,_ in MONTHS[1:])==0
    # 该世纪同字面年/月/日的儒略/格里日差恰为7日，因此星期相同
    ju=jdn(1171,10,31); gr=jdn(1171,10,31,True)
    assert ju==2149069 and gr==2149062 and (ju-gr)==7 and ju%7==gr%7==6
    print("唐汉文28月内九月初一/九/十五/廿九: 翼/箕/室/翼")
    print("日本27月内九月初一/九/十五: 氐/危/昴")
    print("西夏1171七→腊月跨月连续28宿 5/5:",predictions)
    print("六月朔毕仅逆推，不计独立验证")
    print("两种月内重置表对1171七—腊月起宿 0/6")
    print("1171-10-31 星期日；两历法同字面日期的星期均为日，不能以此分辨JDN")
    print("PASS: 三算子版本分离 / 1171五连验 / 月名与日界负控")
if __name__=="__main__":
    main()
