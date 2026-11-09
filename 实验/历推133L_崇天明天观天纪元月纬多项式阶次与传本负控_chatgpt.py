#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推133L：前代/旁系月纬算子的结构负控 (Fraction, standard library).
E1: 宋《纪元历》两级变换具有非零四次项，区别崇天/明天/观天的
分段二次或二次+线性操作骨架。E2: 宋史072/073/075/078/080/084电子本。
不得在未恢复各历完整度分/归一化输入前把不同历的数值输出当物理月纬互检。
不得由此证明1106年首创、直接宋→金→元传播或绝对历史日历精度。
"""
from fractions import Fraction as Q

def add(a,b):
    z=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a): z[i]+=x
    for i,x in enumerate(b): z[i]+=x
    return trim(z)
def mul(a,b):
    z=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return trim(z)
def scale(a,r):
    return trim([x*r for x in a])
def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def evalp(a,x):
    return sum((v*x**i for i,v in enumerate(a)),Q(0))

X=[Q(0),Q(1)]
# 宋《纪元历》1106，卷80；金元相同连续多项式的分数核(但Q/H略异)。
def jiyuan_poly(q):
    h=2*q
    # y=x-x*(q-x)/500 = (1-q/500)x + x^2/500.
    correction=scale(mul(X,[q,-Q(1)]),Q(1,500))
    y=add(X,scale(correction,-1))
    beta=scale(mul(y,add([h],scale(y,-1))),Q(1,1375))
    return y,beta

jiyuan_Q=Q("90.9486")
jin_Q=Q("90.9484")
y,p4=jiyuan_poly(jiyuan_Q)
_,p4jin=jiyuan_poly(jin_Q)
assert len(p4)-1==4
assert p4[-1]==-Q(1,343750000)   # universal, independent of Q/H
assert p4jin[-1]==p4[-1]
assert evalp(p4,Q(45))==Q(130982804325621,31250000000000)

# 先前宋历原文的角度差运算都是单个二次乘积及分段校正。
# 崇天(宋史073): z*(1010-5*z)/84 +/− t*(half_q-t)/40;
# 明天(宋史075): t*(111.37-t)并退位半之;
# 观天(宋史078): x*(H-x)进位/128的泛差, 再初末限二因退位;
# 下列只检查多项式次数，不冒充完整文义/古刻舍位/统一单位的物理值。
old_family={
 "chongtian_part1":scale(mul(X,add([Q(1010)],scale(X,-5))),Q(1,84)),
 "chongtian_part2":scale(mul(X,add([Q("45.47")],scale(X,-1))),Q(1,40)),
 "mingtian":scale(mul(X,add([Q("111.37")],scale(X,-1))),Q(1,2)),
 "guantian_fan":scale(mul(X,add([Q("181.88")],scale(X,-1))),Q(10,128)),
 "guantian_segment":scale(X,Q(2,10)),
}
for n,p in old_family.items():
    assert len(p)-1<=2,(n,p)
    print(n,"degree",len(p)-1,"raw-normalization-pending")
assert p4[-1]!=0

# 版本—年代判别：唐《大衍历》分限增损不同直接运算形式，尚无500/1375古核证人；
# 南宋《统天历》(宋史84)明确“法同前历，此不载”，不能双计独立传本。
chronological=[
 (728,"唐大衍","分限增损","NOT_SAME_OPERATORS_OBSERVED"),
 (1024,"宋崇天","两项分段二次","NOT_SAME_OPERATORS_OBSERVED"),
 (1064,"宋明天","分段二次","NOT_SAME_OPERATORS_OBSERVED"),
 (1092,"宋观天","泛差二次＋初末限线性","NOT_SAME_OPERATORS_OBSERVED"),
 (1106,"宋纪元","两级合成四次","EXACT_CORE_PRESENT"),
 (1199,"南宋统天","法同前历、此不载","NOT_INDEPENDENT_ATTESTATION"),
]
assert [y for y,_,_,_ in chronological]==sorted(y for y,_,_,_ in chronological)
assert all(v!="EXACT_CORE_PRESENT" for y,_,_,v in chronological if y<1106)
print("Chronology:",chronological)
for x in (Q(0),Q(15),Q(30),Q(45)):
    a=evalp(p4,x);b=evalp(p4jin,x)
    print("common-angle",float(x),"Jiyuan",float(a),"Jin/Yuan",float(b),"delta",float(b-a))
print("Quartic coefficient",p4[-1])
print("PASS: older checked operation types differ, new 500/1375 double stage has nonzero quartic.")
print("SCOPE: known electronic passages only; missing branch/early original folios cannot prove invention or transmission.")
if __name__=="__main__":
    pass
