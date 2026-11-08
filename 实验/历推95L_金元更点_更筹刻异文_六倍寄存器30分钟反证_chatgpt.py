#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推95L：金史更点换算六倍寄存器与元史「更筹刻」异文的反证。
Fraction/无外部依赖；只检算法合同，非1220年撒马尔罕真实排时。
作者 ChatGPT-Web 2026-11-08
"""
from fractions import Fraction as F
D=F(5230)
B=F(13075,100)  # 金史「昏明分」130分75秒，每端36分钟
CHEN=F(2615)     # 六倍空间的一个两小时辰
KE=F(3138,10)   # 六倍空间的一刻

def minute(x): return F(x)*1440/D
def regs(R):
    R=F(R)
    S=D-R                     # 日入分
    C=R-B                     # 晨分
    E=D-C                     # 昏分
    G=2*C/5                   # 更法
    P=G/5                     # 点法
    return R,S,C,E,G,P
def expected(R,k):
    _,_,_,E,G,_=regs(R)
    return E+F(k)*G
def jin_literal_no_origin(R,k):
    # 假设字面六因后加“昏明分B”：六倍数值=6*k*G+B，
    # 本文未说明该结果从子正还是某个已知辰刻起算。
    return (6*F(k)*regs(R)[4]+B)/6
def jin_if_epoch_is_sunset(R,k):
    return regs(R)[1]+jin_literal_no_origin(R,k)
def song_yuan55_reference(R,k):
    # 宋史72/77：日入+昏明刻+更筹累加；
    # 元史55：当日昏分+更点数×更率。
    return expected(R,k)
def yuan56_hypothesis(R,k,gengchouke_sixfold):
    # “更筹刻”在元史56四库原叶实见，未找到定义；此参数不可凭空固定为6*E。
    return (6*F(k)*regs(R)[4]+F(gengchouke_sixfold))/6
def ancient_split(sixfold):
    # 把六倍数值拆为辰/刻/分；此过程不提供「命其日辰刻」所需时钟起点。
    q,r=divmod(F(sixfold),CHEN)
    n,f=divmod(r,KE)
    return int(q),int(n),f
def clock(ancient):
    secs=F(ancient)*86400/D
    days,rem=divmod(secs,86400)
    h,rem=divmod(rem,3600)
    m,s=divmod(rem,60)
    return ('次日' if days else '')+f'{int(h):02d}:{int(m):02d}:{float(s):05.2f}'
def test():
    assert CHEN==6*D/12 and KE==6*D/100
    assert minute(B)==36 and minute(B/6)==6
    for label,R in [('同系元史夏至表',F(104707,100)),('假定昼夜均等',D/4),('模拟短昼',F(1600))]:
        R,S,C,E,G,P=regs(R)
        assert S+R==D and E-S==B and E+5*G==D+C
        assert 5*P==G
        print('\n'+label, '日入',clock(S),'昏界',clock(E),'每更',float(minute(G)),'分钟')
        for k in (0,1,5):
            correct=expected(R,k)
            noepoch=jin_literal_no_origin(R,k)
            from_set=jin_if_epoch_is_sunset(R,k)
            assert noepoch != correct
            assert minute(correct-from_set)==30  # 在这种具体字面/起点假设下固定差30分钟
            assert song_yuan55_reference(R,k)==correct
            # 定义性配平，绝非已证更筹刻=6*昏分:
            assert yuan56_hypothesis(R,k,6*E)==correct
            assert S+(6*k*G+6*B)/6==correct
            print('更界',k,'理论昏分起算',clock(correct),
                  '金文字面无起点',clock(noepoch),
                  '若从日入起算',clock(from_set),'[-30分]')
        print('金字面首更数值辰刻分(非绝对钟时)',ancient_split(B),
              '昏分首更(按子正绝对数值)',ancient_split(6*E))
    print('\nPASS: 六倍空间固定30分缺口〔仅限假设金史“加B”且从日入起〕；边界k=0,1,5三季一致。')
    print('OPEN: 金“命其辰刻”起点、B是否同寄存器、元56四库“更筹刻”具体含义。')
    print('NOT VERIFIED: 1220当地观测、古金历定望小余、郭2021现代食甚误差。')
if __name__=='__main__':test()
