# GZ530 actual Python experiments consolidated; uploaded script not separately rerun.
import numpy as np
import swisseph as s
from fractions import Fraction as F
from scipy.optimize import brentq
x=np.arange(0,45656)/1000
ym=x-x*(101-x)/1000;yp=x+x*(101-x)/1000
print("inverse",len(x),np.max(abs(np.sqrt(202050.25+1000*ym)-449.5-x)),np.max(abs(550.5-np.sqrt(303050.25-1000*yp)-x)))
U=7290;Y=2662626/U;T=Y/24;k=119/1811
for q in [91.3109,365.2572/4]:
    h=q/2;print("Q",q,h,h-h*(101-h)/1000,h+h*(101-h)/1000)
print("Q vs Y/4",91.3109-Y/4,"cycle gap",365.2572-4*91.3109,"T error",T-1/k)
raw=np.array([7060,5920,4717,3451,2122,730,-730,-2122,-3451,-4717,-5920,-7060,-7060,-5920,-4717,-3451,-2122,-730,730,2122,3451,4717,5920,7060])
delta=np.roll(raw,-1)-raw
for j in [5,11,17,23]:delta[j]=raw[j]-raw[j-1]
m=k*raw/10000;step=k*k*delta/10000;v0=m-step/2/k+step/2
corr=np.r_[0,np.cumsum(raw/10000)]
def integrate(j,t):
    n=int(np.floor(t));f=t-n
    return n*v0[j]+step[j]*n*(n-1)/2+f*(v0[j]+n*step[j])
full=np.array([integrate(j,T) for j in range(24)])
print("qi residual",full-raw/10000,np.max(abs(full-raw/10000)),np.mean(abs(full-raw/10000)),sum(full))
R=np.array([25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5])
names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split()
ix=np.array([names.index(n) for n in "斗 女 危 奎 胃 毕 井 柳 张 轸 氐 尾".split()])
ee=np.array([4.3592,2.9507,13.4717,1.3725,4.1915,7.8204,9.4289,5.0027,15.6244,9.65,1.7451,3.8664])
C=R.sum();Q=C/4;cum=np.r_[0,np.cumsum(R)]
def wpos(y):
    a=28613460+y-1100
    return (50.5+((-a*7937)%213018017)/583200)%C
def project(t,zero):
    u=(t-zero)%C;quad=np.floor(u/Q).astype(int);q=u%Q;f=np.minimum(q,Q-q)
    return t+np.where(quad%2==0,-1,1)*.001*f*(101-f)
def palace(y):
    w=wpos(y);ww=np.diff(project(cum,w));z=project(np.array([w]),w)[0]-project(np.array([0.]),w)[0]
    return (np.r_[0,np.cumsum(ww)][ix]+ee-z)%C
def hwinter(y):
    a=28613460+y-1100;w=F(a*2662626,7290)%60;day=(int(w)+15)%60
    ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==day]
    return s.julday(y-1,12,ds[0],0,s.JUL_CAL)+float(w%1)-114.35/360
def lon(t):return s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
def wrap(x):return (x+180)%360-180
def mwinter(y):
    t=s.julday(y-1,12,21,12,s.GREG_CAL);return brentq(lambda t:wrap(lon(t)-270),t-10,t+10)
def rootafter(t0,lam):
    guess=t0+((lam-270)%360)/360*365.2422
    return brentq(lambda t:wrap(lon(t)-lam),guess-8,guess+8)
def calc(y):
    hw=hwinter(y);mw=mwinter(y);D=lambda v:v*(101-v)/1000
    annual=D(wpos(y))-D(wpos(y+1));t=np.arange(25)*T;L=t+corr+np.arange(25)/24*annual
    def model(t1,mode):
        if t1>=Y:return L[-1]
        j=max(0,min(23,int(np.floor(t1/T))));u=t1-j*T
        if mode=="linear":return np.interp(t1,t,L)
        if mode=="reset":return L[j]+u+integrate(j,u)+u*annual/Y
        return L[j]+u+m[j]*u+step[j]*(u*u-u*T)/2+u*annual/Y
    target=palace(y);true=np.array([rootafter(mw,l) for l in (270+target*360/C)%360])
    ts=np.arange(366,dtype=float);ts=ts[ts<Y]
    truth=np.array([((lon(hw+u)-270)%360)*C/360 for u in ts]);truth+=np.round((ts-truth)/C)*C
    for mode in ["linear","reset","continuous"]:
        pred=[]
        for q in target:
            j=min(23,np.searchsorted(L,q,side="right")-1)
            pred.append(brentq(lambda u:model(u,mode)-q,t[j],t[j+1]))
        e=hw+np.array(pred)-true;ed=np.array([model(u,mode) for u in ts])-truth
        print(y,mode,"cross",np.mean(abs(e)),max(abs(e)),np.mean(e),"day",len(ts),np.mean(abs(ed)),max(abs(ed)))
for y in [1100,1106,1199,1207,1271]:calc(y)
# Model deliberately preserves GZ529 C/4 projection as controlled baseline.
# Qi anchored fractional step, reset at node; NOT native midnight/day-boundary reconstruction.
# No ancient original image or historical chart date verified.
print("fictional dayun example",F(5*12+3,12*3))
