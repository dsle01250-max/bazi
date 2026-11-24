"""P411: exact ordinary solar interval identity; frozen-era extrapolation.
Requires P410/P409/P408/P406/P405 sibling scripts. No modern conjunction input
in fixed-grid predictions. Special quarter-end rates remain a candidate.
"""
from pathlib import Path
import runpy
from fractions import Fraction as F
from bisect import bisect_right
import numpy as np
p=runpy.run_path(str(Path(__file__).with_name("历推P410_黄赤道分限与绝对星位对抗_chatgpt.py")))
swe,U,S,C,N0,Y,calc,progress,jul,wrap,pos,elong,crossings,jd0,D0,D,arc,make,K,pred,winter_t=[p[k] for k in ("swe","U","S","C","N0","Y","calc","progress","jul","wrap","pos","elong","crossings","jd0","D0","D","arc","make","K","pred","winter_t")]
A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0]
knots=[i*Y/24+F(a,U) for i,a in enumerate(A)]
E=[A[i]-A[i+1] for i in range(24)]
H=[knots[i+1]-knots[i] for i in range(24)]
rate=[e/h for e,h in zip(E,H)]
raw=[];slopes=[];normalized=[]
for i in range(24):
    j=i if i%6!=5 else i-1
    m=F(E[j]+E[j+1],1)/(H[j]+H[j+1])
    d=rate[j]-rate[j+1]
    s=-2*d/(H[j]+H[j+1])
    v=m+d if i%6!=5 else m
    raw.append(v*H[i]+s*H[i]**2/2-E[i])
    slopes.append(s)
    normalized.append(rate[i]-s*H[i]/2)
assert all(raw[i]==0 for i in range(24) if i%6!=5)
assert all(raw[i]!=0 for i in range(24) if i%6==5)
assert all(normalized[i]*H[i]+slopes[i]*H[i]**2/2==E[i] for i in range(24))
kn=np.array(list(map(float,knots)))
def phase(t):
    n=N0+int((t-winter_t(N0))/float(Y))
    while t<winter_t(n):n-=1
    while t>=winter_t(n+1):n+=1
    return t-winter_t(n)
def sol(t,mode=0):
    x=phase(t);i=min(23,bisect_right(kn,x)-1);u=x-kn[i]
    if mode==0:return float(np.interp(x,kn,np.array(A)/U))
    return (A[i]-float(normalized[i])*u-float(slopes[i])*u*u/2)/U
def sun(t,mode=0):
    return (270+360*(phase(t)-sol(t,mode))/float(Y))%360
def oldevents(nstart,nend,mode=0):
    out=[]
    for n in range(nstart,nend):
        day,P,O=calc(n)
        if P>=calc(n+1)[0]-day:continue
        t0=jd0+day-D0+float(P);c=progress(P-O)*K[0];tc=t0+float(c)
        s=sol(tc,mode);out.append((tc+s,P-O+c+F(s),n))
    return out
def models(t,x,n):
    return [(D,arc),make(t,x,n,0),make(t,x,n,1),make(t,x,n,2,0)]
def metric(e):
    e=np.array(e)
    return np.mean(abs(e),axis=0),np.sqrt(np.mean(e*e,axis=0)),np.max(abs(e),axis=0)
def main():
    print("raw integral residuals",list(map(float,raw)))
    for lo,hi in [(724,762),(763,779)]:
        grid=np.arange(jul(lo,1,1),jul(hi+1,1,1),5)
        se=[[wrap(sun(t,k)-pos(t,swe.SUN)[0]) for k in (0,1)] for t in grid]
        print("sun",lo,hi,len(se),metric(se))
        ns,ne=N0+lo-724,N0+hi-724+1
        old=oldevents(ns,ne);new=oldevents(ns,ne,1)
        conj=crossings(elong,jul(lo-1,12,1),jul(hi+1,12,31),5,True)
        pairs=[min(conj,key=lambda z:abs(z-t)) for t,x,n in old]
        assert len(old)==len(set(pairs))==len(new)
        print("conjunction",len(old),metric([[t-z,t2-z] for (t,_,_),(t2,_,_),z in zip(old,new,pairs)]))
        e=[];gaps=[]
        for (t,x,n),(t2,x2,n2),a,b in zip(old,old[1:],pairs,pairs[1:]):
            ms=models(t,x,n);lim=min(t2-t,b-a,*[dd.sum() for dd,aa in ms]);start=sun(t)
            for u in range(0,int(lim)+1,5):
                obs=pos(t+u,swe.MARS)[0];e.append([wrap(start+pred(u,dd,aa)-obs) for dd,aa in ms])
            gaps.append([wrap(start+aa.sum()*360/float(C)-sun(t2)) for dd,aa in ms])
        print("cycle",len(e),metric(e),"closure",metric(gaps)[0])
        assert len(e)==(2623 if lo==724 else 1081)
        ev=[oldevents(ns-3,ne+3,k) for k in (0,1)]
        ts=[[z[0] for z in v] for v in ev]
        md=[[make(t,x,n,2,0) for t,x,n in v] for v in ev]
        e=[];cover=[0,0]
        for t in grid:
            pp=[]
            for k in (0,1):
                i=bisect_right(ts[k],t)-1
                if i<0 or i>=len(ts[k])-1:pp.append(None);continue
                st=ts[k][i];dd,aa=md[k][i];u=t-st
                if u>dd.sum():pp.append(None);continue
                cover[k]+=1;pp.append((sun(st,k)+pred(u,dd,aa))%360)
            if None not in pp:
                obs=pos(t,swe.MARS)[0];e.append([wrap(v-obs) for v in pp])
        print("fixed grid",len(grid),cover,len(e),metric(e))
        assert len(e)==(2834 if lo==724 else 1234)
if __name__=="__main__":main()
