#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推110L：宋纪元食既边界的取整竞争规则与金元月食深度的连续线性延拓。
只复算传世文本算法/合成整数输入，不假称历史原印或古代计算程序已证。
作者：ChatGPT-Web；2026-11-08
"""
from fractions import Fraction as F
from math import isqrt

FULL_LIMIT=1700
PARTIAL_LIMIT=5100
MAG_DIV=340

def jin_linear_full(s):
    assert 0<=s<=FULL_LIMIT
    inner=F(FULL_LIMIT-s,MAG_DIV)
    partial_continuation=F(PARTIAL_LIMIT-s,MAG_DIV)
    assert partial_continuation==10+inner
    return inner,partial_continuation

def song_numerator(d,mode):
    assert 0<=d<=2400 and isinstance(d,int)
    raw=F(d*d,24900)
    if mode=='rational': return F(231)-raw
    if mode=='floor': return F(231)-F(d*d//100//249)
    if mode=='nearest': return F(231)-F((2*d*d+24900)//(2*24900))
    raise ValueError(mode)

def song_period(d,mode):
    N=song_numerator(d,mode)
    P=F(656)-F(d*d,70400)
    assert P>0
    return N/P

def main():
    for s in range(0,FULL_LIMIT+1):
        I,M=jin_linear_full(s)
        assert 0<=I<=5 and 10<=M<=15
        for C in (30,35):
            for v in (F(1204),F(1258),F(1408)):
                U=M*(C-M)*2100/v
                K=I*(15-I)*4200/v
                assert 0<=K<U
    print('Jin linear continuation: all 1701 integer node distances exactly M=10+I, order of contacts PASS')
    for d in range(2401):
        nf=song_numerator(d,'floor')
        nn=song_numerator(d,'nearest')
        assert nf>=0 and nn>=0
        assert F(0)<=song_period(d,'floor')<=1
        assert F(0)<=song_period(d,'nearest')<=1
    assert isqrt(231*249*100)==2398
    assert song_numerator(2398,'rational')>0
    assert song_numerator(2399,'rational')<0
    assert song_numerator(2400,'rational')<0
    print('Song Ji Yuan all 0..2400: integer floor and nearest both nonnegative, rational breaks near edge PASS')
    print('d | exact N | floor N | nearest N | exact K/U | floor K/U')
    for d in range(2393,2401):
        e=song_numerator(d,'rational')
        f=song_numerator(d,'floor')
        n=song_numerator(d,'nearest')
        print(d,format(float(e),'.9f'),int(f),int(n),format(float(song_period(d,'rational')),'.9f'),format(float(song_period(d,'floor')),'.9f'))
    assert song_numerator(2395,'floor')==1 and song_numerator(2395,'nearest')==1
    assert song_numerator(2396,'floor')==1 and song_numerator(2396,'nearest')==0
    assert song_numerator(2398,'floor')==1 and song_numerator(2398,'nearest')==0
    assert song_numerator(2399,'floor')==0 and song_numerator(2399,'nearest')==0
    print('NEW discriminator: historical d around 2396-2398 separates floor vs nearest; d2399-2400 only eliminates fully rational; PASS')
    print('DO NOT infer original Yuan note author or Song arithmetic precision from this mathematical result alone.')

if __name__=='__main__':
    main()
