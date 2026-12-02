# GZ535: executed Python blocks consolidated; no independent CLI run of uploaded file.
from fractions import Fraction as F
import numpy as np
import itertools as it
U=10100; S=3688970; C=F("3689088.99")/U; Y=F(S,U); r=F("118.99")/U
assert C-Y-r==0 and 4*(91+F("3142.5")/U)==Y
H=np.array([13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75])
raw=H.copy();raw[10]=10+63.99/U;raw[13]=9.75;raw[15]=13;raw[26]=19
tot=np.array([74.75,97.5+63.99/U,82.5,109.75])
print(raw.reshape(4,7).sum(1),tot,raw.sum(),tot.sum(),float(C))
idx=[0,7,8,10]
zold=np.array([[190.017602403,189.162767895],[192.670974661,192.561248463],[193.383119634,192.697007384],[194.014037835,191.700908693]])
# Reconstruct fixed GZ533 approximate star coordinates, no new astrometry.
coords=zold+np.r_[0,np.cumsum(H)][idx,None]*360/H.sum()
def anchors(w):return coords-np.r_[0,np.cumsum(w)][idx,None]*360/w.sum()
def sp(w):return np.ptp(anchors(w),axis=0)
print("old/raw",sp(H),sp(raw),anchors(raw))
models=[]
for n,w,s in it.product(range(7,14),range(14,21),range(21,28)):
    q=raw.copy();q[n]+=.75;q[w]-=.25;q[s]-=.5
    if min(q)>0:models.append((n,w,s,q,sp(q)))
a=np.array([x[-1] for x in models]);print(len(models),a.min(0),a.max(0),np.median(a,axis=0))
models2=[]
for group in range(4):
    for n,w,s in it.product(range(7,14),range(14,21),range(21,28)):
        q=raw.copy();q[n]+=.75;q[w]-=.25;q[s]-=.5
        for j in range(group*7,group*7+7):
            p=q.copy();p[j]+=.75
            if min(p)>0:models2.append((group,n,w,s,j,sp(p)))
b=np.array([m[-1] for m in models2]);print(len(models2),b.min(0),b.max(0),np.median(b,axis=0))
# Exact rational daily-rate diagnostic; not a claimed native integer algorithm.
a=F("897699.5")/U;bs=[F("946785.15")/U,F("946785.50")/U];I=F(24543,U)
def integral(t,L,rising,index):
    slope=2*I/L**2
    v0=(0 if rising else 2*I/L)+(1 if rising else -1)*slope*index
    s=(1 if rising else -1)*slope
    n=t//1;f=t-n
    return n*v0+s*n*(n-1)/2+f*(v0+n*s)
for b in bs:
    print("tail",float(b),float(2*(a+b)-Y),float((2*(a+b)-Y)*86400))
    for index in [F(0),F(1,2),F(1)]:
        res=[float(integral(L,L,up,index)-I) for L,up in [(a,False),(b,True),(b,False),(a,True)]]
        print(index,res,max(map(abs,res)))
for L in [a,bs[1]]:
    for up in [False,True]:
        t=np.linspace(0,float(L),10001);n=np.floor(t);f=t-n
        k=float(I);l=float(L);s=(1 if up else -1)*2*k/l**2
        exact=(0 if up else 2*k/l)*t+s*t*t/2
        for ix in [0,.5,1]:
            v0=(0 if up else 2*k/l)+s*ix
            integ=n*v0+s*n*(n-1)/2+f*(v0+n*s)
            print(float(L),up,ix,np.max(abs(integ-exact)))
# All widths unchanged in source ledger; normalization and corrections are diagnostic only.
# No new ephemeris, no modern fitting, no original scan acceptance.
