#!/usr/bin/env python3
"""历法推理38：宋史84赤道十二次宫界：历策等距、宿界映射、电子缺行负控。"""
from fractions import Fraction as F
NAMES=list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
RED=list(map(F,"25 7.25 11.25 9.2572 15.5 17 8.75 16.5 12 15 11.25 17.25 .5 10.5 33.25 2.5 13.75 6.75 17.25 18.75 17 12 9.25 16 5.75 6.25 19.25 10.5".split()))
P=sum(RED); L=F("15.2191")
START=sum(RED[:3])+7
# 原文《宋史》84赤道过宫11条；第七条“张宿”在两个电子转录中缺失。
PRINTED={0:("危",F("12.9616")),1:("奎",F("2.1498")),
2:("胃",F("4.0880")),3:("毕",F("8.2762")),
4:("井",F("10.4644")),5:("柳",F("5.1526")),
7:("轸",F("9.5290")),8:("氐",F("1.7172")),
9:("尾",F("4.1554")),10:("斗",F("4.8436")),
11:("女",F("3.0318"))}
def locate(x):
    x%=P
    for n,w in zip(NAMES,RED):
        if x<w:return n,x
        x-=w
    raise AssertionError("outside printed 28 mansions")
def main():
    assert P==F("365.2572")
    # 不读目标表作参数调整：原文虚七+历策得到恒定+3秒。
    errors=[]
    for j,(n,v) in PRINTED.items():
        pred=locate(START+(2*j+1)*L)
        assert pred[0]==n
        errors.append(pred[1]-v)
    assert set(errors)=={F("0.0003")}
    # 仅用第一行反推显示零点修正；其余10行真正留出。
    offset=PRINTED[0][1]-locate(START+L)[1]
    assert offset==F("-0.0003")
    for j,(n,v) in list(PRINTED.items())[1:]:
        assert locate(START+offset+(2*j+1)*L)==(n,v)
    missing=locate(START+offset+13*L)
    assert missing==("张",F("15.0908"))
    # 不能把“历策15.2191”偷换为公布赤道全周/24。
    residuals=[locate(START+F(2*j+1,24)*P)[1]-v
         for j,(n,v) in PRINTED.items()]
    assert residuals[0]==F("0.00025")
    assert residuals[-1]==-F("0.00085")
    print("P",P,"L",L,"spacing",2*L)
    print("11/11 common residual",errors[0],
          "10/10 holdout, missing predicted",missing)
    print("P/24 residual first/last",residuals[0],residuals[-1])
    print("PASS; +3 sec origin remains unverified, 张 is NOT manuscript-attested.")
if __name__=="__main__":main()
