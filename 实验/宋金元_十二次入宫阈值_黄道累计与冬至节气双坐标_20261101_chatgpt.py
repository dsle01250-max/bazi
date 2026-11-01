#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理37：金元十二次入宫宿度—黄道28宿累计坐标、季节零点负控。
金史卷21及元史卷56维基文库电子文字（异本仍须影印校对）。
Python 3 standard library Fraction only. No fitted zodiac boundaries.
"""
from fractions import Fraction as F

ORDER=list('斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕')
YELLOW=list(map(F,'23 7 11 9.25 16 18.25 9.5 17.75 12.75 15.5 11 16.5 .5 9.75 30.5 2.5 13.25 6.75 17.75 20 18.5 12.75 9.75 16.25 5.75 6 18.25 9.5'.split()))
TERMS='雨水 春分 谷雨 小满 夏至 大暑 处暑 秋分 霜降 小雪 冬至 大寒'.split()
HOSTS='危 奎 胃 毕 井 柳 张 轸 氐 尾 斗 女'.split()
JIN=list(map(F,'13.3950 2.3585 4.2433 7.9606 9.4710 4.9516 15.5635 10.4405 1.7777 3.9792 4.3666 2.9191'.split()))
YUAN=list(map(F,'13.3959 2.3585 4.2433 7.9520 9.4710 4.9516 15.5635 10.4405 1.7777 3.9772 4.3666 2.9191'.split()))

def red_to_yellow_winter(n,tropical,circle,unit,period):
    # 元/金二历的虚七起算，按印出赤道28宿宽走完一周。
    win=F('50.5')+F((n*tropical)%circle,unit)-period
    assert 0<win<25
    # 宋35—36连续黄赤差的冬至段条件解释；非完整古代整数算法。
    correction=win*(101-win)/1000
    return win,win-correction

def entry_positions(xu,positions):
    yellow=YELLOW[:]
    yellow[3]+=xu
    circumference=sum(yellow)
    output=[]
    for term,host,u in zip(TERMS,HOSTS,positions):
        index=ORDER.index(host)
        assert F(0)<=u<yellow[index],(term,host,u,yellow[index])
        output.append(sum(yellow[:index])+u)
    arcs=[(output[(i+1)%12]-output[i])%circumference for i in range(12)]
    assert all(a>0 for a in arcs) and sum(arcs)==circumference
    return circumference,output,arcs

def main():
    records=[]
    for label,xu,pos,n,trop,circle,unit in (
        ('Jin',F('.0068'),JIN,88639656,1000*1910224,1910293053,1000*5230),
        ('Yuan',F('.0067'),YUAN,20275270,100*1910224,191029298,100*5230),
    ):
        P,absolute,arcs=entry_positions(xu,pos)
        red_win,yellow_win=red_to_yellow_winter(n,trop,circle,unit,P)
        boundary_win=pos[TERMS.index('冬至')]
        gap=boundary_win-yellow_win
        assert gap>F('2.5') and gap<F('3')
        assert min(arcs)<P/12-F(2) and max(arcs)>P/12+F(2)
        # 最宽与最窄的区段均非简单1/12周天。
        print(label,'circle',float(P),'winter red',float(red_win),
              'winter yellow',float(yellow_win),
              'entry labelled winter',float(boundary_win),'gap',float(gap))
        print('interval min/max',float(min(arcs)),float(max(arcs)),
              'circle/12',float(P/12))
        for term,host,u,coord,arc in zip(TERMS,HOSTS,pos,absolute,arcs):
            print(label,term,host,str(u),'global',float(coord),'to next',float(arc))
        records.append((P,absolute,arcs,red_win,yellow_win))
    # Across these two transmitted tables, 12 printed entry coordinates stay
    # within 0.01 ancient du, but independently computed annual winter moves.
    max_delta=max(abs(a-b) for a,b in zip(records[0][1],records[1][1]))
    winter_shift=records[1][4]-records[0][4]
    assert max_delta<F('.01')
    assert F('.26')<winter_shift<F('.28')
    print('Jin/Yuan max zodiac-entry coordinate difference',float(max_delta))
    print('Jin/Yuan solar-winter yellow shift',float(winter_shift))
    # A well-defined failure of the equal-12-sector mapping, anchored at 雨水:
    p0,positions,_=records[0][:3]
    residuals=[((x-(positions[0]+i*p0/12)+p0/2)%p0)-p0/2
               for i,x in enumerate(positions)]
    assert max(abs(v) for v in residuals)>F(2)
    print('max residual from equal twelfth, even after anchoring at 雨水',
          float(max(abs(v) for v in residuals)))
    print('PASS; fixed zodiac entry thresholds are NOT proved to be solstice events')
if __name__=='__main__':main()
