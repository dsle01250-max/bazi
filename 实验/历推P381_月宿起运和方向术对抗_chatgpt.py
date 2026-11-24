import swisseph as swe, numpy as np
from scipy.optimize import brentq
from fractions import Fraction
swe.set_sid_mode(swe.SIDM_LAHIRI)
start=swe.julday(1987,6,26,0)-8/24
w=360/27
dur=np.array([7,20,6,10,7,18,16,19,17])
def moon(t,sid=True):
    return swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|(swe.FLG_SIDEREAL if sid else 0))[0][0]
def root(t,u,k):
    return brentq(lambda x:(moon(x)-k*w+180)%360-180,t,u,xtol=1e-9)
grid=start+np.arange(-48,89*12+49)/12
roots=[]
for a,b in zip(grid,grid[1:]):
    x,y=int(moon(a)//w),int(moon(b)//w)
    if x!=y:
        assert y==(x+1)%27
        roots.append((root(a,b,y),y))
rs=np.array([r[0] for r in roots])
diff=[]; diff_trop=[]; lorddiff=0; vals=[]; tvals=[]
for t in start+np.arange(89*12)/12:
    l=moon(t); k=int(l//w); a=dur[k%9]; f=(l-k*w)/w
    j=np.searchsorted(rs,t,side='right')-1
    assert roots[j][1]==k
    tf=(t-rs[j])/(rs[j+1]-rs[j])
    v=a*(1-f); tv=a*(1-tf)
    q=moon(t,False); kt=int(q//w); v2=dur[kt%9]*(1-(q-kt*w)/w)
    diff.append(abs(v-tv)*365.2422); diff_trop.append(abs(v-v2)); lorddiff+=int(k%9!=kt%9); vals.append(v); tvals.append(tv)
print(swe.version,"n",len(vals),"roots",len(roots),"inside",sum(start<=r[0]<start+89 for r in roots),"diff days",np.mean(diff),np.max(diff),"lord diff",lorddiff,"tropical years MAE",np.mean(diff_trop),np.max(diff_trop),"balance",min(vals),max(vals))
for j in range(9):
    d=np.roll(dur,-j)
    print(j,sorted(set(np.cumsum(d)[:-1])&set(range(10,120,10))))
def oa(l,p):
    l,p,e=np.radians([l,p,23.4392911])
    a=np.arctan2(np.sin(l)*np.cos(e),np.cos(l)); de=np.arcsin(np.sin(l)*np.sin(e))
    return np.degrees(a-np.arcsin(np.tan(p)*np.tan(de)))%360
for p in [0,11,20,40,55]:
    a=np.array([(oa((i+1)*30,p)-oa(i*30,p))%360 for i in range(12)])
    print(p,a.min(),a.max(),np.mean(abs(a-30)),sum(a))
durs=[7,20,6,10,7,18,16,19,17]
zrs=[15,8,20,25,19,20,8,15,12,27,30,12]
cn=[15,10,11,15,8,7,11,Fraction(9,2),Fraction(9,2),Fraction(9,2),5,5]
sub=[[Fraction(durs[i]*durs[(i+j)%9],120) for j in range(9)] for i in range(9)]
print(sum(cn),sum(zrs),sum(durs),all(sum(a)==durs[i] for i,a in enumerate(sub)),min(map(min,sub)),max(map(max,sub)))
print("ZR 211 months in years",Fraction(sum(zrs),12),"eligible",[(i,v) for i,v in enumerate(zrs) if v*12>sum(zrs)])
print("ideal vs mean year",120*(365.2422-360))
