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



# ---- 127L新增：1184May27未参与拟合的半影月食外样本 ----
from decimal import Decimal

def julian_jdn(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def old_jdn_anchor():
    t=(BASE+1)*Y; m0=t-t%L; z=m0+13*L+L/2
    return julian_jdn(1181,12,23)-int(z//D)

def external_1184():
    # 金史21: 小滿q10 朒508、初率13.8940、日差0.19
    # 金史22: 月轉第18日，朒1479、益309
    t=(BASE+4)*Y; m0=t-t%L; z=m0+6*L+L/2
    assert int(z//D)+old_jdn_anchor()==julian_jdn(1184,5,27)
    q=int((z-t)//(Y/24)); age=(z-t)%(Y/24)
    day=int(age//D); rem=age%D
    moon_day=int((z%TURN)//D)+1
    assert (q,day,moon_day)==(10,11,18)
    sun=Q(508)-sum((Q('13.8940')+i*Q('.19') for i in range(day)),Q(0))
    sun-=(Q('13.8940')+day*Q('.19'))*rem/D
    moon=Q(1479)+Q(309)*(z%TURN%D)/D
    C=z+sun+Q(10,127)*moon
    k=int((C/HALF+Q(1,2))//1)
    r=C-k*HALF
    assert k==2379450280
    assert abs(float(sun)-339.83879158699807)<1e-9
    assert abs(float(moon)-1738.7014664627152)<1e-9
    assert abs(float(r)-5198.092418867527)<1e-9
    assert r>Q(5100) # 元本不发生月本影食；现代该事件只有半影
    return k,r,sun,moon

def classify(r):
    if abs(r)<=Q(1700):return 'T'
    if abs(r)<Q(5100):return 'P'
    return 'N' # no umbral eclipse, NOT no penumbral eclipse

def geometry(U,moon_arcsec,axis,modern):
    U=Decimal(U); M=Decimal(moon_arcsec)/Decimal(3600)
    s=Decimal(axis); mag=Decimal(modern)
    calc=(U+M-s)/(2*M)
    assert abs(calc-mag)<Decimal('0.001') # web source rounded inputs
    return U/M,calc

def run_127L():
    a=event(1182,6); b=event(1182,12); c=event(1183,6)
    h_k,h_r,sun,moon=external_1184()
    amin=(c['distance']-a['distance']-2*Q(1700))/13
    free_alpha=-(a['distance']+c['distance'])/2
    june_eps=(c['distance']-Q(1700))/13
    june_alpha=-Q(13,2)*june_eps
    dec_eps=2*(c['distance']-Q(1700))/13
    candidates={
        'unchanged':(Q(0),Q(0)),
        'free_anchor_boundary':(amin,free_alpha),
        'fixed_1182Jun':(june_eps,june_alpha),
        'fixed_1182Dec':(dec_eps,Q(0)),
    }
    print('NEW HOLDOUT 1184-05-27 Julian: q10 小滿, 月轉18')
    print('solar',float(sun),'moon',float(moon),'k',h_k,'raw r',float(h_r))
    for name,(epsilon,alpha) in candidates.items():
        projected=h_r+alpha-Q(h_k-b['index'],2)*epsilon
        classif=classify(projected)
        if name=='unchanged':
            assert classif=='N'
            assert h_r-Q(5100)>Q(98)
        else:
            assert classif=='P' # false umbral partial
            for ev in (a,b,c):
                rr=ev['distance']+alpha-Q(ev['index']-b['index'],2)*epsilon
                assert classify(rr)=='T'
        print(name,'epsilon',float(epsilon),'alpha',float(alpha),
              'r',float(projected),'class',classif,
              'umbral-partial-margin',float(Q(5100)-abs(projected)))
    # NASA/EclipseWise lunar/angular shadow-size physics; different from fixed Jin limit ratio.
    samples=[
        ('1183Dec', '0.7138','954.1','0.6072','0.70124'),
        ('1185Oct', '0.7462','983.2','0.7441','0.50394'),
        ('1184May', '0.6738','906.8','1.1230','-0.39169'),
    ]
    for name,U,m,s,modern in samples:
        ratio,calc=geometry(U,m,s,modern)
        assert Decimal('2.6')<ratio<Decimal('2.8')
        print('MODERN SHADOW',name,'U/M',ratio,'computed-mag',calc)
    # Only IF historical d is linear shadow-axis distance with fixed zero:
    # crossing d=1700 corresponds U-M, 5100 corresponds U+M => U/M = 2.
    assert (Q(5100)+Q(1700))/(Q(5100)-Q(1700))==2
    print('PASS 127L: Jin original N on 1184May, 3 repairs P (false umbral);')
    print('MODERN MAG IS NOT PROVEN STRICTLY IDENTICAL TO JIN FORMULA M.')
    print('HISTORICAL_JIN_EXECUTION remains UNKNOWN.')

if __name__=='__main__':
    main() # frozen 125L exact regression
    run_127L()
