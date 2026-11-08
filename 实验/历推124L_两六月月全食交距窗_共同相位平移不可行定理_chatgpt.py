#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推124L：金历两次六月月全食的共同交点相位平移不可行定理。
冻结《金史》21/22现行电子版常数；现代NASA只作两次皆全食的外部分类。
这只排除给两个已算出的入交相位加同一delta，不等于测试重定全历元。
"""
from fractions import Fraction as F

D=F(5230); Y=F(1910224); L=F(154445); BASE=88639656
NODE=F('142319.9368'); TURN=F('144110.6066'); HALF=NODE/2; LIMIT=F(1700)

def phase(year,n):
    t=(BASE+year-1180)*Y
    m0=t-t%L
    z=m0+n*L+L/2
    term=int((z-t)//(Y/24))
    age=(z-t)%(Y/24)
    days=int(age//D); remainder=age%D
    moon_day=int((z%TURN)//D)+1
    turn_rem=z%TURN%D
    if (year,n)==(1182,6):
        assert (term,moon_day)==(12,26)   # 夏至、月转26
        solar=sum((F('19.4864')-i*F('.19') for i in range(days)),F(0))
        solar+=(F('19.4864')-days*F('.19'))*remainder/D
        moon=F(1224)-F(438)*turn_rem/D   # 月朒
        solar_signed=-solar; lunar_signed=moon
    elif (year,n)==(1183,6):
        assert (term,moon_day)==(11,22)   # 芒种、月转22
        solar=F(276)-sum((F('16.7852')+i*F('.19') for i in range(days)),F(0))
        solar-=(F('16.7852')+days*F('.19'))*remainder/D
        moon=F(2140)-F(86)*turn_rem/D
        solar_signed=solar; lunar_signed=moon
    elif (year,n)==(1182,12):
        assert (term,moon_day)==(23,10)   # 115L中心全食冻结回归
        solar=F(276)-sum((F('16.7852')+i*F('.19') for i in range(days)),F(0))
        solar-=(F('16.7852')+days*F('.19'))*remainder/D
        moon=F(1921)-F(258)*turn_rem/D
        solar_signed=-solar; lunar_signed=-moon
    else:
        raise ValueError((year,n))
    raw=(z%NODE+solar_signed+F(10,127)*lunar_signed)%NODE
    signed=(raw+HALF/2)%HALF-HALF/2
    return raw,signed

def nearest(s,shift):
    return abs((s+shift+HALF/2)%HALF-HALF/2)

def main():
    p82,x=phase(1182,6)
    p83,y=phase(1183,6)
    pdec,d=phase(1182,12)
    assert abs(float(x)-(-1612.710902110477))<1e-9
    assert abs(float(y)-1859.578010852692)<1e-9
    assert abs(float(d)-(-238.721746781341))<1e-9
    sep=y-x
    assert 2*LIMIT<sep<HALF-2*LIMIT  # 两种绕回路径均容不下同一食既窗
    gap=sep-2*LIMIT
    bound_lower=-LIMIT-x  # 1182Jun判全必需 delta>=lower
    bound_upper=LIMIT-y   # 1183Jun判全必需 delta<=upper
    assert bound_lower>bound_upper and bound_lower-bound_upper==gap
    best_delta=-(x+y)/2
    best_max=sep/2
    assert best_max-LIMIT==gap/2
    assert nearest(x,best_delta)==best_max
    assert nearest(y,best_delta)==best_max
    assert nearest(d,best_delta)<LIMIT
    # 对delta整周期进行离散负控；结论证明仍是上面精确不等式。
    for i in range(4096):
        delta=HALF*i/4096
        assert not (nearest(x,delta)<=LIMIT and nearest(y,delta)<=LIMIT)
    print('1182 Jun original, signed',float(p82),float(x))
    print('1183 Jun original, signed',float(p83),float(y))
    print('1182 Dec regression, signed',float(pdec),float(d))
    print('two windows width',float(2*LIMIT),'event separation',float(sep))
    print('excess separation',float(gap),'lower',float(bound_lower),'upper',float(bound_upper))
    print('best common shift',float(best_delta),'minimax distance',float(best_max))
    print('PASS: NO single fixed phase offset makes both June eclipses total.')
    print('LIMIT: no evidence on historical Jin execution or other changed parameters.')

if __name__=='__main__':
    main()
