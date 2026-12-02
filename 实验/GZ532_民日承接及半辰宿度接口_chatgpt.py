# GZ532 consolidated from actual Python blocks; not rerun as a single file.
import numpy as np, math, swisseph as s
from scipy.optimize import brentq
from fractions import Fraction as F
Y=F(2662626,7290);C=F(213018017,583200);r=F(7937,583200);assert C==Y+r
T=Y/24;k=F(119,1811)
raw=[7060,5920,4717,3451,2122,730,-730,-2122,-3451,-4717,-5920,-7060,-7060,-5920,-4717,-3451,-2122,-730,730,2122,3451,4717,5920,7060]
delta=[raw[(j+1)%24]-raw[j] if j not in [5,11,17,23] else raw[j]-raw[j-1] for j in range(24)]
m=[k*F(v,10000) for v in raw];step=[k*k*F(v,10000) for v in delta];v0=[a-b/(2*k)+b/2 for a,b in zip(m,step)]
corr=[F(0)]
for a in raw:corr.append(corr[-1]+F(a,10000))
def W(y):return (F(101,2)+F((-(28613460+y-1100)*7937)%213018017,583200))%C
def D(x):return x*(101-x)/1000
def winter(y):
    w=F((28613460+y-1100)*2662626,7290)%60;day=(int(w)+15)%60
    ds=[i for i in range(1,32) if (int(s.julday(y-1,12,i,12,s.JUL_CAL))+49)%60==day]
    assert len(ds)==1
    return int(s.julday(y-1,12,ds[0],12,s.JUL_CAL)),w%1
def anchors(y,annual=True):
    n,f=winter(y);H=W(y)-D(W(y));A=D(W(y))-D(W(y+1));out=[]
    for j in range(24):
        t=f+j*T;day=n+math.floor(t)+1;rem=1-t%1
        L=H+j*T+corr[j]+j*A/24
        out.append((day,L+rem*(1+v0[j]+(A/Y if annual else 0)),j,A))
    return out
def civil(y,idx=1,annual=True):
    a=[(d,l-C,j,A) for d,l,j,A in anchors(y-1,annual)]+anchors(y,annual)+[(d,l+C,j,A) for d,l,j,A in anchors(y+1,annual)]
    lo=winter(y)[0];hi=winter(y+1)[0];days={};seams=[]
    for (day,L,j,A),(nextday,nextL,_,_) in zip(a,a[1:]):
        slope=1+v0[j]+idx*step[j]+(A/Y if annual else 0)
        for t in range(day,nextday):
            n=t-day
            if lo<=t<=hi+1:days[t]=(L+n*slope+step[j]*n*(n-1)/2,slope+n*step[j])
        n=nextday-day
        if lo<nextday<=hi:seams.append(nextL-(L+n*slope+step[j]*n*(n-1)/2))
    return days,seams
R=np.array([25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5])
R[-1]+=float(C)-R.sum()
names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split()
ix=np.array([names.index(n) for n in "斗 女 危 奎 胃 毕 井 柳 张 轸 氐 尾".split()])
ee=np.array([4.3592,2.9507,13.4717,1.3725,4.1915,7.8204,9.4289,5.0027,15.6244,9.65,1.7451,3.8664])
def project(t,w):
    Q=float(C)/4;u=(t-w)%float(C);j=np.floor(u/Q).astype(int);u=u%Q;a=np.minimum(u,Q-u)
    return t+np.where(j%2==0,-1,1)*a*(101-a)/1000
def edges(y):return np.r_[0,np.cumsum(np.diff(project(np.r_[0,np.cumsum(R)],float(W(y)))))]
def targets(y):
    H=float(W(y)-D(W(y)));p=edges(y)[ix]+ee
    return H+(p-H)%float(C)
def lon(t):return s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
def wrap(x):return (x+180)%360-180
def mwinter(y):
    t=s.julday(y-1,12,21,12,s.GREG_CAL)
    return brentq(lambda t:wrap(lon(t)-270),t-10,t+10)
def roots_target(y,q):
    h=float(W(y)-D(W(y)));d=q-h;lam=(270+d*360/float(C))%360
    m=mwinter(y);guess=m+d/float(C)*365.2422
    return brentq(lambda t:wrap(lon(t)-lam),guess-8,guess+8)
def calc(y,idx,annual):
    days,seams=civil(y,idx,annual);ks=sorted(days)
    start=np.array([float(days[t][0]) for t in ks[:-1]])
    rates=np.array([float(days[t][1]) for t in ks[:-1]])
    end=np.array([float(days[t][0]) for t in ks[1:]])
    jd0=np.array(ks[:-1],float)-.5-114.35/360
    q=targets(y);tru=np.array([roots_target(y,t) for t in q]);e=[];e2=[];counts=[]
    for t,z in zip(q,tru):
        ii=np.where((start<=t)&(t<start+rates))[0]
        jj=np.where((start<=t)&(t<end))[0];counts.append(len(ii));assert len(jj)==1
        j=jj[0];e2.append(jd0[j]+(t-start[j])/(end[j]-start[j])-z)
        if len(ii)==1:
            j=ii[0];e.append(jd0[j]+(t-start[j])/rates[j]-z)
    return counts,np.mean(abs(np.array(e))),np.mean(abs(np.array(e2))),np.max(abs(np.array(e2))),sum(s>0 for s in seams),sum(s<0 for s in seams)
if __name__=="__main__":
    print(s.version)
    years=[1100,1106,1199,1207,1271];valid=0;maxerr=0;gap=overlap=0
    for y in years:
        for idx in [0,1]:
            for annual in [False,True]:
                days,seams=civil(y,idx,annual)
                print(y,idx,annual,len(days),len(seams),float(max(map(abs,seams))),float(sum(map(abs,seams))/len(seams)))
            print("cross",y,idx,calc(y,idx,True))
        ds,ss=civil(y,1,True);lo=winter(y)[0];hi=winter(y+1)[0];ed=edges(y)
        for day in range(lo,hi):
            p,v=ds[day]
            for x in [p,p+v/2]:
                a=float(x%C);j=np.searchsorted(ed,a,side='right')-1
                assert 0<=j<28 and 0<=a-ed[j]<ed[j+1]-ed[j]
                maxerr=max(maxerr,abs((ed[j]+(a-ed[j]))-a));valid+=1
        gap+=sum(v>0 for v in ss);overlap+=sum(v<0 for v in ss)
    print("host roundtrip",valid,maxerr,"gap overlap",gap,overlap)
    n=bad=0;mx=F(0)
    for u in range(7290):
        f=F(u,7290);h=int(24*f);rem=24*f-h;ke=rem*100/24
        assert F(h,24)+ke/100==f;n+=1
        wrong=rem*100*24;bad+=wrong>=F(100,24)
        mx=max(mx,abs(F(h,24)+wrong/100-f))
    print("clock",n,bad,float(mx))
# Conditional: exact ring with R[-1] precision remainder, C/4 model, GZ530 rate candidate,
# independent qi anchors with jumps, annual rate allocation optional, mixed later palace boundary table.
# Modern roots validate relative longitude targets only. No independent absolute stellar anchor.
