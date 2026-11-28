# GZ181 archival script of executed Python cell formulas; standalone file not run.
from fractions import Fraction as F
import math
import numpy as np
import swisseph as swe
from scipy.optimize import brentq
Y,L,T,J=map(F,['365.2425','29.530593','27.5546','27.212224'])
old=list(map(F,['55.06','20.205','13.0205','26.0388']))
period=[F(60),L,T,J]
new=[(103*Y+x)%p for x,p in zip(old,period)]
assert new==list(map(F,['55.0375','18.207018','20.969','11.510508']))
assert all((n*Y+new[j])%p==((n+103)*Y+old[j])%p for n in range(301) for j,p in enumerate(period))
base=2188925.56-116.5/360
def elong(t):
    return (swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0])%360
rs=[]
for i in range(380):
    a=2280269+i*.25;b=a+.25
    for k in (0,90,180,270):
        f=lambda t:(elong(t)-k+180)%360-180
        if f(a)<=0<f(b) and f(b)-f(a)<10:rs.append((k,brentq(f,a,b,xtol=1e-9)))
truth=np.array([t for k,t in rs[:11]])
D=[1,8,15,23,1,8,15,23,1,7,14]
S=[2280273]*4+[2280303]*4+[2280333]*3
def lin(fn,x):
    i=math.floor(x)
    return fn(i)+(x-i)*(fn(i+1)-fn(i))
def solar(t,mode):
    t%=float(Y);h=float(Y)/2;sgn=1 if t<h else -1;x=t%h
    f1=lambda x:x*(5133200-(31*x+24600)*x)/1e8
    f2=lambda x:x*(4870600-(27*x+22100)*x)/1e8
    lim=88.909225 if sgn==1 else 93.712025
    f=(f1 if sgn==1 else f2) if x<=lim else (f2 if sgn==1 else f1)
    x=x if x<=lim else h-x
    return sgn*(lin(f,x) if mode else f(x))
def P(x):return x*(11110000-(325*x+28100)*x)/1e8
def lp(q,mode):
    h=float(T)*12.2/2;sg=1 if q<h else -1;x=q%h
    fold=lambda x:P(min(x,h-x))
    return sg*(lin(fold,x) if mode else fold(x)),sg*(fold(math.floor(x)+1)-fold(math.floor(x)))
def pred(i,mode=1,rate=1.0962375,consume=False,init=False):
    n=250;mid=n*(Y-F(n//100,10000)) if consume else n*Y
    ee=F('20.185') if init else old[1]
    aa=F('13.1904') if init else old[2]
    r=(mid+ee)%L;a=(mid+aa)%T
    rel=-r+(F(2)+F(i,4))*L
    m=base+float(mid+rel)
    la,delta=lp(float((a+rel)%T)*12.2,mode)
    so=solar(float(rel),mode);v=rate+delta
    return m,m+.082*(so-la)/(v-.082)
def label(t,i,lat=39.9):
    j=math.floor(t+116.5/360+.5);mid=j-.5-116.5/360
    rise=swe.rise_trans(mid,swe.SUN,swe.CALC_RISE,(116.5,lat,0),0,15,swe.FLG_MOSEPH)[1][0]
    return j-S[i]+1,j-S[i]+1-int(i%4!=0 and t<=rise),(t-rise)*1440
for name,mode,rate,consume,init in [('A',1,1.0962375,False,False),('B',1,1.09634094,False,False),('C',1,1.09633975,False,False),('D',0,1.0962375,False,False),('S续',1,1.0962375,True,False),('S初',1,1.0962375,True,True)]:
    arr=np.array([pred(i,mode,rate,consume,init) for i in range(11)])
    e=(arr[:,1]-truth)*1440
    labs=[label(t,i) for i,t in enumerate(arr[:,1])]
    print(name,np.sqrt(np.mean(e**2)),sum(l[0]==d for l,d in zip(labs,D)),sum(l[1]==d for l,d in zip(labs,D)),labs[1],e)
print('mean RMSE',np.sqrt(np.mean(((np.array([pred(i)[0] for i in range(11)])-truth)*1440)**2)))
for lat in [32.1,34.8,39.9]:
    labs=[label(pred(i)[1],i,lat) for i in range(11)]
    print(lat,sum(l[1]==d for l,d in zip(labs,D)),labs[1])
