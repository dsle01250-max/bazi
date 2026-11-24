"""P410: native mansion width candidate and conditional absolute longitudes.
Uses P409/P408/P406/P405 sibling scripts. No modern conjunction input in prediction.
"""
from pathlib import Path
import runpy
from fractions import Fraction as F
from bisect import bisect_right
from statistics import mean
import numpy as np
p=runpy.run_path(str(Path(__file__).with_name("历推P409_火星日度双修正与留退转移_chatgpt.py")))
swe,U,S,C,N0,Y,calc,progress,jul,wrap,pos,elong,crossings,solar_at,jd0,D0,D,arc,make,K=[p[k] for k in ("swe","U","S","C","N0","Y","calc","progress","jul","wrap","pos","elong","crossings","solar_at","jd0","D0","D","arc","make","K")]
names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split()
r=list(map(F,[26,8,12,10,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17,12,9,15,5,5,18,11]))
h=list(map(F,["23.5","7.5","11.25","10","17.75","17.25","9.75","17.5","12.75","14.75","11","16.25","1","9.25","30","2.75","14.25","6.75","18.75","19.25","18.75","13","9.5","15.75","5","4.75","17","10.25"]))
assert sum(r)==365 and sum(h)==F(1461,4)
r[3]+=C-sum(r);h[3]+=C-sum(h)
assert sum(r)==sum(h)==C
rb=[sum(r[:i]) for i in range(29)]
def winter(n,offset):
    return (sum(r[:3])+offset+(n*S%(C*U))/U)%C
def J(x):
    return sum(min(F(5),max(F(0),x-5*i))*F(12-i,120) for i in range(9))
def delta(z):
    z=z%C;q=int(z//(C/4));t=z-q*C/4;s=-1 if q%2==0 else 1
    return s*J(min(t,C/4-t,F(45)))
def trans(z,w):return z+delta(z-w)-delta(-w)
def locate(z,bb):
    z=z%C;i=bisect_right(bb,z)-1
    return names[i],float(z-bb[i])
def winter_t(n):return jd0+float(F(n*S,U)-D0)
def sun(t,n,correct=True):
    while t<winter_t(n):n-=1
    while t>=winter_t(n+1):n+=1
    x=t-winter_t(n)
    a=solar_at(t,n) if correct else 0
    return (270+360*(x-a)/float(Y))%360
def pred(u,dd,aa):
    z=np.r_[0,np.cumsum(dd)];j=min(9,np.searchsorted(z,u,side="right")-1)
    return (sum(aa[:j])+aa[j]*(u-z[j])/dd[j])*360/float(C)
def main():
    for offset in (8,9):
        w=winter(N0,offset)
        hw=[trans(rb[i+1],w)-trans(rb[i],w) for i in range(28)]
        err=np.array([float(a-b) for a,b in zip(hw,h)])
        assert sum(hw)==C
        print("mansion",offset,locate(w,rb),float(trans(w,w)),np.mean(abs(err)),max(abs(err)),locate(winter(96661740,offset),rb))
    se=[]
    for t in np.arange(jul(724,1,1),jul(763,1,1),5):
        obs=pos(t,swe.SUN)[0];se.append([wrap(sun(t,N0)-obs),wrap(sun(t,N0,False)-obs)])
    se=np.array(se);assert len(se)==2849
    print("sun",abs(se).mean(0),np.sqrt((se*se).mean(0)),abs(se).max(0))
    conj=crossings(elong,jul(723,12,1),jul(763,12,31),5,True)
    old=[]
    for n in range(N0,N0+39):
        day,P,O=calc(n)
        if P>=calc(n+1)[0]-day:continue
        t0=jd0+day-D0+float(P);corr=progress(P-O)*K[0];tc=t0+float(corr)
        sol=solar_at(tc,n);old.append((tc+sol,P-O+corr+F(sol),n))
    assert len(old)==len(conj)==18
    print("conjunction time MAE",mean(abs(t-a) for (t,x,n),a in zip(old,conj)))
    print("sun at ancient conjunction",mean(abs(wrap(sun(t,n)-pos(t,swe.SUN)[0])) for t,x,n in old))
    print("mars at ancient conjunction",mean(abs(wrap(sun(t,n)-pos(t,swe.MARS)[0])) for t,x,n in old))
    errors=[];gaps=[]
    for (t,x,n),(t2,x2,n2),a,b in zip(old,old[1:],conj,conj[1:]):
        models=[(D,arc),make(t,x,n,0),make(t,x,n,1),make(t,x,n,2,0)]
        limit=min(t2-t,b-a,*[dd.sum() for dd,aa in models]);start=sun(t,n)
        for u in range(0,int(limit)+1,5):
            obs=pos(t+u,swe.MARS)[0]
            obsrel=wrap(pos(a+u,swe.MARS)[0]-pos(a,swe.MARS)[0])
            vals=[pred(u,dd,aa) for dd,aa in models]
            errors.append([wrap(start+v-obs) for v in vals]+[wrap(v-obsrel) for v in vals])
        gaps.append([wrap(start+aa.sum()*360/float(C)-sun(t2,n2)) for dd,aa in models])
    e=np.array(errors);assert len(e)==2623
    print("MAE",abs(e).mean(0),"RMSE",np.sqrt((e*e).mean(0)),"end",np.abs(gaps).mean(0))
if __name__=="__main__":main()
