# GZ183: equivalent standalone reproduction of actual Python cell experiment.
# Original screenshots manually transcribed before numerical comparison.
# Standalone CLI not independently run.
from fractions import Fraction as F
import math
import numpy as np
import swisseph as swe
from scipy.optimize import brentq
months=['正','二','三','四','五','六','闰六','七','八','九','十','十一','十二']
sizes=[30,30,29,29,30,29,29,30,29,30,30,29,30]
starts=np.r_[2280273,2280273+np.cumsum(sizes)]
D=[[1,8,15,23],[1,8,15,23],[1,7,14,22],[1,8,15,23],[1,8,16,23],[1,7,15,23],[1,8,16,23],[1,8,16,24],[1,8,16,23],[1,9,17,23],[1,9,16,23],[1,8,15,22]]
obs=np.array(D).flatten()
def el(j):
    return (swe.calc_ut(j,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0])%360
rr=[]
for a in np.arange(starts[0]-3,starts[-1]+3,.25):
    for k in (0,90,180,270):
        f=lambda t:(el(t)-k+180)%360-180
        if f(a)<=0<f(a+.25) and f(a+.25)-f(a)<10:
            rr.append((k,brentq(f,a,a+.25,xtol=1e-9)))
assert len(rr)==53 and [k for k,t in rr]==[0,90,180,270]*13+[0]
truth=np.array([t for k,t in rr])
Y,L,T=map(F,['365.2425','29.530593','27.5546'])
old=list(map(F,['55.06','20.205','13.0205','26.0388']))
base=2188925.56-116.5/360
def lin(fn,x):
    i=math.floor(x)
    return fn(i)+(x-i)*(fn(i+1)-fn(i))
def solar(t):
    t%=float(Y);h=float(Y)/2;sgn=1 if t<h else -1;x=t%h
    f1=lambda x:x*(5133200-(31*x+24600)*x)/1e8
    f2=lambda x:x*(4870600-(27*x+22100)*x)/1e8
    lim=88.909225 if sgn==1 else 93.712025
    f=(f1 if sgn==1 else f2) if x<=lim else (f2 if sgn==1 else f1)
    return sgn*lin(f,x if x<=lim else h-x)
def P(x):return x*(11110000-(325*x+28100)*x)/1e8
def lp(q):
    h=float(T)*12.2/2;sg=1 if q<h else -1;x=q%h
    fold=lambda x:P(min(x,h-x))
    return sg*lin(fold,x),sg*(fold(math.floor(x)+1)-fold(math.floor(x)))
def pred(i,consume=False,init=False,sub=.082):
    n=250;mid=n*(Y-F(n//100,10000)) if consume else n*Y
    ee=F('20.185') if init else old[1];aa=F('13.1904') if init else old[2]
    r=(mid+ee)%L;a=(mid+aa)%T
    rel=-r+(F(2)+F(i,4))*L
    m=base+float(mid+rel)
    la,delta=lp(float((a+rel)%T)*12.2)
    return m+.082*(solar(float(rel))-la)/(1.0962375+delta-sub)
def labels(t,i):
    j=math.floor(t+116.5/360+.5);md=j-.5-116.5/360
    rise=swe.rise_trans(md,swe.SUN,swe.CALC_RISE,(116.5,39.9,0),0,15,swe.FLG_MOSEPH)[1][0]
    d=j-starts[i//4]+1
    return d,d-int(i%4!=0 and t<=rise),(t-rise)*1440
models={'modern':truth}
for name,consume,init,sub in [('A',False,False,.082),('S2',True,False,.082),('S0_2',True,True,.082),('D1',False,False,0),('S1',True,False,0),('S0_1',True,True,0)]:
    models[name]=np.array([pred(i,consume,init,sub) for i in range(53)])
for name,t in models.items():
    labs=np.array([labels(x,i) for i,x in enumerate(t[:52])])
    e=(t[:52]-truth[:52])*1440
    print(name,'48',np.sum(labs[:48,:2]==obs[:,None],axis=0),'new37',np.sum(labs[11:48,:2]==obs[11:,None],axis=0))
    print('RMSE',*[np.sqrt(np.mean(e[sl]**2)) for sl in (slice(0,11),slice(11,48),slice(0,48),slice(None))], 'by phase',np.sqrt(np.mean(e.reshape(13,4)**2,axis=0)))
    print('miss',[(months[i//4],i%4,int(obs[i]),int(labs[i,1])) for i in range(48) if labs[i,1]!=obs[i]])
    print('month starts',np.floor(t[::4]+116.5/360+.5).astype(int))
    print('residuals at 3 diagnostic events',labs[[1,19,45],2])
print('A/S2 max delta',np.max(abs(models['A']-models['S2']))*1440)
print('A/D1 max delta',np.max(abs(models['A']-models['D1']))*1440)
