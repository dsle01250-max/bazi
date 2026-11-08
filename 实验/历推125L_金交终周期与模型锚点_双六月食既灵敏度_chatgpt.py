#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推125L：交终周期、事件间节点计数、相位锚的严格分离。
研究只检当前传世《金史》21/22算法冻结输入下的数学灵敏度，
不以1182/1183的现代食象拟合历史金历常数。
"""
from fractions import Fraction as Q

D=Q(5230)
Y=Q(1910224)
L=Q(154445)
BASE=88639656
TURN=Q('144110.6066')
NODE=Q('142319.9368')
HALF=NODE/2
LIMIT=Q(1700)
YUAN_NODE=Q('142319.930620')  # 《元史》57庚午元历的周期，不可混用其上元


def event(year, n):
    t=(BASE+year-1180)*Y
    m0=t-t%L
    z=m0+n*L+L/2
    q=int((z-t)//(Y/24))
    age=(z-t)%(Y/24)
    nday=int(age//D)
    remainder=age%D
    moon_day=int((z%TURN)//D)+1
    turn_rem=z%TURN%D
    if (year,n)==(1182,6):
        assert (q,moon_day)==(12,26)
        sun=sum((Q('19.4864')-i*Q('.19') for i in range(nday)), Q(0))
        sun+=(Q('19.4864')-nday*Q('.19'))*remainder/D
        moon=Q(1224)-Q(438)*turn_rem/D
        corr=-sun+Q(10,127)*moon
    elif (year,n)==(1182,12):
        assert (q,moon_day)==(23,10)
        sun=Q(276)-sum((Q('16.7852')+i*Q('.19') for i in range(nday)),Q(0))
        sun-=(Q('16.7852')+nday*Q('.19'))*remainder/D
        moon=Q(1921)-Q(258)*turn_rem/D
        corr=-sun-Q(10,127)*moon
    elif (year,n)==(1183,6):
        assert (q,moon_day)==(11,22)
        sun=Q(276)-sum((Q('16.7852')+i*Q('.19') for i in range(nday)),Q(0))
        sun-=(Q('16.7852')+nday*Q('.19'))*remainder/D
        moon=Q(2140)-Q(86)*turn_rem/D
        corr=sun+Q(10,127)*moon
    else:
        raise ValueError((year,n))
    corrected=z+corr
    # Integer node index: avoid subtracting an arbitrary huge epoch under a changed NODE.
    index=int((corrected/HALF+Q(1,2))//1)
    distance=corrected-index*HALF
    assert abs(distance)<HALF/2
    return dict(corrected=corrected, index=index, distance=distance,
                z=z,corr=corr, sun=sun,moon=moon)


def main():
    june82=event(1182,6)
    dec82=event(1182,12)
    june83=event(1183,6)
    a,b,c=(june82['distance'],dec82['distance'],june83['distance'])
    assert (dec82['index']-june82['index'],june83['index']-dec82['index'])==(13,13)
    assert june83['z']-june82['z']==1853340
    assert abs(float(a)-(-1612.710902110477))<1e-9
    assert abs(float(b)-(-238.721746781389))<1e-9
    assert abs(float(c)-(1859.578010852692))<1e-9

    # Anchor at the frozen 1182-Dec **MODEL** phase, not an independently observed
    # physical node position. eps is a change to one full draconic period.
    def local(eps, alpha=Q(0)):
        return (a+alpha+Q(13,2)*eps,
                b+alpha,
                c+alpha-Q(13,2)*eps)
    original_span=c-a
    excess=original_span-2*LIMIT
    assert excess>0
    eps_free=excess/13  # alpha chosen freely
    alpha_boundary=-(a+c)/2
    ax,bx,cx=local(eps_free,alpha_boundary)
    assert ax==-LIMIT and cx==LIMIT
    assert abs(bx)<LIMIT

    # Fix the independently preselected 1182-Dec frozen MODEL phase (alpha=0).
    eps_dec=(c-LIMIT)*Q(2,13)
    ad,bd,cd=local(eps_dec)
    assert cd==LIMIT and abs(ad)<=LIMIT and bd==b
    assert eps_dec>eps_free

    # A different anchor (1182 June old signed phase fixed) provides a different
    # bound; this is a **gauge constraint**, not independent measured astronomy.
    eps_june=(c-LIMIT)/13
    assert c-13*eps_june==LIMIT

    # Yuan difference: only a controlled anchored relative-period sensitivity.
    eps_yuan=YUAN_NODE-NODE
    ay,by,cy=local(eps_yuan,alpha_boundary)
    gap_yuan=cy-ay-2*LIMIT
    assert eps_yuan==Q('-0.00618')
    assert gap_yuan==excess-13*eps_yuan
    assert gap_yuan>excess
    assert eps_free/(-eps_yuan)>Q(899)  # opposite sign, magnitude ~900x

    # Baseline original phase does not change if just choosing another calendar
    # JDN anchor; a day-number anchor is NOT an orbital-node phase observation.
    assert june82['index']>2000000000  # caution: remote epoch huge
    # No brute-force raw z % (NODE+eps) across a billion old node revolutions.
    # Exact differential computation uses local corrected z and pre-fixed node indices.
    print('node indices',june82['index'],dec82['index'],june83['index'])
    print('signed phases',float(a),float(b),float(c))
    print('relative span',float(original_span),'old total window',float(2*LIMIT))
    print('excess',float(excess),'period response d(span)/d(eps)=-13')
    print('free anchor: eps_min',float(eps_free),'minutes per nodal cycle',float(eps_free*1440/D),'alpha',float(alpha_boundary))
    print('fixed June1182 model-phase: eps_min',float(eps_june),'minutes',float(eps_june*1440/D))
    print('fixed Dec1182 model-phase: eps_min',float(eps_dec),'minutes',float(eps_dec*1440/D))
    print('Dec anchor correction cases',list(map(float,local(eps_dec))))
    print('Yuan epsilon',float(eps_yuan),'new gap',float(gap_yuan))
    print('PASS: Fraction arithmetic and three frozen lunar-event regressions')
    print('HISTORICAL_EXECUTION: UNKNOWN. Model-anchored sensitivities are counterfactual, not inferred ancient constants.')


if __name__=='__main__':
    main()
