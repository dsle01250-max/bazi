"""P413: common outer-planet conditional ephemeris. No modern positions used as predictors."""
from pathlib import Path
import runpy
g=runpy.run_path(str(Path(__file__).with_name("历推P412_四正连续边界与木火土数表及末伏缺口_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
Jc=J.copy()
Jc[2]=(f(27),0,f(2,210));Jc[5]=Jc[2];Jc[6]=(f(112),f(18,656),f(9,337));Jc[-1]=(f(17,333),f(3,333),f(1,358))
def events(rows,ks,R,d,rs):
    R=F(R,100);d=F(d,100);T=(S+d)/U;Q=T/4;L=T/24
    c=2*rs[1]-rs[0]-rs[2]
    B=[None]+[F(rs[i]+rs[i+1],2)+F(c,4) for i in range(4)]
    B[0]=2*rs[0]-B[1];B.append(2*rs[4]-B[4]);B.append(2*rs[5]-B[5])
    def prog(x):
        x=x%T;i=int(x//Q);z=x-i*Q
        if i%2:z=Q-z
        j=min(5,int(z//L));u=(z-j*L)/L
        return (sum(rs[:j])+B[j]*u+(B[j+1]-B[j])*u*u/2)*(1 if i<2 else -1)
    K=[F(m,760*n) for m,n in ks+[ks[0]]];ls=[F(0)]
    for t,a,l in rows:ls.append(ls[-1]+F(l,760))
    ev=[]
    for n in range(N0-3,N0+59):
        Dn=n*S//U;P=(R-Dn*U%R)/U;O=(n*d%(C*U))/U
        if P>=(n+1)*S//U-Dn:continue
        tc=jd0+Dn-D0+float(P+prog(P-O)*K[0]);a=sol(tc)
        t=tc+a;x=P-O+prog(P-O)*K[0]+F(a)
        bb=[prog(x+l)*k for l,k in zip(ls,K)];ds=[v-u for u,v in zip(bb,bb[1:])]
        days=np.array([float(F(row[0],760)+z) for row,z in zip(rows,ds)])
        arcs=np.array([float(F(row[1],760)+(z if row[1] else 0)) for row,z in zip(rows,ds)])
        for i,row in enumerate(rows):
            if row[1]==0:
                j=i-1 if i<len(rows)/2 else i+1
                arcs[j]+=float(ds[i])
        ev.append((t,days,arcs))
    return ev
params={"J raw":(J,JK,121257906,3414,[773,721,630,500,331,123],swe.JUPITER),"J candidate":(Jc,JK,121257906,3414,[773,721,630,500,331,123],swe.JUPITER),"Saturn":(Sa,SK,114939998,2292,[1684,1544,1330,1042,680,244],swe.SATURN),"Mars":(M,MK,237100386,3202,[1237,1143,991,781,513,187],swe.MARS)}
def calc(t,p):return swe.calc_ut(t,p,swe.FLG_MOSEPH)[0][0]
def actual(p,lo,hi):
    start=swe.julday(lo,1,1,0,swe.JUL_CAL);end=swe.julday(hi+1,1,1,0,swe.JUL_CAL)
    def gg(t):return wrap(calc(t,p)-calc(t,swe.SUN))
    roots=[];a=start;ga=gg(a)
    while a<end:
        b=min(a+5,end);gb=gg(b)
        if ga*gb<0 and abs(ga-gb)<180:
            l,h=a,b
            for _ in range(32):
                m=(l+h)/2
                if gg(m)*ga>0:l=m
                else:h=m
            roots.append((l+h)/2)
        a=b;ga=gb
    return roots
def score(ev,p,rows,lo,hi):
    grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
    ts=[e[0] for e in ev];err=[];bad=0
    for t in grid:
        i=bisect_right(ts,t)-1;st,ds,ar=ev[i];bounds=np.r_[0,np.cumsum(ds)]
        if np.any(ds<=0):bad+=1;continue
        j=bisect_right(bounds,t-st)-1
        if j>=len(ds):continue
        v=sun(st)+(sum(ar[:j])+ar[j]*(t-st-bounds[j])/ds[j])*360/float(C)
        err.append(wrap(v-calc(t,p)))
    roots=actual(p,lo,hi)
    inds=[min(range(len(ts)),key=lambda i:abs(ts[i]-r)) for r in roots]
    rr=[ts[i]-r for i,r in zip(inds,roots)]
    pred_count=sum(grid[0]<=t<swe.julday(hi+1,1,1,0,swe.JUL_CAL) for t in ts)
    return dict(roots=len(roots),pred_count=int(pred_count),unique=len(set(inds)),conj_MAE=float(np.mean(np.abs(rr))),n=len(grid),covered=len(err),mae=float(np.mean(np.abs(err))),rmse=float(np.sqrt(np.mean(np.square(err)))),max=float(max(np.abs(err))),bad=bad,minD=float(min(min(e[1]) for e in ev)),reverse=int(sum(sum((np.array([r[1] for r in rows])!=0)&(np.sign(e[2])!=np.sign([r[1] for r in rows]))) for e in ev)))
if __name__=="__main__":
    for name,(*pp,p) in params.items():
        ev=events(*pp)
        for lo,hi in [(724,762),(763,779)]:
            print(name,lo,hi,score(ev,p,pp[0],lo,hi))
