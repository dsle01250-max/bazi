#!/usr/bin/env python3
# coding: utf-8
"""历法推理40：宋84跨传本校勘矩阵、奎宿101度算子物理约束负控。
数值条件：黄赤修正C(d)=d(101-d)/1000（《宋史》卷79「与前历同」的数学释义）
其导数|C'|<=101/1000, 故每一宿连续H/R在[0.899,1.101]。
本条件并非绍熙1194年赤黄全度已由宋史卷84独立重建。
"""
from fractions import Fraction as F
from math import floor

SRC={
 '宋史普通电子卷84': {'奎':'1.3725','井':'9.4289','柳':'5.0027','赤道张':None},
 '宋史四库电子卷84': {'奎':'1.3725','井':'9.4189','柳':'5.0027','赤道张':None},
 '古今图书集成卷31印页':{'奎':'1.3725','井':'9.4189','柳':'5.0024','赤道张':None},
}
RED_MANSION_KUI=F('16.5') # 宋史卷79的奎赤宿幅；跨历元控制，非1194本年实测
RED_ENTRY_KUI=F('2.1498')
HUANG_ENTRY_KUI=F('1.3725')
RATE=F(101,1000)
HALF_QUARTER=F(1,8)


def bounds(red_width, delta=HALF_QUARTER):
    """If raw H changes at most rate*red_width, published quarter rounding
    error at most +/- .125 du. Return attainable published H/R bounds.
    """
    return (1-RATE-delta/red_width,1+RATE+delta/red_width)


def main():
    assert len(SRC)==3
    assert {v['奎'] for v in SRC.values()}=={'1.3725'}
    assert {v['井'] for v in SRC.values()}=={'9.4289','9.4189'}
    assert {v['柳'] for v in SRC.values()}=={'5.0027','5.0024'}
    assert all(v['赤道张'] is None for v in SRC.values())

    implied_ratio=HUANG_ENTRY_KUI/RED_ENTRY_KUI
    low,up=bounds(RED_MANSION_KUI)
    implied_full=implied_ratio*RED_MANSION_KUI
    min_huang=RED_MANSION_KUI*(1-RATE)-HALF_QUARTER
    assert implied_ratio == F(4575,7166)
    assert implied_ratio < low and min_huang-implied_full>F(4)
    # Any red width > 0.4797 historical du renders Kui's ratio impossible
    # under this derivative+quarter-rounding bound; 16.5 is far above.
    limiting_red=HALF_QUARTER/(1-RATE-implied_ratio)
    assert F('0.47')<limiting_red<F('0.49')
    # 1 -> 2 degree change (without manuscript) is only a sensitivity control.
    altered_ratio=F('2.3725')/RED_ENTRY_KUI
    assert altered_ratio>1+RATE and altered_ratio<up

    # Historical circumference from Song84, not fit to zodiac-entry targets.
    p84=F(4383090,12000)
    l=F('15.2191')
    assert p84==F('365.2575')
    assert 24*l-p84==F('0.0009')
    print('Transmission rows',SRC)
    print('Kui necessary H/R',float(implied_ratio),'required full H if R=16.5',float(implied_full))
    print('Under 101 change + quarter rounding H/R allowable',float(low),float(up))
    print('Minimum published H',float(min_huang),'shortfall in Kui',float(min_huang-implied_full))
    print('red-width threshold for impossibility',float(limiting_red))
    print('P84',float(p84),'24L-P84',float(24*l-p84))
    print('PASS: conditional mismatch is >=4 ancient degrees of inferred full Huang width')

if __name__=='__main__': main()
