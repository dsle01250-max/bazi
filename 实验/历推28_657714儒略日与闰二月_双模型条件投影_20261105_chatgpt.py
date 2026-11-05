#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推28：九执657历首—714闰二月与首次算术分歧的日期投影。
只做儒略历绝对日/干支/曜和受控条件模型，不声明E3历史真实天象盲测。
"""
def jdn(y,m,d):
    a=(14-m)//12;Y=y+4800-a;M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083
def state(y,c,k=0,t=0):
    m=12*y+k
    N=30*(m+(7*m+132)//228)+t
    q,r=divmod(11*N+c,703)
    return {"N":N,"r":r,"D":N-q}
def main():
    base=jdn(657,3,20)
    assert base==1961106
    assert jdn(657,3,21)==1961107
    assert (base%7, (base+49)%60)==(0,55) # Monday 己未
    assert ((base+1)%7, (base+1+49)%60)==(1,56) # Tuesday 庚申
    assert jdn(714,3,20)==1981925
    assert (jdn(714,3,20)%7, (jdn(714,3,20)+49)%60)==(1,54) # 火曜 戊午，古历日期独立锚
    assert state(57,169)["D"]==20819
    assert (jdn(714,2,19)-base, jdn(714,3,21)-base, jdn(714,4,19)-base)==(20790,20820,20849)
    assert jdn(714,3,20)-base==20819
    china=state(57,169,1,7)["D"]
    japan=state(1501,500,1,7)["D"]-state(1444,500)["D"]
    assert (china,japan)==(20856,20855)
    assert jdn(714,4,26)-base==china and jdn(714,4,25)-base==japan
    assert jdn(714,4,26)-jdn(714,4,19)==7 # 唐三月初八
    assert (jdn(714,4,25)%7,(jdn(714,4,26)%7))==(2,3)
    assert ((jdn(714,4,25)+49)%60,(jdn(714,4,26)+49)%60)==(30,31) # 甲午 乙未
    print("PASS 657-03-20(月/己未)、下一日(火/庚申)；原文本『一算火』需要独立余零/余一解释")
    print("PASS 714 二月19/闰二月21三月19朔；印度57y积20819正处闰二月朔前一天")
    print("PASS 条件模型 k1,t7：日本714-04-25，近距714-04-26；不等于已确认平tithi/唐民历同日")
if __name__ == "__main__":
    main()
