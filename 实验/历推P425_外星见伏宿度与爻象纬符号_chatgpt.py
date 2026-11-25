"""P425. Frozen outer-planet longitude, visibility and latitude-sign controls.
Only Moshier scoring uses modern planet positions. Four windows, five-day Julian grid.
The latitude mapping and display truncation are conditional candidates.
"""
from pathlib import Path
from bisect import bisect_right
import runpy
g=runpy.run_path(str(Path(__file__).with_name("历推P412_四正连续边界与木火土数表及末伏缺口_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
Jc=J.copy()
Jc[2]=Jc[5]=(f(27),0,f(2,210))
Jc[6]=(f(112),f(18,656),f(9,337))
Jc[-1]=(f(17,333),f(3,333),f(1,358))
params={"J raw":(J,JK,121257906,3414,[773,721,630,500,331,123],swe.JUPITER,14),
        "J candidate":(Jc,JK,121257906,3414,[773,721,630,500,331,123],swe.JUPITER,14),
        "Mars":(M,MK,237100386,3202,[1237,1143,991,781,513,187],swe.MARS,17),
        "Saturn":(Sa,SK,114939998,2292,[1684,1544,1330,1042,680,244],swe.SATURN,17)}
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
    for n in range(N0-3,N0+102):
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
        ev.append((t,days,arcs,float(x),np.array(ls,dtype=float),float(T)))
    return ev
EV={k:events(*v[:5]) for k,v in params.items()}
width=[F(x,4) for x in [94,30,45,40,71,69,39,70,51,59,44,65,4,37,120,11,57,27,75,77,75,52,38,63,20,19,68,41]]
assert sum(width)==F(1461,4)
ww=width.copy();ww[3]+=C-sum(ww);bb=np.r_[0,np.cumsum([float(a) for a in ww])]
def run(k,lo,hi):
    rows,_,_,_,_,p,th=params[k];ev=EV[k]
    grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
    ts=[e[0] for e in ev];out=[]
    for t in grid:
        i=bisect_right(ts,t)-1;st,D,V,x,L,T=ev[i]
        B=np.r_[0,np.cumsum(D)];A0=np.r_[0,np.cumsum(V)]
        u=t-st
        if u>=B[-1]:continue
        j=np.searchsorted(B,u,side="right")-1
        z=u-B[j];p0=(sun(st)+(A0[j]+z*V[j]/D[j])*360/float(C))%360
        real=swe.calc_ut(t,p,swe.FLG_MOSEPH)[0];ss=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
        e=wrap(p0-sun(t))*float(C)/360;er=wrap(real[0]-ss)*float(C)/360
        cl=lambda e:0 if abs(e)<=th-1 else 2 if abs(e)>=th else 1
        h=cl(e);hr=cl(er);half=1 if j<len(D)/2 else -1
        x0=(x+L[j])%T;sgn=(1 if x0<T/2 else -1)*half
        rem=T/2-x0%(T/2);ell=L[j+1]-L[j]
        flip=z>rem*D[j]/ell
        wrong=z>rem  # Wrong-unit control: elapsed day substituted for phase degree.
        truth=np.sign(real[1])
        side_eligible=h==2 and abs(e)<175*float(C)/360
        coord=((p0-270)*float(C)/360+8.573381990)%float(C)
        ii=np.searchsorted(bb,coord,side="right")-1;local=coord-bb[ii]
        assert 0<=local<float(ww[ii])+1e-10
        loss=local-np.floor(local*10)/10
        assert 0<=loss<.10000000001
        out.append((t,abs(wrap(p0-real[0])),h,hr,j==0 or j==len(D)-1,sgn==truth,(-sgn if flip else sgn)==truth,(-sgn if wrong else sgn)==truth,flip,wrong,side_eligible,side_eligible and e*half>0,loss))
    return np.array(out)
if __name__=="__main__":
    wins=[(724,762),(763,779),(780,799),(800,819)]
    res={(k,lo):run(k,lo,hi) for lo,hi in wins for k in params}
    for lo,hi in wins:
        for k in params:
            a=res[k,lo];h=a[:,2];r=a[:,3];fu=a[:,4].astype(bool);clear=(h!=1)&(r!=1)
            print(lo,k,len(a),a[:,1].mean(),[sum(h==i) for i in range(3)],sum(clear),sum(clear&(h==r)),sum(fu&(h==2)),sum(~fu&(h==0)),a[:,5:12].sum(axis=0).astype(int))
        assert np.array_equal(res["J raw",lo][:,0],res["J candidate",lo][:,0])
    for k in params:
        a=np.concatenate([res[k,lo] for lo,_ in wins]);h=a[:,2];r=a[:,3];fu=a[:,4].astype(bool);clear=(h!=1)&(r!=1)
        print(k,"N",len(a),"clear",sum(clear),"agree",sum(clear&(h==r)),"latitude",a[:,5:8].sum(axis=0),"flips",a[:,8:10].sum(axis=0),"fu/seen",sum(fu&(h==2)),sum(~fu&(h==0)),"side",a[:,10:12].sum(axis=0),"display",a[:,12].mean(),a[:,12].max(),"visible latitude",a[h==2,5:8].mean(axis=0))
