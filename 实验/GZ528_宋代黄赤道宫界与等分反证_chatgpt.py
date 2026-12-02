# GZ528 actual Python array experiment, consolidated; no ephemeris or ancient scan claim.
import numpy as np
names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split()
R77=np.array([26,8,12,10.2564,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17,12,9,15,5,5,18,11])
E77=np.array([23.5,7.5,11.5,10.2564,17.75,17.25,9.75,17.75,12.75,14.5,11.75,16,1,9.25,30,2.75,14.25,7,18.75,19.5,18.75,13,9.5,15.5,5,4.75,17,10])
R79=np.array([25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5])
E79=np.array([23,7,11,9.2572,16,18,9.5,18,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5,12.75,9.75,16.25,5.75,6,18.25,9.5])
branches="丑 子 亥 戌 酉 申 未 午 巳 辰 卯 寅".split()
hosts="斗 女 危 奎 胃 毕 井 柳 张 轸 氐 尾".split()
ix=np.array([names.index(n) for n in hosts])
b77=np.array([9,6.25,15.25,3.5,5.5,10.5,12,7.5,17.25,12,3.25,8])
b84r=np.array([4.8436,3.0318,12.9616,2.1498,4.0880,8.2762,10.4644,5.1526,np.nan,9.5290,1.7172,4.1554])
b84e=np.array([4.3592,2.9507,13.4717,1.3725,4.1915,7.8204,9.4289,5.0027,15.6244,9.65,1.7451,3.8664])
def cum(a):return np.r_[0,np.cumsum(a)]
def pos(a,b):return cum(a)[ix]+b
def widths(a,b):
    d=(pos(a,b)-b[0])*360/a.sum()
    w=np.diff(np.r_[d,360]);err=d-np.arange(12)*30
    print("widths",w,"min/max/MAE",w.min(),w.max(),abs(w-30).mean())
    print("anchor residual",err,"offset fit",err.mean(),"MAE",abs(err-err.mean()).mean(),"max",max(abs(err-err.mean())))
    grid=np.arange(36000)/100
    y=np.searchsorted(d,grid,side='right')-1;z=np.floor(grid/30).astype(int)
    print("grid mismatch",sum(y!=z),len(grid),"analytic",abs(err).sum()/360)
for a in [R77,E77,R79,E79]:print("total",a.sum(),"group",a.reshape(4,7).sum(1))
C=R79.sum();q=C/12;x=pos(R79,b84r);z0=cum(R79)[names.index("虚")]+7
direct=z0-1.5*q+np.arange(12)*q
print("red reference",C,q,z0)
print("anchor residual",x-x[0]-np.arange(12)*q)
print("direct residual",x-direct,np.nanmean(abs(x-direct)),np.nanmax(abs(x-direct)))
print("missing red candidate",x[0]+8*q-cum(R79)[ix[8]],direct[8]-cum(R79)[ix[8]])
for r,e in [(R77,E77),(R79,E79)]:
    pred=b84r*e[ix]/r[ix];err=pred-b84e
    print("ratio",pred,err,np.nanmean(abs(err)),np.nanmax(abs(err)))
print("77 normalized raw proxy");widths(E77,b77)
print("84+79 hybrid proxy");widths(E79,b84e)
print("77 west minus-one sensitivity")
for j in range(7,14):
    if E77[j]<=1:continue
    a=E77.copy();a[j]-=1
    if np.any(b77>=a[ix]):continue
    d=(pos(a,b77)-9)*360/a.sum();w=np.diff(np.r_[d,360])
    print(names[j],w.min(),w.max(),abs(w-30).mean())
br=b84r.copy();br[8]=direct[8]-cum(R79)[ix[8]]
bp=br*E79[ix]/R79[ix]
print("inferred 巳 converted",bp[8],"recorded yellow",b84e[8])
widths(E79,bp)
# All proxies explicitly conditional. No normalization overwrites the raw source.
# Consolidated script not independently rerun after upload; equivalent array blocks executed.
