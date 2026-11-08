#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推115L: 1182-12-11金历月全食四路前向负控
仅用《金史》21/22与97—106L已冻结常数。EclipseWise的UT1在计算完古历后比较。
并非四个古本；M=10 是负控，M=10+I 是条件连续延拓。
"""
from fractions import Fraction as F
D=F(5230); Y=F(1910224); L=F(154445); BASE=88639656
TURN=F(1441106066,10000); NODE=F(1423199368,10000)
LONGITUDE=F(116*60+20,60)  # 中都假设经度，不是古历原参考点已证

def jdn_jul(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def clock(u):
    s=float(u*86400/D)
    return f"{int(s//3600)%24:02d}:{int(s%3600//60):02d}:{s%60:06.3f}"

def compute():
    # 1181冬至月经望1181-12-23戊子，是旧105L干支锚；未以1182现代天文反标定。
    t_anchor=(BASE+1)*Y
    m_anchor=t_anchor-t_anchor%L
    old_full=m_anchor+13*L+L/2
    assert old_full%D==F(2045,2)
    offset=jdn_jul(1181,12,23)-int(old_full//D)
    t=(BASE+2)*Y; m0=t-t%L; mean=m0+12*L+L/2
    assert (int((mean-t)//(Y/24))%24)==23  # 大雪
    assert int((mean%TURN)//D)+1==10       # 月转第十日
    assert int(mean//D)+offset==jdn_jul(1182,12,12)
    elapsed=(mean-t)%(Y/24)
    n=int(elapsed//D); r=elapsed%D
    sun=F(276)-sum((F('16.7852')+i*F('0.19') for i in range(n)),F(0))
    sun-=(F('16.7852')+n*F('0.19'))*r/D
    moonx=mean%TURN%D
    moon=F(1921)-F(258)*moonx/D  # 第十日朓1921、损258
    v=F(1271)
    signed=-sun-moon
    node=(mean%NODE-sun-F(10,127)*moon)%NODE
    near=min(node,abs(node-NODE/2),NODE-node)
    assert 0<=near<1700
    I=(1700-near)/340
    M=10+I
    fan=mean%D+F(1337)*signed/v
    assert 0<fan<D/4  # 卯前，原文夜间模块，非白昼外推
    peak=fan+4*fan**2/F(100000)
    assert F('4.29')<I<F('4.30')
    assert F(1136)<peak<F(1137)
    # EclipseWise UT1 原始接触表，日期1182-12-11（儒略历）
    def secs(h,m,s): return F(h)*3600+F(m)*60+F(str(s))
    ut={
        '初亏': secs(19,37,'34.5'), '食既': secs(20,41,'13.8'),
        '食甚': secs(21,32,'29.7'), '生光': secs(22,23,'44.7'),
        '复圆': secs(23,27,'23.2'),
    }
    modern={k:(z+LONGITUDE*240)%86400 for k,z in ut.items()}
    assert modern['食甚']==F('19069.7')
    modern_U=(ut['复圆']-ut['初亏'])/60
    modern_K=(ut['生光']-ut['食既'])/60
    assert F('229.8')<modern_U<F('229.9')
    assert F('102.5')<modern_K<F('102.6')
    print('E1 FROZEN: meanrem',float(mean%D),'sun',float(sun),'moon',float(moon))
    print('node-near',float(near),'I',float(I),'M10+I',float(M),
          'peak',float(peak),clock(peak))
    print('EclipseWise UT1 -> assumed Zhongdu LMT peak',
          float(modern['食甚']),'residual sec',
          round(float(peak*86400/D-modern['食甚']),3))
    outputs={}
    for label,mag in [('M=10+I',M),('M=10',F(10))]:
        for C in (30,35):
            U=mag*(C-mag)*2100/v
            K=I*(15-I)*4200/v
            assert U>K>0
            contacts={
                '初亏':peak-U,'食既':peak-K,'食甚':peak,
                '生光':peak+K,'复圆':peak+U
            }
            diffs={k:(z*86400/D-modern[k]) for k,z in contacts.items()}
            whole=U*2880/D; total=K*2880/D
            mae=sum((abs(z) for z in diffs.values()),F(0))/5
            outputs[label,C]=(whole,total,mae)
            print(label,C,'U_min',round(float(whole),6),
                  'K_min',round(float(total),6),
                  'err_U_min',round(float(whole-modern_U),6),
                  'err_K_min',round(float(total-modern_K),6),
                  'five_MAE_s',round(float(mae),3))
            print('  five_LMT',[(k,clock(v),round(float(diffs[k]),2))
                                for k,v in contacts.items()])
    assert len({v[1] for v in outputs.values()})==1
    assert abs(outputs['M=10',35][0]-modern_U)<F(5)
    assert abs(outputs['M=10',35][0]-modern_U)<abs(outputs['M=10+I',30][0]-modern_U)
    print('PASS; source-era glyphs/actual Jin time origin UNKNOWN; no historical version verdict')

if __name__=='__main__':
    compute()
