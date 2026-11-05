#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《算曜直章》上元1501年与《九执历》657/714的受控整数模型。
只检数学，不宣称501 OCR或古历所有算位已经校定。
"""
from math import floor
def model(years, c):
    ordinary=12*years
    leaps=(7*ordinary+132)//228
    n=30*(ordinary+leaps)
    omitted,r=divmod(11*n+c,703)
    return {"ordinary":ordinary, "leaps":leaps, "months":ordinary+leaps,
            "tithi":n, "omitted":omitted, "r":r,"days":n-omitted,
            "weekday_mod7":(n-omitted)%7}
def jdn_julian(y,m,d):
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083
def main():
    assert (1501,1444,57)==(79*19,76*19,3*19)
    assert model(1501,501)["months"]==18565
    assert model(1444,501)["months"]==17860
    assert model(1501,501)["tithi"]-model(1444,501)["tithi"]==21150
    expected={169:(527416,548236,20820,677),
              429:(527416,548235,20819,234),
              501:(527416,548235,20819,306),
              598:(527416,548235,20819,403),
              620:(527416,548235,20819,425)}
    for c,(a,b,d,r) in expected.items():
        x,y=model(1444,c),model(1501,c)
        assert (x["days"],y["days"],y["days"]-x["days"],y["r"])==(a,b,d,r)
    assert jdn_julian(714,6,21)==1982018
    assert jdn_julian(714,6,21)%7==3 # Thu, weekday Monday=0
    print("PASS: 1501=79×19, 1444=76×19, 57=3×19")
    print("PASS: 79章=18565月、556950平tithi；57年差705月/21150平tithi")
    print("PASS: 501和其他多种候选都可给20819差日，余数识别不唯一")
    print("PASS: 官方714五月初五儒略日期星期四，仅作外部正控")
    print("HOLD: 原本501/余数算位/历元日界未核，不做古法实际星期预测")
if __name__ == "__main__":
    main()
