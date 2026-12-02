# GZ562 actual Python blocks consolidated. Not separately CLI-run after upload.
from fractions import Fraction as F
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
import swisseph as s
U=10590; Y=F(3867940,U); C=F("3868065.02")/U; A=97556360; P=F("125.02")/U
names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
r=list(map(F,[12,9,15,5,5,18,11,26,8,12,10,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17]));r[10]+=C-365
h=list(map(F,"13 9.5 15.5 5 4 17 10 23.75 7.5 11.5 10.0064 17.75 17 9.25 17.5 12.75 14.75 11 16 1 9.25 30 2 14 7 18.75 19.25 18".split()))
print(float(Y),float(C),float(P),float(sum(r)),float(sum(h)),[float(sum(h[i:i+7])) for i in range(0,28,7)])
for a in [A-1,A,A+1]:
 z=(128-a*P)%C
 print(a,float(z),float(z-sum(r[:7])),float(a*Y%60))
C0=float(C);Q=C0/4;Y0=float(Y)
R=np.r_[0,np.cumsum([float(v) for v in r])];H=np.r_[0,np.cumsum([float(v) for v in h])]
Z=float((128-A*P)%C)
def corr(x):
 u=x%C0;j=int(u//Q);d=u-j*Q;d=min(d,Q-d)
 return (-1 if j%2==0 else 1)*d*(125-d)/1200
def G(x):return x+corr(x-Z)
HG=np.array([G(x)-G(0) for x in R]);Zg=G(Z)-G(0)
print("generated",sum(np.diff(HG)),"winter",Zg-HG[7],"width MAE",np.mean(abs(np.diff(HG)-np.diff(H))))
print("rounded",sum(np.round(np.diff(HG)*4)/4),np.mean(abs(np.round(np.diff(HG)*4)/4-np.diff(H))))
mnames="冬至 大寒 雨水 春分 谷雨 小满 夏至 大暑 处暑 秋分 霜降 小雪".split()
hosts=list("斗女危奎胃毕井柳张轸亢尾")
v=np.array([5.84,5.92,15.49,2.04,1.53,5.96,8.40,5.28,12.23,4.93,4.46,.50])
delay=np.array([4,1,1,3,5,5,6,3,4,8,10,8]);d2=np.array([4,1,2,3,5,5,6,3,7,8,10,8])
sr=np.array([0,13568,21460,24287,21460,13567,0,-13368,-21460,-24287,-21460,-12368],float)/U
ss=np.array([0,13568,21460,24287,21460,13568,0,-13568,-21460,-24287,-21460,-13568],float)/U
tt=np.arange(12)*Y0/12;ix=np.array([names.index(i) for i in hosts])
def unwrap(x,period):return x[0]+(x-x[0])%period
for nm,b in [('raw',H),('generated',HG)]:
 obs=unwrap(b[ix]+v,b[-1]);print(nm,"obs",obs)
 for name,sx in [('mean',np.zeros(12)),('rawS',sr),('symS',ss)]:
  pred=obs[0]+tt+sx
  print(name,"err",pred-obs,"mae",np.mean(abs(pred-obs)),"max",np.max(abs(pred-obs)))
obs=unwrap(HG[ix]+v,C0)
print("native abs",Zg+tt+ss-obs,np.mean(abs(Zg+tt+ss-obs)))
for nm,b in [('raw',H),('gen',HG)]:
 o=unwrap(b[ix]+v,b[-1]);print(nm,"diff",np.diff(np.r_[o,o[0]+b[-1]]))
rb=np.array([128-C0/8+i*C0/12 for i in range(12)])
q=Y0/24
sp=[0,7347,13568,18064,21460,23530,24287,23530,21460,18064,13568,7347,0,-7347,-13568,-18064,-21460,-23530,-24287,-23530,-21460,-18064,-13568,-7347,0]
f=PchipInterpolator(np.arange(25)*q,np.array(sp)/U)
def delta(i,d):return d+float(f(tt[i]+d)-f(tt[i]))
o=unwrap(HG[ix]+v,C0)
bb=o+np.array([delta(i,d) for i,d in enumerate(delay)]);bb2=o+np.array([delta(i,d) for i,d in enumerate(d2)])
bp=np.array([G(x)-G(0) for x in rb])
print("bounds residual",bb-bp,np.mean(abs(bb-bp)),"secondary",bb2-bp,np.mean(abs(bb2-bp)))
for label,b in [('first',bb),('second',bb2)]:
 for nm,model in [('eqyellow',np.arange(12)*C0/12),('eqred',bp)]:
  res=b-model;off=res[:6].mean()
  print(label,nm,off,np.mean(abs(res[:6]-off)),np.mean(abs(res[6:]-off)),np.max(abs(res[6:]-off)),res-off)
pred=[brentq(lambda d:delta(i,d)-(bp[i]-o[i]),-12,18) if i>0 else brentq(lambda d:d+float(f(max(0,d))-f(0))-(bp[i]-o[i]),-12,18) for i in range(12)]
print("pred time",pred,"MAE",np.mean(abs(np.array(pred)-delay)))
for d in [delay,d2]:
 lo=o+np.array([delta(i,max(0,x-1)) for i,x in enumerate(d)])-bp
 hi=o+np.array([delta(i,x+1) for i,x in enumerate(d)])-bp
 print("offset intervals",lo,hi,max(lo),min(hi),max(lo)<=min(hi))
d_bad=delay.copy();d_bad[7]=30;b_bad=o+np.array([delta(i,x) for i,x in enumerate(d_bad)])
print("bad summer",b_bad[7]-bp[7],b_bad[8]-b_bad[7],"nominal",bb[8]-bb[7])
print("lag sums",sum(delay),sum(d2),"fractions",sum(delay)/Y0,sum(d2)/Y0)
print("gaps",C0-H[-1],Q,Q-91.3111)
w=A*Y%60;days=[d for d in range(1,32) if (int(s.julday(1043,12,d,12,s.JUL_CAL))+49)%60==int(w)]
print("winter",float(w),days)
if days:
 W=s.julday(1043,12,days[0],0,s.JUL_CAL)-114.35/360+float(w%1)
 print(W,s.revjul(W+114.35/360,s.JUL_CAL))
 for i,(nm,d) in enumerate(zip(mnames,delay)):print(nm,s.revjul(W+tt[i]+114.35/360,s.JUL_CAL),s.revjul(W+tt[i]+d+114.35/360,s.JUL_CAL))
# G uses exact C/4 not native written 91.3111. Symmetric solar nodes and PCHIP are explicit controls,
# not native daily interpolation. Fixed offset fitted in yellow coordinates, not a recovered red zero.
# Julian date placement conditional on A and civil day convention. No modern ephemeris position fit.
