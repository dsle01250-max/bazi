# GZ550 exact Fraction reproduction of actually executed blocks.
# Inputs transcribed from GZ549, GZ546, and current Song/Ming source check (Ming only here).
from fractions import Fraction as F
from bisect import bisect_right
C=F("365.2578");Q=F("91.31085");q=F("91.31055")
names=list("丑子亥戌酉申未午巳辰卯寅")
hosts=list("斗女危奎胃毕井柳张轸氐尾")
allh=list("箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾")
def fs(s):return list(map(F,s.split()))
cum=fs("9.57 33.21 40.19 51.55 60.5678 76.6978 95.1478 104.4878 122.2178 134.5378 150.0578 161.0078 177.3478 177.3978 187.6578 218.8678 221.0078 234.2578 240.5478 258.5478 278.7978 297.4478 310.1878 319.6278 335.8278 341.2478 347.4478 365.2578")
start=dict(zip(allh,[F(0)]+cum[:-1]))
local=fs("8.7554 37.6427 68.7216 10.2987 42.1776 71.8499 8.7234 37.6503 68.7192 10.2631 42.1857 71.8571")
j=[0,0,0,1,1,1,2,2,2,3,3,3]
mid=fs("3.37954868 1.881101 12.21788786 1.62837758 2.91010554 6.46146372 7.53172934 3.02395214 14.77253146 9.41244979 1.08683731 2.21447253")
rates=fs("1.047082 1.032134 1.014501 .993273 .975681 .960222 .9551 .970017 .987038 1.006979 1.026443 1.041911")
target=fs("3.7985 2.0891 12.801 1.7731 3.697 6.8047 8.3575 3.9094 15.4348 10.0599 1.1314 2.9791")
printed=fs("39.9922 20.1523 57.4777 14.5702 80.6507 35.7455 86.4581 91.2816 67.0965 64.2962 4.3414 73.387")
calc=[(a-b)/r*100 for a,b,r in zip(target,mid,rates)]
print("entry times",[(n,float(c),float(c-p),float((c-p)*864)) for n,c,p in zip(names,calc,printed)])
print("truncation",sum(F(c*10000//1,10000)==p for c,p in zip(calc,printed)))
print("mean abs ke",float(sum(abs(c-p) for c,p in zip(calc,printed))/12))
print("inverse boundary residual",[(n,float(b+r*p/100-t)) for n,b,r,p,t in zip(names,mid,rates,printed,target)])
# Use downstream worked example boundary input; do not force quadrant table equivalence.
B=[start[h]+d for h,d in zip(hosts,target)]
widths=[(B[(i+1)%12]-B[i])%C for i in range(12)]
assert all(x>0 for x in widths) and sum(widths)==C
print("bounds widths",[(n,float(b),float(w)) for n,b,w in zip(names,B,widths)])
print("half",[(names[i],float(B[i+6]-B[i]-C/2)) for i in range(6)])
for n,b,l,k in zip(names,B,local,j):
 print("local lift",n,[float(b-(F("4.6236") if n=="丑" else F("4.638"))-k*q0-l) for q0 in (q,Q,C/4)])
dayoffset=[8,36,66,99,131,162,191,221,253,286,318-0,346]
# 卯 is 88+94+94+42=318; preceding actual value 317.9638. 寅 346.
print("days",[(n,float(F(d)+a/100-F(".0796"))) for n,d,a in zip(names,dayoffset,calc)])
P=fs("10227.1792 3231.9684 6793.4432 6793.4432")
R=fs("28 8.848492 18.59910776 18.59910776")
phase=fs("4904.5708 2180.2664 2339.3454 5736.0670")
oldC=F("365.2564")
oldB=[x/28 for x in fs("374.1501 1176.6832 2036.5072 2952.0456 3854.8188 4695.4040 5487.7396 6290.2728 7150.0968 8065.6352 8968.4080 9808.9963")]
for n,p,r,t,sig in zip(["紫气","月孛","罗睺","计都"],P,R,phase,[1,1,-1,-1]):
 x=(sig*t/r)%C
 i=(bisect_right(B,x)-1)%12;h=bisect_right([F(0)]+cum,x)-1
 nextb=B[(i+1)%12] if sig>0 else B[i]
 dt=((nextb-x)*sig%C)*r
 xnorm=(sig*t*C/p)%C
 xold=(sig*t/r)%oldC;oi=(bisect_right(oldB,xold)-1)%12
 on=oldB[(oi+1)%12] if sig>0 else oldB[oi]
 odt=((on-xold)*sig%oldC)*r
 print("conditional four others",n,float(x),allh[h],float(x-start[allh[h]]),names[i],names[(i+sig)%12],float(dt),float(xnorm-x),float(odt),float(dt-odt))
# Time-to-boundary is a frozen-boundary sensitivity calculation, NOT actual future ingress.
# Four-others year label is unresolved and periods imply old C; joint use is a conditional interface.
# No modern observations or fitted parameters. No native integer day rates reconstruction.
