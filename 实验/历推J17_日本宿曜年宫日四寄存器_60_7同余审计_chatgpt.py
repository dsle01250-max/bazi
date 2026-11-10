#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J17 standard library modular controls; no historical epoch asserted."""
GAN="甲乙丙丁戊己庚辛壬癸"
ZHI="子丑寅卯辰巳午未申酉戌亥"
C=[GAN[i%10]+ZHI[i%12] for i in range(60)]
W=["月","火","水","木","金","土","日"]
def verify():
    a,b=165428,222245
    x,y=C.index("戊申"),C.index("丙午")
    assert (x,y)==(44,42)
    assert (a%60,b%60)==(8,5)
    assert C[(x-a)%60]=="庚子" and C[(y-b)%60]=="辛丑"
    assert (y-x)%60==58 and (b-a)%60==57
    epoch_jdn=1962168  # only conditional Julian 660-02-15
    assert W[epoch_jdn%7]=="土"
    assert (a%7,b%7)==(4,2)
    assert W[(epoch_jdn+a)%7]=="水"
    assert W[(epoch_jdn+b)%7]=="月"
    assert ((y-x)-((b+1)-(a+1)))%60==1
    print("PASS: era-ganzhi constraints 庚子 vs 辛丑 (one day); conditional weekday Wednesday/Monday")
if __name__=="__main__":verify()
