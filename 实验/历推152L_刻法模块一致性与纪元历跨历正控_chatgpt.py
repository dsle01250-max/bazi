#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推152L：《宋史》卷77刻法同历两模块冲突及卷79跨历正控。
仅E1精确分数；古本文字仍要求逐字影印校勘。
原文参见：
https://zh.wikisource.org/wiki/宋史/卷077  （步发敛刻法1303，步晷漏1203）
https://zh.wikisource.org/wiki/宋史_(四庫全書本)/卷077  （晷漏刻法1202，电子文本）
https://zh.wikisource.org/wiki/宋史/卷079  （纪元历卷79，另一个日法）
https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_027_(1700-1725).djvu/37
https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_027_(1700-1725).djvu/42
"""
from fractions import Fraction as F

def euclidean_time_from_sunrise(day_small, *, d=12030, chen=2005, k=1203):
    """原'倍小余，辰法除辰数；不满五因，刻法除刻数'的代数译文。
    返回辰、刻、刻分；不处理命起子正/子初的文字锚点与舍位。
    """
    assert 0 <= F(day_small) < F(d)
    t=F(day_small)
    qchen, rchen=divmod(2*t, F(chen))
    qke, rke=divmod(5*rchen,F(k))
    return int(qchen), int(qke),rke

def expression_in_100_ke(tup,k,*, chen_ke=F(25,3)):
    chen,kec,rem=tup
    return chen*chen_ke+kec+rem/F(k)

def verify():
    D=F(12030)
    CORRECT=F(1203)
    assert D/F(12)==F(2005,2)==F('1002.5')
    assert D/F(6)==2005
    assert F(10)*D/100==CORRECT
    # 两模块电子异文分别保留1303（发敛）与1202或1203（晷漏）
    for suspect in (F(1202),F(1303)):
        assert suspect!=CORRECT
        assert F(10)*D/suspect!=100
    # 《步晷漏》辰刻/昏明/百刻三重同一K=1203。
    assert F(3)*F(401)==CORRECT
    assert (F(10)*F(1203,4)-F(1203,2))/2==CORRECT
    assert F(8)+F(401,1203)==F(25,3)
    assert (F(2)*CORRECT+F(1203,2))/10==F(1203,4)
    # 《步发敛》100刻/日的单位换算，端到端输入一日十分之一(10刻)。
    t=F(1203)
    good=expression_in_100_ke(euclidean_time_from_sunrise(t,k=1203),1203)
    bad_1303=expression_in_100_ke(euclidean_time_from_sunrise(t,k=1303),1303)
    bad_1202=expression_in_100_ke(euclidean_time_from_sunrise(t,k=1202),1202)
    assert good==10
    assert bad_1303!=10 and bad_1202!=10
    assert abs(float(bad_1303-10)-(-0.12790995139421846))<1e-12
    # 《宋史》卷79《纪元历》不同日法7290，刻法729，辰刻8余243，
    # 昏明分182.25/昏明刻2余364.5；跨历同一个泛函但参数不同。
    J=F(7290);K=F(729)
    assert 10*J/100==K
    assert 3*F(243)==K
    assert (10*F(729,4)-F(729,2))/2==K
    assert F(8)+F(243,729)==F(25,3)
    print("PASS Guantian D12030: D/12=1002.5; chen divisor 2005; integer K=1203")
    print("PASS 3 closures: day100刻, 辰刻8余401, 昏明分300.75/昏明刻2余601.5")
    print("PASS 发敛 t=0.1day output:")
    print(" K1203 =",float(good),"刻")
    print(" K1303 =",float(bad_1303),"刻; error",float(bad_1303-10))
    print(" K1202 =",float(bad_1202),"刻; error",float(bad_1202-10))
    print("PASS independent JiYuan D7290 K729, 辰刻8余243, 昏明分182.25")
    print("PHYSICAL-GLYPHS UNVERIFIED: 1303/1202/1203 electron transcriptions only")
    print("DAILY-100刻 conversion verified; historical manuscript error locus undecided")

if __name__=="__main__":
    verify()
