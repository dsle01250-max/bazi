"""P423: cross-stage midnight conservation, explicit residual allocation, six-void seam.
P422 frozen conjunction/segment candidates. Modern positions only score.
"""
from pathlib import Path
from bisect import bisect_right
from collections import defaultdict
import runpy
g=runpy.run_path(str(Path(__file__).with_name("历推P422_前后配余与定合后夜半_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
width=[F(x,4) for x in [94,30,45,40,71,69,39,70,51,59,44,65,4,37,120,11,57,27,75,77,75,52,38,63,20,19,68,41]]
def seam():
    assert sum(width)==F(1461,4)
    delta=C-sum(width)
    assert delta==F(79,12160)
    a=width[4:]+width[:4];a[-1]+=delta
    bb=[F(0)]
    for v in a:bb.append(bb[-1]+v)
    assert bb[-1]==C
    z=F(0);forward=back=0
    for i in range(10000):
        step=F((i*193%2201)-1100,760);zz=z+step
        if zz>=C:zz-=C;forward+=1
        elif zz<0:zz+=C;back+=1
        assert zz==(z+step)%C
        k=bisect_right(bb,zz)-1;local=zz-bb[k]
        assert 0<=local<a[k] and bb[k]+local==zz
        assert (zz-step)%C==z
        z=zz
    for k in range(1,101):
        z=C-F(k,7600);step=F(k+1,7600)
        assert z+step-(sum(width)+delta)==F(1,7600)
        assert ((z+step)%C-step)%C==z
    print("seam",forward,back,"delta",delta,"internal",delta*760)
def cum(D,V,d):
    B=np.r_[0,np.cumsum([float(a) for a in D])]
    A=np.r_[0,np.cumsum([float(a) for a in V])]
    return B,A,np.array(D,dtype=float),np.array(V,dtype=float),np.array(d,dtype=float)
def calc_at(model,z):
    B,A,D,V,d=model;k=np.searchsorted(B,z,side="right")-1
    u=z-B[k];n=np.floor(u);h=n*(n-1)/2+(u-n)*n
    N=np.floor(D[k]);hd=N*(N-1)/2+(D[k]-N)*N
    return A[k]+V[k]*u/D[k]+d[k]*(h-u*hd/D[k])
def main():
    evs={p:extended(p,"ind") for p in PARS};data=[]
    for lo,hi in [(724,762),(763,779),(780,799),(800,819)]:
        start=swe.julday(lo,1,1,0,swe.JUL_CAL);end=swe.julday(hi+1,1,1,0,swe.JUL_CAL)
        last=start+5*math.floor((end-start-1e-8)/5)
        for name,half,ds,tag in TABLES:
            for (t,typ,xx),(nt,_,_) in zip(evs[name],evs[name][1:]):
                if nt<=start or t>last:continue
                D,V,_=segments(name,half,typ,xx,"leave" if name=="Venus" else "special")
                data.append((lo,hi,name,tag,t,nt,D,V,ds if typ==0 else [-a for a in ds[::-1]]))
    counts=defaultdict(lambda:[0]*7)
    for lo,hi,name,tag,t,nt,D,V,d in data:
        h=1-F(t-jd0)%1;B=[F(0)]
        for a in D:B.append(B[-1]+a)
        total=B[-1];midnight=[h+i for i in range(max(0,math.ceil(total-h))) if h+i<total]
        points=sorted(set(B+midnight));ledger=F(0);pieces=defaultdict(int)
        for a,b in zip(points,points[1:]):
            k=bisect_right(B,a)-1
            assert D[k]>0
            ledger+=w(b-B[k],D[k],V[k],d[k])-w(a-B[k],D[k],V[k],d[k])
            pieces[math.floor(a-h)]+=1
        assert ledger==sum(V)
        c=counts[name];c[0]+=1;c[1]+=len(midnight);c[2]+=len(points)-1
        c[3]+=sum(v>1 for v in pieces.values());c[4]+=sum(a==0 for a in D)
        c[5]+=sum(a<0 for a in D);c[6]+=sum(b>F(nt-t) for b in midnight)
    print("ledger",dict(counts))
    out=defaultdict(lambda:[0,np.zeros(5),np.zeros(4)])
    bad=defaultdict(int);max_tail=defaultdict(float);zeros=defaultdict(int)
    for lo,hi,name,tag,t,nt,D,V,d in data:
        variants=[D]
        for scale,mode in [(760,"prefix"),(760,"largest"),(1,"prefix"),(1,"largest")]:
            q=alloc(D,scale,mode);tail=sum(D)-sum(q);j=max(range(len(q)),key=lambda i:q[i])
            q[j]+=tail
            assert sum(q)==sum(D) and all(v>=0 for v in q) and all(a>0 or v==0 for a,v in zip(q,V))
            key=(name,scale,mode)
            max_tail[key]=max(max_tail[key],abs(float(tail)))
            zeros[key]+=sum(a>0 and b==0 for a,b in zip(D,q))
            variants.append(q)
            for a,v,dd in zip(q,V,d):
                if a:
                    v0=v/a-dd*H(a)/a;v1=v0+(math.ceil(a)-1)*dd
                    if v*v0<0 or v*v1<0:bad[key]+=1
        h=1-F(t-jd0)%1
        start=swe.julday(lo,1,1,0,swe.JUL_CAL);end=swe.julday(hi+1,1,1,0,swe.JUL_CAL)
        zs=np.arange(float(h),min(float(sum(D)),nt-t),1)
        zs=zs[(t+zs>=start)&(t+zs<end)]
        if not len(zs):continue
        truth=np.array([swe.calc_ut(t+z,PARS[name][-1],swe.FLG_MOSEPH)[0][0] for z in zs]);anc=sun(t)
        pred=np.array([(anc+calc_at(cum(q,V,d),zs)*360/float(C))%360 for q in variants])
        err=np.abs((pred-truth+180)%360-180);delta=np.abs((pred[1:]-pred[:1]+180)%360-180)
        s=out[lo,tag];s[0]+=len(zs);s[1]+=err.sum(axis=1);s[2]=np.maximum(s[2],delta.max(axis=1))
    print("bad",dict(bad),"tail",dict(max_tail),"zeros",dict(zeros))
    for key,v in out.items():print(key,v[0],v[1]/v[0],v[2])
    print("total valid samples",sum(v[0] for v in out.values()))
    seam()
if __name__=="__main__":main()
