#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推33：Romaka Sanskrit I.8–10空日/置闰精确参数，与唐九执/阿拉伯历本分离。
文献见同名增量备忘；原始历史历元日界仍未锁，脚本只执行真实整数算子，不冒充天象E3。
"""
from fractions import Fraction

def romaka_month_leaps(m):
    return (7*m)//228

def jiuzhi_month_leaps(m):
    return (7*m+132)//228

def empty_days(n, c):
    return divmod(11*n+c, 703)

def first_leaps(f):
    return [m for m in range(1,229) if f(m)>f(m-1)]

def main():
    # 原生罗马历2850y整大章的四参数内证
    m=2850*12
    L=romaka_month_leaps(m)
    N=30*(m+L)
    q,r=empty_days(N,514)
    assert (m,L,N,q,r,N-q)==(34200,1050,1057500,16547,473,1040953)
    assert abs(float(Fraction(514,703)*60) - (43+52/60))<0.005
    assert abs(float(Fraction(189,703)*60) - (16+8/60))<0.005
    # 历元505→657只先转Romaka自己的寄存器，不未经证明地等同唐九执
    m0=152*12
    I0=romaka_month_leaps(m0)
    N0=30*(m0+I0)
    q0,c_new=empty_days(N0,514)
    assert (m0,I0,N0,q0,c_new,N0-q0)==(1824,56,56400,883,165,55517)
    for n in range(1000):
        q,_=empty_days(N0+n,514)
        lhs=q-q0
        rhs=empty_days(n,165)[0]
        assert lhs==rhs
    sensitivity=[n for n in range(703) if empty_days(n,165)[0]!=empty_days(n,169)[0]]
    assert sensitivity==[432,496,560,624]
    assert abs(4/703*1440-8.193456614509246)<1e-10
    # 闰位而不是共有19年7闰，才可以区别不同历史处理阶段
    assert first_leaps(romaka_month_leaps)==[33,66,98,131,163,196,228]
    assert first_leaps(jiuzhi_month_leaps)==[14,47,79,112,144,177,210]
    assert sum(jiuzhi_month_leaps(x)-romaka_month_leaps(x) for x in range(228))==132
    # 比鲁尼Al-harkan的两段试算
    m1=3559
    N1=30*(m1+romaka_month_leaps(m1))
    q1,r1=empty_days(N1,418)  # ×11*(N+38)=11N+418
    assert (N1,q1,r1,N1-q1)==(110040,1722,292,108318)
    m2=3571
    N2=30*(m2+romaka_month_leaps(m2))
    q2,r2=empty_days(N2,0)
    qa,ra=empty_days(N2,418)
    assert (N2,q2,r2,N2-q2)==(110400,1727,319,108673)
    assert (qa,ra,N2-qa)==(1728,34,108672)
    # 梵文kha零位变动不改平均运动率，只改初相
    assert Fraction(9000,38100-19*150)==Fraction(12,47)
    print("PASS 罗马历2850年=1050闰=16547空日=1040953民用日")
    print("PASS 505→657罗马自身原余514重基成165，和唐169差4/703天（寄存器归属未证）")
    print("PASS 19年置闰相位0 vs 132，每周期132个位置累计差一闰")
    print("PASS 比鲁尼阿拉伯Al-harkan ×11(N+38)与校正示例存在一日差异")
    print("PASS Sastry补梵文kha使月根数+9000，平均朔时差12/47日")
    print("HOLD 真正657月首、唐429/169原生算位、阿拉伯底本+38校正历史意图尚未核")
if __name__=="__main__":
    main()
