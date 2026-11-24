"""P409: Dayan Mars coupled day/arc diagnostics. No native absolute ephemeris claim.
Import P408, P405, P406 siblings. Shared sample window; no parameter fitting.
"""
from pathlib import Path
import runpy
import numpy as np
p=runpy.run_path(str(Path(__file__).with_name("历推P408_火星十段变行与十七真实周期_chatgpt.py")))
F,swe,U,S,C,R,N0,T,calc,progress,jul,ROWS,wrap,pos,elong,speed,crossings,q=[p[k] for k in ("F","swe","U","S","C","R","N0","T","calc","progress","jul","ROWS","wrap","pos","elong","speed","crossings","q")]
D=np.array([r[1]/760 for r in ROWS]); arc=np.array([r[2]/760 for r in ROWS])
ls=[F(0)]
for row in ROWS:ls.append(ls[-1]+F(row[3],760))
K=[F(r[4],r[5]*760) for r in ROWS]+[F(127,30*760)]
Y=F(S,U);A=q["A"];knots=[float(x) for x in q["true_knots"]]
jd0=jul(723,12,18)-108.95/360;D0=calc(N0)[0]
def solar_at(t,N):
    n=N
    while t<jd0+float(F(n*S,U)-D0):n-=1
    while t>=jd0+float(F((n+1)*S,U)-D0):n+=1
    x=t-(jd0+float(F(n*S,U)-D0))
    return float(np.interp(x,knots,np.array(A)/U))
def make(t,x,N,mode,h=2):
    b=np.array([float(progress(x+l)*k) for l,k in zip(ls,K)])
    diff=np.diff(b)
    dd=D+diff
    aa=arc.copy()
    if mode>=1:aa[arc!=0]+=diff[arc!=0]
    if mode>=2:
        aa[2]+=diff[3];aa[7]+=diff[6]
        aa[1]+=h*(abs(aa[4])-abs(arc[4]));aa[8]+=h*(abs(aa[5])-abs(arc[5]))
    if mode>=3:
        z=np.r_[0,np.cumsum(dd)]
        f=solar_at(t,N)-solar_at(t+z[1],N)
        g=solar_at(t+z[8],N)-solar_at(t+z[9],N)
        aa[0]+=f;dd[9]+=f
        if mode==4:
            dd[1]+=f;dd[8]-=g;aa[9]-=g;aa[1]-=g
    return dd,aa
def markers(z):return np.array([z[1],(z[3]+z[4])/2,z[5],(z[6]+z[7])/2,z[9],z[10]])
def errors(dd,aa,a,limit):
    z=np.r_[0,np.cumsum(dd)]
    assert min(dd)>0 and not np.any(aa*arc<0)
    for u in range(0,int(limit)+1,5):
        j=min(9,np.searchsorted(z,u,side="right")-1)
        pred=(aa[:j].sum()+aa[j]*(u-z[j])/dd[j])*360/float(C)
        obs=wrap(pos(a+u,swe.MARS)[0]-pos(a,swe.MARS)[0])
        yield wrap(pred-obs)
def main():
    conj=crossings(elong,jul(723,12,1),jul(763,12,31),5,True)
    old=[]
    for N in range(N0,N0+39):
        d,P,O=calc(N)
        if P>=calc(N+1)[0]-d:continue
        t0=jd0+d-D0+float(P);corr=progress(P-O)*K[0];tc=t0+float(corr)
        sol=solar_at(tc,N);old.append((tc+sol,P-O+corr+F(sol),N))
    assert len(old)==len(conj)==18
    e=[[] for _ in range(5)];p=[[] for _ in range(5)]
    closure=[[] for _ in range(5)]
    alt={h:[] for h in [-2,0,2]};arccl={h:[] for h in alt};base=[]
    for (t,x,N),(t2,x2,N2),a,b in zip(old,old[1:],conj,conj[1:]):
        th1,th2=17*360/float(C),16*360/float(C)
        st=crossings(speed,a,b,3);op=crossings(lambda z:wrap(elong(z)-180),a,b,5,True)
        rise=crossings(lambda z:wrap(elong(z)+th1),a,a+200,3,True)
        fall=crossings(lambda z:wrap(elong(z)-th2),b-200,b,3,True)
        actual=np.array([rise[0]-a,st[0]-a,op[0]-a,st[1]-a,fall[0]-a,b-a])
        models=[make(t,x,N,i) for i in range(5)]
        limit=min(b-a,D.sum(),*[dd.sum() for dd,aa in models])
        base.extend(errors(D,arc,a,limit))
        for i,(dd,aa) in enumerate(models):
            z=np.r_[0,np.cumsum(dd)]
            e[i].append(markers(z)-actual)
            p[i].extend(errors(dd,aa,a,limit))
            closure[i].append(z[-1]-(t2-t))
        bet=[progress(x+l)*k for l,k in zip(ls,K)]
        diff=[v-u for u,v in zip(bet,bet[1:])]
        aa=[F(row[2],760)+(di if row[2] else 0) for row,di in zip(ROWS,diff)]
        aa[2]+=diff[3];aa[7]+=diff[6]
        assert sum(aa)==sum(F(row[2],760) for row in ROWS)+bet[-1]-bet[0]
        tbase=jd0+float(F(N*S,U)-D0)
        lon=lambda z:270+(z-tbase-solar_at(z,N))*360/float(Y)
        expected=lon(t2)-lon(t)-360
        for h in alt:
            dd,aa=make(t,x,N,2,h)
            alt[h].extend(errors(dd,aa,a,limit))
            arccl[h].append(aa.sum()*360/float(C)-expected)
    assert len(base)==2616 and all(len(a)==2616 for a in p)
    print("baseline",np.mean(np.abs(base)))
    for i in range(5):
        print(i,np.mean(np.abs(p[i])),np.sqrt(np.mean(np.array(p[i])**2)),np.mean(np.abs(e[i]),axis=0),np.mean(np.abs(closure[i])))
    for h in alt:print("transfer",h,np.mean(np.abs(alt[h])),np.mean(np.abs(arccl[h])))
if __name__=="__main__":main()
