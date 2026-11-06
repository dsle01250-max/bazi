#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推54L：1220撒马尔罕庚午里差、现代半影几何、金元30/35二次式反证。
E1 exact arithmetic; NASA/EclipseWise event numbers are E2 transcribed references.
NOT an ephemeris or historic observation interpreter. Standard library only.
"""
from decimal import Decimal as D, getcontext
getcontext().prec=40

DAY_FACTOR=D(5230)
LI_COEFF=D(4359)/D(10)/D(10000)
LI_CANDIDATE=D(20000) # Guo Jinsong 2021 conditional 20,000 li, NOT original distance measurement
SAMARKAND_LONG=D('66.96')
BEIJING_LONG=D('116.40')
NASA1220_PENUMBRA=D('0.9449')
NASA1220_UMBRA=D('-0.1015')
NASA1447_RATIO=D('80.5')/D('211.3')

def li_parts(li):
    return D(li)*LI_COEFF
def li_hours(li):
    return li_parts(li)/DAY_FACTOR*D(24)
def hms_to_seconds(clock):
    h,m,s=clock.split(':')
    return D(h)*D(3600)+D(m)*D(60)+D(s)

def ratio_q(m,q):
    m=D(m)
    return D(2)*(m-D(10))*(D(25)-m)/(m*(D(q)-m))

def main():
    assert li_parts(LI_CANDIDATE)==D('871.8')
    ldays=li_parts(LI_CANDIDATE)/DAY_FACTOR
    lhours=li_hours(LI_CANDIDATE)
    assert abs(lhours-D('4.0006118546845124283'))<D('1e-19')
    l_seconds=lhours*D(3600)
    long_diff=BEIJING_LONG-SAMARKAND_LONG
    true_h=long_diff/D(15)
    assert long_diff==D('49.44')
    assert true_h==D('3.296')
    residual_h=lhours-true_h
    assert abs(residual_h*D(60)-D('42.2767112810707457'))<D('1e-10')
    assert abs(l_seconds-D('14402.202676864244742'))<D('1e-10')
    # The 1/18 branch feeds nodal-phase *input*, not a final clock correction.
    node_input=li_parts(LI_CANDIDATE)/D(18)
    node_equiv_minutes=node_input/DAY_FACTOR*D(1440)
    assert abs(node_equiv_minutes-D('13.33537284894837476'))<D('1e-12')
    # Location-dependent *additive clock only* cannot change two duration differences.
    center=D(10000); ub_half=D(900); total_half=D(300)
    for shift in (D(0),li_parts(LI_CANDIDATE),-li_parts(LI_CANDIDATE)):
        u1=center-ub_half+shift; u4=center+ub_half+shift
        u2=center-total_half+shift; u3=center+total_half+shift
        assert u4-u1==D(1800) and u3-u2==D(600)

    # EclipseWise Espenak 1220-06-17: NASA-aligned geometry, JPL DE406
    # TD greatest 17:47:12.4, model DeltaT=670.1 -> UT1 17:36:02.3.
    td=hms_to_seconds('17:47:12.4')
    ut=td-D('670.1')
    assert ut==hms_to_seconds('17:36:02.3')
    sam_lmt=ut+SAMARKAND_LONG*D(240)
    assert sam_lmt==hms_to_seconds('22:03:52.7')
    p1=hms_to_seconds('15:21:16.1')+SAMARKAND_LONG*D(240)
    p4=hms_to_seconds('19:50:53.2')+SAMARKAND_LONG*D(240)
    assert p1==hms_to_seconds('19:49:06.5')
    assert p4==hms_to_seconds('24:18:43.6')
    assert NASA1220_PENUMBRA>D('.9') and NASA1220_UMBRA<0

    # 金史ordinary Q30; 金史四库 & 庚午元历 Q35,
    # plain *product* formulas, no explicit square root.
    assert ratio_q(D(10),D(30))==0
    assert ratio_q(D(15),D(30))==D(4)/D(9)
    assert ratio_q(D(15),D(35))==D(1)/D(3)
    for i in range(1001):
        m=D(10)+D(i)/D(200)
        assert ratio_q(m,D(35))<=D(1)/D(3)
        assert ratio_q(m,D(30))<=D(4)/D(9)
    assert NASA1447_RATIO>D(1)/D(3)
    assert NASA1447_RATIO<D(4)/D(9)
    # Q30 low mathematical root of ratio=NASA1447 within 10..15.
    low=D('13.8036565875357')
    assert abs(ratio_q(low,D(30))-NASA1447_RATIO)<D('1e-13')
    print('PASS 20k li hypothesis: parts',li_parts(LI_CANDIDATE),'days',ldays,
          'hours',lhours,'longitude residual_minutes',residual_h*60)
    print('PASS nodal-phase input: D/18 parts',node_input,'equiv minutes',node_equiv_minutes)
    print('PASS 1220 modern penumbral-only, Samarkand LMT greatest',sam_lmt,
          'P1',p1,'P4 next-day seconds',p4)
    print('PASS unrooted Jin/Yuan Q30 max 4/9; Q35 max 1/3; 1447 NASA ratio',NASA1447_RATIO)
    print('HOLD original 金/庚午 parameter input, historic eyewitness and Islamic transmission')

if __name__=='__main__':
    main()
