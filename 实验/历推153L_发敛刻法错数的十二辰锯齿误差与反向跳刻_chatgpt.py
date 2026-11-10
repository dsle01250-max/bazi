#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推153L：观天历刻法1202/1203/1303在十二辰边界的周期误差判别器。

严格 E1：数学理想化、精确有理数、未加入原古算舍位。
历史字形等级：古今图书集成第027册扫描页37/42可定位，但目标字尚未独立
高分辨核实；不得用本程序倒推元刻/清刻实际印1202/1303。
文证：
https://zh.wikisource.org/wiki/宋史/卷077
https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_027_(1700-1725).djvu/37
https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_027_(1700-1725).djvu/42
"""
from fractions import Fraction as F

D = F(12030)
CHEN_FA = F(2005)
HALF_CHEN = F(2005, 2)
K0 = F(1203)
CHEN_IN_KE = F(25, 3)  # 100刻/12时辰
SECONDS_IN_KE = F(864)  # 86400秒/100刻

def registers(t, k):
    """逐字译《步发敛》：倍小余，辰法除为辰数，不满五因，满刻法为刻."""
    t, k = F(t), F(k)
    assert 0 <= t < D and k > 0
    chen, rem = divmod(2*t, CHEN_FA)
    q, tail = divmod(5*rem, k)
    return int(chen), int(q), tail, rem

def total_ke(t, k):
    """把辰刻在外部标准的100刻/日坐标统一表达，不称宋史原算草输出."""
    c, q, tail, _ = registers(t, k)
    return F(c)*CHEN_IN_KE + q + tail/F(k)

def truth(t):
    return F(100)*F(t)/D

def error(t, k):
    return total_ke(t, k)-truth(t)

def error_formula(t, k):
    _, _, _, rem = registers(t,k)
    return 5*rem*(F(1,F(k))-F(1,K0))

def supremum_error(k):
    # 逐辰局部余数0<=r<2005；右侧仅为上确界，不是可取得的边界值
    return 5*CHEN_FA*(F(1,F(k))-F(1,K0))

def audit():
    assert D == 12*HALF_CHEN
    assert CHEN_IN_KE == F(100,12)
    assert 5*CHEN_FA/K0==CHEN_IN_KE
    for k in (1202,1203,1303):
        for chen in range(12):
            for r in (F(0),F(1,200),F(401),F(1000),F(2004),CHEN_FA-F(1,10000)):
                t=(CHEN_FA*chen+r)/2
                assert 0<=t<D
                assert error(t,k)==error_formula(t,k)
                if k==1203:assert error(t,k)==0
                elif r==0:assert error(t,k)==0
                else:assert error(t,k)!=0
        sup=supremum_error(k)
        gap=-sup  # 一辰右端理想极限到下一辰零余数的重置跳跃
        epsilon=F(1,100000)
        edge=CHEN_FA*4/2   # 第四辰界，任一中间界同样成立
        just_before=edge-epsilon/2
        assert 0<just_before<D
        jump=total_ke(edge,k)-total_ke(just_before,k)
        # 自然时间随epsilon的连续增长 -> 理想极限 gap
        assert abs(jump-gap)<F(1,1000)
        if k==1202:assert gap<0 and jump<0
        if k==1303:assert gap>0 and jump>0
        if k==1203:assert gap==0 and jump>0
    assert supremum_error(1202)==F(25,3606)
    assert supremum_error(1303)==-F(2500,3909)
    assert error(1203,1202)==F(5*401)*(F(1,1202)-F(1,1203))
    assert error(1203,1303)==F(5*401)*(F(1,1303)-F(1,1203))
    print("PASS: all 12 chen segments, 6 intra-chen points, 3 K values")
    for k in (1202,1203,1303):
        max_error=supremum_error(k)
        print("K=",k,
              "one-chen error supremum (ke)=",float(max_error),
              "seconds=",float(max_error*SECONDS_IN_KE),
              "boundary reset jump seconds=",float(-max_error*SECONDS_IN_KE))
        print("  t=1203 error in seconds=",float(error(1203,k)*SECONDS_IN_KE))
    print("IMPORTANT: exact-rational idealization, original ancient truncation NOT modeled")
    print("BOOK-SCAN /37, /42 is present; source edition not securely dated by filename alone")
    print("TARGET PRINTED GLYPHS STILL UNVERIFIED; cannot infer historical actual K")

if __name__=="__main__":
    audit()
