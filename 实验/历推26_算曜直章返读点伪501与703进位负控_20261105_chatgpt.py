#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《算曜直章》日本汉文返读点解析防错与703进位模型自检。
ARC转录仍有OCR风险；这是精确指定的微型校勘实例，不是通用OCR或kundoku全解析器。
"""
def model(years, c, ordinary_month_offset=0, tithi_offset=0):
    ordinary=12*years+ordinary_month_offset
    leap=(7*ordinary+132)//228
    N=30*(ordinary+leap)+tithi_offset
    q,r=divmod(11*N+c,703)
    return {"N":N,"r":r,"q":q,"D":N-q,"weekday":(N-q)%7}
def run():
    # 返读点（括号内不是正文），基于同页平行句型人工分离
    parsed = {
        "加二差五百一": ("加差五百",500),
        "以二十二ニ乘": ("以十二乘",12),
        "以二三十一ヲ乗": ("以三十乘",30),
        "以二七百三ニ除": ("以七百三除",703),
    }
    assert parsed["加二差五百一"][1] == 500
    assert parsed["以二三十一ヲ乗"][1] == 30
    # c=321是强制同寄存器反解，不是已见古文常数
    assert (model(1444,321)["r"], model(1501,321)["r"])==(169,126)
    assert (model(1444,500)["r"], model(1501,500)["r"])==(348,305)
    for y in (1444,1501):
        assert model(y,321)["D"]==model(y,500)["D"]
    assert model(1501,500)["D"]-model(1444,500)["D"]==20819
    # 错误把末端返读点「一」读作+1，造成每703个平tithi输入1个跳日
    divergent=[n for n in range(703) if n-(11*n+500)//703 != n-(11*n+501)//703]
    assert divergent == [274],divergent
    m500,m501=model(1501,500,3,10),model(1501,501,3,10)
    assert (m500["N"],m500["r"],m500["D"])==(557050,702,548334)
    assert (m501["N"],m501["r"],m501["D"])==(557050,0,548333)
    print("PASS: 「加二差五百一」=返读点二一+五百；不能误读501")
    print("PASS: 模型中c321与c500余数不同但整日可能相同")
    print("PASS: 错误c501仅在N≡274(mod703)造成整数日差")
    print("HOLD: 原书高清字形、228、上元月日及古历余数寄存器须校")
if __name__ == "__main__":
    run()
