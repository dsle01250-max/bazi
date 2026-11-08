#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推109L：月全食内外分、五限、带食函数与宋纪元边界舍入负控。
古数取《宋史》80、《金史》22、《元史》57传世电子文本。
全部示例为符号/合成输入，不声称是历史上某次真实月全食。
作者：ChatGPT-Web，2026-11-08。
"""
from fractions import Fraction as F
from math import isqrt


def jin_yuan_total(inner, velocity, lunar_const=35, magnitude_mode="yuan"): 
    """M=10+I（元57注明）；金文本未明说，可比较仅用10的候选。
    返回 (M, U, K, E)，分别总食分、食甚→外缘、食甚→全食界、全食外阶段。
    """
    I=F(inner);v=F(velocity);C=F(lunar_const)
    if not (0<=I<=5 and v>0 and C in (30,35)):
        raise ValueError("I should lie 0..5; v positive; C 30 or 35")
    if magnitude_mode=="yuan": M=F(10)+I
    elif magnitude_mode=="jin_unannotated_base10":M=F(10)
    else: raise ValueError("unknown treatment of total magnitude")
    U=M*(C-M)*2100/v
    K=I*(15-I)*4200/v
    E=U-K
    if not (U>0 and K>=0 and E>0):
        raise AssertionError("nonchronological five contacts")
    return M,U,K,E


def five_contacts(mid, inner, v, C=35, magnitude_mode="yuan"):
    M,U,K,E=jin_yuan_total(inner,v,C,magnitude_mode)
    t=F(mid)
    contacts=(t-U,t-K,t,t+K,t+U)
    assert all(contacts[i]<=contacts[i+1] for i in range(4))
    assert contacts[2]-contacts[0]==contacts[4]-contacts[2]==U
    assert contacts[1]-contacts[0]==contacts[4]-contacts[3]==E
    assert contacts[2]-contacts[1]==contacts[3]-contacts[2]==K
    return contacts


def visible_total(mid, horizon, inner, v, C=35, magnitude_mode="yuan"):
    """金/元附注：d<K 时为带食既出入；K≤d<U时以 d-K 除以既外分。
    返回类型和形式分数；其分数不是现代本影遮蔽比例或地理可见性保证。
    """
    M,U,K,E=jin_yuan_total(inner,v,C,magnitude_mode)
    d=abs(F(mid)-F(horizon))
    if d<K: return ("带食既",None)
    if d>=U:return ("无带食",F(0))
    return ("偏食带出入",M*(1-(d-K)/E))


def song_jiyuan_total(distance, fan_duration):
    """宋纪元80：F=656-d²/(100*704); K=(231-d²/(100*249))*U/F。
    d是交前后分；仅用于月食既的0≤d≤2400域。U是另算所得定用分。
    注意文本“退二位”是否逐步舍位尚需版本/算例。
    """
    d=F(distance);U=F(fan_duration)
    if not (0<=d<=2400 and U>0):raise ValueError("Song 纪元既食域 0..2400")
    F0=F(656)-d*d/F(70400)
    N=F(231)-d*d/F(24900)
    if F0<=0: raise AssertionError("bad fan parameter")
    return F0,N,N*U/F0


def tests():
    # 1700 full limit, 340 magnitude divisor -> I=(1700-d)/340 lies 0..5.
    for node_distance in (F(0),F(340),F(850),F(1020),F(1360),F(1700)):
        I=(1700-node_distance)/340
        for C in (30,35):
            for v in (F(1204),F(1258),F(1408)):
                for mode in ("yuan","jin_unannotated_base10"):
                    M,U,K,E=jin_yuan_total(I,v,C,mode)
                    assert U==E+K
                    contacts=five_contacts(2000,I,v,C,mode)
                    assert contacts[0]<=contacts[1]<=contacts[2]<=contacts[3]<=contacts[4]
                    if I>0:
                        assert visible_total(2000,2000,I,v,C,mode)[0]=="带食既"
                    assert visible_total(2000,2000+U,I,v,C,mode)==("无带食",F(0))
                    if I>0:
                        assert visible_total(2000,2000+K+E/2,I,v,C,mode)==("偏食带出入",M/2)
                        assert visible_total(2000,2000+K,I,v,C,mode)==("偏食带出入",M)
                    assert visible_total(2000,2000+U+1,I,v,C,mode)[1]==0
    # At exact totality onset I=0, U_inner=0, five stages collapse to 3-stage contact.
    assert jin_yuan_total(0,1258)[2]==0
    # Negative control: naive partial V=M*(1-d/U) disagrees with source totality outside branch.
    M,U,K,E=jin_yuan_total(F(5,2),1258)
    d=K+E/2
    proper=visible_total(2000,2000+d,F(5,2),1258)[1]
    naive=M*(1-d/U)
    assert proper==M/2 and proper!=naive
    # Yuan annotation on +10: changes initial/final, not inner limits.
    M_y,U_y,K_y,E_y=jin_yuan_total(3,1258,35,"yuan")
    M_j,U_j,K_j,E_j=jin_yuan_total(3,1258,35,"jin_unannotated_base10")
    assert M_y==13 and M_j==10 and U_y>U_j and K_y==K_j
    assert U_y-U_j==F(3*(15-3)*2100,1258)
    assert E_y-E_j==U_y-U_j

    # Separate Song Ji Yuan algorithm.
    p0,n0,k0=song_jiyuan_total(0,300)
    assert p0==656 and n0==231 and k0==F(231*300,656)
    for d in (0,100,850,1600,2398):
        p,n,k=song_jiyuan_total(d,300)
        assert p>0 and n>=0 and 0<=k<=300
    # Rational reading predicts negative K near totality-limit; integer step truncation yields zero.
    for d in (2399,2400):
        p,n,k=song_jiyuan_total(d,300)
        assert n<0 and k<0
        quotient=(d*d//100)//249
        assert quotient==231 and 231-quotient==0
    assert 2398**2 < 231*249*100 < 2399**2
    print("PASS: Jin/Yuan five-contact chronology, full-eclipse visibility piecewise, variant sensitivity")
    print("I=3,v=1258,C=35; Yuan M,U,K,E:", *(round(float(z),6) for z in (M_y,U_y,K_y,E_y)))
    print("Jin M10 alternative U,E:",round(float(U_j),6),round(float(E_j),6))
    print("Yuan +10 annotation increases U:",round(float(U_y-U_j),6),
          "old units =",round(float((U_y-U_j)*86400/5230/60),5),"minutes per half-duration")
    print("Song Jiyuan central K/U:", float(k0/300))
    for d in (2398,2399,2400):
        p,n,k=song_jiyuan_total(d,300)
        print("Song d",d,"numerator",float(n),"exact inner K",float(k),
              "integer-truncated numerator",231-(d*d//100)//249)
    print("SOURCE GATES: Jin total M=10 vs 10+I unresolved; Song rounding d≈2399 unresolved.")
    print("No astronomical event prediction, no modern NASA fitting.")

if __name__=="__main__":tests()
