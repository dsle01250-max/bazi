#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""大衍历推理30：全周余量守恒裁约假说及独立月离八组大分负控。
Historical texts: 舊唐書卷34; 新唐書卷028上.
Rounding allocation is a MODERN candidate, not a proven Tang method.
No external packages; no fitted parameters from Yellow target values.
"""
from fractions import Fraction as F
from math import floor
PERIOD=F(4441519,12160)
XU=F(3119,12160)
ORDER=list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
RED=list(map(F,[26,8,12,10,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17,12,9,15,5,5,18,11]))
RED[3]+=XU
YELLOW=list(map(F,["23.5","7.5","11.25","10","17.75","17.25","9.75",
"17.5","12.75","14.75","11","16.25","1","9.25","30","2.75",
"14.25","6.75","18.75","19.25","18.75","13","9.5","15.75","5","4.75","17","10.25"]))
assert len(ORDER)==len(RED)==len(YELLOW)==28
assert sum(RED)==PERIOD and sum(YELLOW)==F(1461,4)

def correction(t):
    t%=PERIOD; q=PERIOD/4; sector=int(t//q); rem=t-sector*q
    d=min(rem,q-rem,F(45)); whole=min(9,int(d//5))
    numerator=sum((12-i)*5 for i in range(whole))
    if whole<9:numerator+=(12-whole)*(d-5*whole)
    value=F(numerator,120)
    return value if sector%2==0 else -value

def get_raw(winter_dou):
    pos=-F(winter_dou)
    widths=[]
    for width in RED:
        widths.append(width-correction(pos+width)+correction(pos))
        pos+=width
    assert sum(widths)==PERIOD
    return widths

def nearest(x, quantum):
    return floor(x/quantum+F(1,2))*quantum

def constrained(raw, quantum=F(1,4)):
    """Largest fractional remainder allocation preserving nearest full sum.
    Uses only raw values, quantum and period; NEVER target Yellow table.
    """
    base=[floor(x/quantum)*quantum for x in raw]
    need=int((nearest(sum(raw),quantum)-sum(base))/quantum)
    ranks=sorted(range(len(raw)),
        key=lambda i:(raw[i]/quantum-floor(raw[i]/quantum),-i),reverse=True)
    assert 0<=need<=len(raw)
    output=base[:]
    for i in ranks[:need]:output[i]+=quantum
    return output,need,ranks

def compare(winter):
    raw=get_raw(winter)
    independent=[nearest(x,F(1,4)) for x in raw]
    distributed,units,ranking=constrained(raw)
    hits1=sum(a==b for a,b in zip(independent,YELLOW))
    hits2=sum(a==b for a,b in zip(distributed,YELLOW))
    changed=[(ORDER[i],independent[i],distributed[i])
             for i in range(28) if independent[i]!=distributed[i]]
    return hits1,hits2,independent,distributed,raw,units,ranking,changed

def independent_moon_test():
    # 旧唐卷34 月离术：四象约转终日及余；七/十四/二十一/二十八日初末。
    historic=[(2701,8),(339,1),(2363,7),(677,2),
              (2024,6),(1016,3),(1686,5),(1354,4)]
    full=[F(n*9,3040) for n,_ in historic]
    reported=[v for _,v in historic]
    naive=[nearest(x,F(1)) for x in full]
    floor_only=[floor(x) for x in full]
    apportioned,units,ranks=constrained(full,F(1))
    assert naive==reported==apportioned
    assert sum(floor_only[i]==reported[i] for i in range(8))==4
    assert units==4
    assert all(historic[i][0]+historic[i+1][0]==3040 and
               reported[i]+reported[i+1]==9 for i in (0,2,4,6))
    # Same work retains intermediate 1/4 part (少) in one lunar phase.
    assert F(89773,4)-7*3040==F(4653,4)  # 1163 + 1/4
    assert F(1110343,24)-15*3040==F(15943,24)  # 664 + 7/24
    return units

def main():
    independent_moon_test()
    print("Moon holdout: 8/8 nearest and conserved allocation; floor 4/8; carry phase exact.")
    a,b,n,c,raw,need,rank,changed=compare(F(10))
    assert (a,b)==(27,28) and sum(n)==F(731,2) and sum(c)==F(1461,4)
    assert changed==[("娄",F(13),F(51,4))]
    assert c==YELLOW and need==13
    can=[]
    for i in range(28):
        before=(n[i]-raw[i])**2
        after=(n[i]-F(1,4)-raw[i])**2
        can.append((after-before,i))
    can.sort()
    assert [ORDER[can[0][1]],ORDER[can[1][1]]]==["娄","室"]
    print("Tang Dou10: independent 27/28 sum365.50; conserved 28/28 sum365.25.")
    print("Single change:",changed,
          "best/second square-error penalty:",float(can[0][0]),float(can[1][0]))
    for winter,expected in [(F(19,2),(28,28)),(F(10),(27,28)),
                            (F('10.484457236842106'),(25,26)),
                            (F(9),(26,26)),(F(11),(24,24))]:
        result=compare(winter)
        assert result[:2]==expected,(winter,result[:2])
        print("WINTER",float(winter),"nearest",result[0],"/28",
              "conserved",result[1],"/28")
    phases=[F(k,10) for k in range(90,111)
            if compare(F(k,10))[1]==28]
    assert phases==[F(k,10) for k in range(92,102)]
    print("0.1-du phase grid matches:",float(phases[0]),"to",float(phases[-1]))
    print("PASS; 28/28 source-conditional mathematical fit, not historical proof.")
if __name__=="__main__":main()
