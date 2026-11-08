#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推104L：1181《金史》经望戊子→望日丁亥的“日出分退日”检验。
金史21 冬至/小寒日出分表与每日陟降 https://zh.wikisource.org/zh-hant/金史_(四庫全書本)/卷021
金史22 求朔弦望定日：“定弦望小餘在日出分以下者，退一日。”
106L源证更正：四库电子本“與三十五分”，通行电子本“與三十分”；
两路并列，不能称35系误用。其他古钟与原印问题未解。
所有输出只属传世金历电子表条件复算，未解决古钟地点/定朔月序整套历史实用性。
不以1181现代NASA/Swiss结果拟合历元。作者ChatGPT-Web；2026-11-08
"""
from fractions import Fraction as F

D=F(5230)
Y=F(1910224)
L=F(154445)
EPOCH_1180=88639656
P_TURN=F(1441106066,10000)
P_NODE=F(1423199368,10000)
R_WINTER=F(156792,100)   # 四库电子冬至“九十二”
R_XIAOHAN=F(155752,100) # 四库电子小寒“五十二”；原104L写为1557.16是误读
SOL0=F(194864,10000)
SOL_DECAY=F(19,100)

def julian_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def gregorian_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045

def sex_jul(y,m,d):
    return (54+julian_jdn(y,m,d)-gregorian_jdn(2000,1,1))%60

def clock(x):
    s=float(x*86400/D)
    return f"{int(s//3600):02}:{int(s%3600//60):02}:{s%60:06.3f}"

def main():
    # 1180冬至锚→1181冬至: no historical eclipse date used to choose n=13.
    t=(EPOCH_1180+1181-1180)*Y
    t_next=t+Y
    m0=t-t%L
    n=int((t_next-m0)//L)
    assert n==13
    assert m0+n*L <= t_next < m0+(n+1)*L # contains next winter solstice: lunar 11th month candidate
    mean=m0+n*L+L/2

    q=Y/24
    delta=mean-t_next
    day_index=int(delta//D)
    day_rest=delta%D
    assert day_index==8 and day_rest==F(621,2) # 8.059369...d after winter solstice
    assert 0<delta<q

    # Winter solstice 太阳朒, moon day 14 special segmented rate.
    solar=sum((SOL0-F(19,100)*i for i in range(day_index)),F(0))
    solar+=(SOL0-day_index*SOL_DECAY)*day_rest/D
    rot=mean%P_TURN
    lunar_day=int(rot//D)
    lunar_rest=rot%D
    assert lunar_day==13 and lunar_rest==F(4381257,1250)
    assert lunar_rest<4065
    moon=F(403)*(1-lunar_rest/F(4065))
    net=solar-moon
    assert abs(net-F("96.12056764818356"))<F(1,10**11)

    mean_day=int(mean//D)%60
    fixed_mean_rem=mean%D+net
    assert mean_day==24 # 戊子
    assert 0 < fixed_mean_rem < D
    assert fixed_mean_rem==F(2045,2)+net

    # Passage: winter solar sunrise gradually earlier toward Xiaohan.
    # We do NOT pretend to reconstruct ambiguous old glyphs for daily 陟降 increments.
    # Endpoint-bound discriminator is sufficient because fixed 望 hour is >2h before both.
    assert R_XIAOHAN<R_WINTER
    assert fixed_mean_rem<R_XIAOHAN
    closest_margin=(R_XIAOHAN-fixed_mean_rem)*86400/D
    assert closest_margin>2*3600

    # Eclipse branch: corrected 月食定用分 uses 30, NOT 35.
    ingress=mean%P_NODE+solar-F(10,127)*moon
    node_near=abs(P_NODE/2-ingress)
    mag=(F(5100)-node_near)/340
    speed=F(1204)
    max_fan=mean%D+F(1337)*net/speed
    assert 0<max_fan<D/4
    max_fixed=max_fan+max_fan**2*4/F(100000)
    half=mag*(30-mag)*2100/speed
    half_35=mag*(35-mag)*2100/speed
    first,last=max_fixed-half,max_fixed+half
    first_35,last_35=max_fixed-half_35,max_fixed+half_35
    assert first<fixed_mean_rem<max_fixed<last<R_XIAOHAN
    assert first_35<fixed_mean_rem<max_fixed<last_35<R_XIAOHAN
    assert abs(mag-F("5.931060024347367"))<F(1,10**11)
    assert abs(max_fixed-F("1180.245724298"))<F(1,10**9)

    # Independent JD calendar: 1181-12-22 丁亥 (index23), 23 戊子(index24).
    assert sex_jul(1181,12,22)==23
    assert sex_jul(1181,12,23)==24
    nominal_wang=(mean_day-1)%60  # advance label to previous (丁亥), NOT physical eclipse time
    assert nominal_wang==23

    print("PASS: winter-solstice-containing lunation n=13 determined before eclipse comparison.")
    print("Winter-solstice offset, days:",float(delta/D))
    print("金史 winter/Xiaohan sunrise bound:",
          clock(R_XIAOHAN),"...",clock(R_WINTER),
          "ancient units",float(R_XIAOHAN),"...",float(R_WINTER))
    print("经望 day/index",mean_day,"小余",float(mean%D),clock(mean%D))
    print("定望 day/index",mean_day,"小余",float(fixed_mean_rem),clock(fixed_mean_rem))
    print("定望 at least",float(closest_margin/60),
          "min before sunrise under original Jin sunrise table")
    print("月食 初亏",clock(first),"食甚",clock(max_fixed),"复圆",clock(last))
    print("TEXT_VARIANT: lunar H30",float(half),"vs H35",float(half_35),"古分")
    print("H35 初亏",clock(first_35),"复圆",clock(last_35))
    print("Physical eclipse remains day index24 戊子; nominal calendar 望日 index23 丁亥.")
    print("NO proof of Song/Goryeo using identical rule; geographic sunrise and monthly date book remain open.")

if __name__=="__main__":
    main()
