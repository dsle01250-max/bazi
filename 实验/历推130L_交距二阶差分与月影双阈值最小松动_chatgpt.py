#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推130L：金史月食模块剥离。只在现存电子史文模型内作数学反事实。
标准库Fraction；无NASA食分数值拟合；不代表金廷历史执行版。
"""
from fractions import Fraction as F
D,Y,L=F(5230),F(1910224),F(154445)
BASE=88639656
TURN,NODE=F("144110.6066"),F("142319.9368")
H=NODE/2
OLD_T,OLD_U=F(1700),F(5100)
OLD_MOON_COEF=F(10,127)
REF=2379450241
# q: sign(朒+1,朓-1), initial integral magnitude, first daily rate, daily rate difference
SOLAR={
 7:(1,F(911),F("3.8576"),F(".2245")),
 8:(1,F(828),F("7.3359"),F(".2159")),
 10:(1,F(508),F("13.8940"),F(".19")),
 19:(-1,F(911),F("3.8576"),F(".2245")),
 20:(-1,F(828),F("7.3359"),F(".2159")),
 22:(-1,F(508),F("13.8940"),F(".19")),
 23:(-1,F(276),F("16.7852"),F(".19")),
}
# md: sign, integral magnitude at row beginning, within-day loss/add rate
MOON={
 1:(-1,F(0),F(513)), 3:(-1,F(982),F(411)),
 6:(-1,F(1968),F(141)), 9:(-1,F(2085),-F(164)),
 13:(-1,F(884),-F(481)), 18:(1,F(1479),F(309)),
 21:(1,F(2124),F(27)), 24:(1,F(1870),-F(278)),
}
SAMPLES={
 "1184May":(1184,6,10,18,"N+"),"1186Apr":(1186,4,7,9,"T"),
 "1186Sep":(1186,10,19,21,"T"),
 "1183Dec":(1183,12,23,6,"P+"),
 "1185Oct":(1185,10,19,24,"P-"),
 "1184Oct":(1184,11,20,1,"N-"),
 "1184Nov":(1184,12,22,3,"N+"),
 "1185Apr":(1185,4,8,13,"P-"),
}
def direct(year,n,expect_q,expect_md):
 t=(BASE+year-1180)*Y
 z=t-t%L+n*L+L/2
 q=int((z-t)//(Y/24))
 age=(z-t)%(Y/24)
 days=int(age//D); rem=age%D
 sg,start,rate,diff=SOLAR[q]
 ss=start-sum((rate+i*diff for i in range(days)),F(0))-(rate+days*diff)*rem/D
 md=int((z%TURN)//D)+1
 ms,base,change=MOON[md]
 mr=z%TURN%D
 if md==21:
  assert mr<F(3483)
  mm=base+change*mr/F(3483) # 第21日原表特殊首段
 else:
  mm=base+change*mr/D
 S=sg*ss
 M=ms*mm
 c=z+S+OLD_MOON_COEF*M
 k=int((c/H+F(1,2))//1)
 r=c-k*H
 assert (q,md)==(expect_q,expect_md),((q,md),(expect_q,expect_md))
 return dict(k=k,r=r,S=S,M=M)
def june(year):
 t=(BASE+year-1180)*Y
 z=t-t%L+6*L+L/2
 age=(z-t)%(Y/24)
 days=int(age//D);rem=age%D
 md=int((z%TURN)//D)+1;mr=z%TURN%D
 if year==1182:
  assert md==26
  s=sum((F("19.4864")-i*F(".19") for i in range(days)),F(0))
  s+=(F("19.4864")-days*F(".19"))*rem/D
  S=-s;M=F(1224)-F(438)*mr/D
 else:
  assert year==1183 and md==22
  s=F(276)-sum((F("16.7852")+i*F(".19") for i in range(days)),F(0))
  s-=(F("16.7852")+days*F(".19"))*rem/D
  S=s;M=F(2140)-F(86)*mr/D
 c=z+S+OLD_MOON_COEF*M
 k=int((c/H+F(1,2))//1)
 return dict(k=k,r=c-k*H,S=S,M=M)
E={"1182Jun":june(1182),"1183Jun":june(1183)}
for label,(year,n,q,md,truth) in SAMPLES.items():
 E[label]=direct(year,n,q,md)
assert [(E[x]['k']) for x in ['1182Jun','1183Jun','1184May','1186Apr']]==[
 2379450228,2379450254,2379450280,2379450330]
assert abs(float(E['1182Jun']['r'])+1612.710902110477)<1e-8
assert abs(float(E['1183Jun']['r'])-1859.578010852692)<1e-8
assert abs(float(E['1184May']['r'])-5198.092418867527)<1e-8
assert abs(float(E['1186Apr']['r'])+317.8402060381255)<1e-8
assert abs(float(E['1184Oct']['r'])+6594.072124673)<1e-6
assert abs(float(E['1184Nov']['r'])-5806.086760723)<1e-6
A,B,C,D0=[E[x] for x in ["1182Jun","1183Jun","1184May","1186Apr"]]
K=C["r"]-2*B["r"]+A["r"]
Km=C["M"]-2*B["M"]+A["M"]
Ks=C["S"]-2*B["S"]+A["S"]
assert K<0 and Km<0 and Ks<0
# 月转“朓减朒加”正系数不能救；只论旧k局部线性模型
dmoon=-K/Km
new_coeff=OLD_MOON_COEF+dmoon
assert dmoon<-OLD_MOON_COEF and new_coeff<0
# C处于B、D半交终区间内部，且若月转有效系数非负，则C无法移动到负向不食支
wD=F(C["k"]-B["k"],D0["k"]-B["k"]);wB=1-wD
R0=C["r"]-wB*B["r"]-wD*D0["r"]
Rm=C["M"]-wB*B["M"]-wD*D0["M"]
assert Rm>0 and -OLD_T+R0-OLD_MOON_COEF*Rm>-OLD_U
# 单太阳全局系数：在正向N支至少要求把其1倍系数反向超过5倍；负向N支另检
dsun=-K/Ks
assert 1+dsun<0
# 反事实T-only：只放宽既限，古340分母与外限仍不动（破坏古十等分）
T_only=(OLD_U-K)/3
assert T_only>OLD_T
# U-only：只减小本影界，也破坏十等分
U_only=3*OLD_T+K
assert U_only<OLD_U
# 与古十等分算术一致的一参“同向平移”：T'=1700+shift, U'=5100+shift, U'-T'=3400
shift=-K/2
T_edge=OLD_T+shift
U_edge=OLD_U+shift
alpha_edge=-(A["r"]+B["r"])/2
eps_edge=(B["r"]-A["r"]-2*T_edge)/13
def projected(name,alpha,eps):
 e=E[name]
 return e["r"]+alpha-F(e["k"]-REF,2)*eps
assert projected("1182Jun",alpha_edge,eps_edge)==-T_edge
assert projected("1183Jun",alpha_edge,eps_edge)==T_edge
assert projected("1184May",alpha_edge,eps_edge)==U_edge
# 数学最小量只是在接触面上，构造非零裕度的严格可行见证
delta=F(70)
T2,U2=OLD_T+delta,OLD_U+delta
margin=F(1)
alpha=-(A["r"]+B["r"])/2
eps=(B["r"]-A["r"]-2*(T2-margin))/13
CHECK={"1182Jun":"T","1183Jun":"T","1184May":"N",
       "1186Apr":"T","1186Sep":"T","1183Dec":"P","1185Oct":"P",
       "1184Oct":"N","1184Nov":"N","1185Apr":"P"}
def kind(r):
 d=abs(r)
 return "T" if d<=T2 else "P" if d<U2 else "N"
for name,truth in CHECK.items():
 assert kind(projected(name,alpha,eps))==truth,(name,float(projected(name,alpha,eps)))
assert projected("1184May",alpha,eps)>U2
assert abs(projected("1182Jun",alpha,eps))<T2
assert abs(projected("1183Jun",alpha,eps))<T2
# g缩放T'=1700g,U'=5100g保持U'=3T'，任意g>0正向N同三点K<0矛盾
# 负向N由C位于B和D的交点序之间、R0>0排除：C' >=-T'+R0 > -3T'.
assert R0>0
def main():
 print("K=",float(K),"K_moon=",float(Km),"K_sun=",float(Ks))
 print("moon_coefficient_delta_required",float(dmoon),"new coefficient",float(new_coeff))
 print("solar_coefficient_delta_for_C_positive",float(dsun),"effective solar coeff",float(1+dsun))
 print("U_only_min_change=",float(U_only-OLD_U),"T_only_min_change=",float(T_only-OLD_T))
 print("coupled_thresholds minimum shift=",float(shift),"thresholds=",float(T_edge),float(U_edge))
 print("strict witness: threshold shift=70, alpha=",float(alpha),"epsilon=",float(eps))
 for name,truth in CHECK.items():
  e=E[name]
  val=projected(name,alpha,eps)
  print(name,truth,"k=",e["k"],"r0=",float(e["r"]),"newr=",float(val),"pred=",kind(val))
 print("PASS: exact Fraction E1; thresholds and sign-reversing coefficients are counterfactual; Jin court original UNKNOWN")
if __name__=="__main__":main()
