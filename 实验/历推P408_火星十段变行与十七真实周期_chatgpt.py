"""P408: Dayan Mars ten-stage phase and relative shape diagnostics.
Actual-conjunction anchors isolate motion shape; this is not native absolute ephemeris.
Requires P405/P406 siblings, numpy, scipy, swisseph.
"""
from pathlib import Path
import runpy
from fractions import Fraction as F
from scipy.optimize import brentq
import numpy as np
p=runpy.run_path(str(Path(__file__).with_name("历推P405_大衍火星历元异文与现代会合对抗_chatgpt.py")))
q=runpy.run_path(str(Path(__file__).with_name("历推P406_太阳先后与年度相位不变量_chatgpt.py")))
swe,U,S,C,R,N0,T,calc,progress,jul=[p[k] for k in ("swe","U","S","C","R","N0","T","calc","progress","jul")]
C=C/U
ROWS=[
("合后伏",71*760+735,54*760+735,38*760+201,127,30,-7,5),
("前疾",214*760,136*760,113*760+596,127,30,-4,9),
("前迟",60*760,25*760,31*760+685,203,54,-4,1),
("前留",13*760,0,6*760+693,203,54,0,1),
("前退",31*760,-(8*760+473),16*760+367,203,48,-5,6),
("后退",31*760,-(8*760+473),16*760+367,203,48,5,6),
("后留",13*760,0,6*760+693,203,48,0,1),
("后迟",60*760,25*760,31*760+685,203,54,4,1),
("后疾",214*760,136*760,113*760+596,203,54,4,9),
("合前伏",71*760+736,54*760+736,38*760+201,127,30,7,5)]
def wrap(a):return (a+180)%360-180
def pos(t,p):return swe.calc_ut(t,p,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
def elong(t):return wrap(pos(t,swe.MARS)[0]-pos(t,swe.SUN)[0])
def speed(t):return pos(t,swe.MARS)[3]
def crossings(fn,a,b,step=3,wrapcheck=False):
    out=[];fa=fn(a)
    while a<b:
        z=min(a+step,b);fz=fn(z)
        if fa*fz<0 and (not wrapcheck or abs(fa-fz)<180):
            out.append(brentq(fn,a,z,xtol=1e-8))
        a,fa=z,fz
    return out
def main():
    sums=[sum(F(r[i],760) for r in ROWS) for i in (1,2,3)]
    print("sums",list(map(float,sums)))
    for n,t,a,l,m,d,s,h in ROWS:
        D,A,L=F(t,760),F(a,760),F(l,760)
        dv=F(s,h*760)
        v0=A/D-dv*(D-1)/2;v1=v0+dv*(D-1)
        assert (v0+v1)*D/2==A
        print(n,float(L/D),float(v0),float(v1))
    ts=np.r_[0,np.cumsum([r[1]/760 for r in ROWS])]
    arcs=np.r_[0,np.cumsum([r[2]/760*360/float(C) for r in ROWS])]
    th1,th2=17*360/float(C),16*360/float(C)
    conj=crossings(elong,jul(723,12,1),jul(763,12,31),5,True)
    assert len(conj)==18
    jd0=jul(723,12,18)-108.95/360;D0=calc(N0)[0]
    Y=F(S,U);A=q["A"];knots=[float(x) for x in q["true_knots"]]
    old=[]
    for N in range(N0,N0+39):
        D,P,O=calc(N)
        if P>=calc(N+1)[0]-D:continue
        t0=jd0+D-D0+float(P);corr=progress(P-O)*F(127,30*760);tc=t0+float(corr)
        n=N
        while tc<jd0+float(F(n*S,U)-D0):n-=1
        while tc>=jd0+float(F((n+1)*S,U)-D0):n+=1
        x=(tc-(jd0+float(F(n*S,U)-D0)))%float(Y)
        sol=float(np.interp(x,knots,np.array(A)/U))
        old.append((tc+sol,P-O+corr+F(sol),N))
    assert len(old)==18
    print("P406 baseline",np.mean([abs(z[0]-t) for z,t in zip(old,conj)]))
    ls=[F(0)]
    for r in ROWS:ls.append(ls[-1]+F(r[3],760))
    K=[F(r[4],r[5]*760) for r in ROWS]+[F(127,30*760)]
    ev=[];eadj=[];curves=[];phase_errors=[];durerrs=[];mins=[];maxs=[]
    for (dt,x,N),(dt2,x2,N2),a,b in zip(old,old[1:],conj,conj[1:]):
        s=crossings(speed,a,b,3)
        op=crossings(lambda t:wrap(elong(t)-180),a,b,5,True)
        rise=crossings(lambda t:wrap(elong(t)+th1),a,a+200,3,True)
        fall=crossings(lambda t:wrap(elong(t)-th2),b-200,b,3,True)
        assert len(s)==2 and len(op)==len(rise)==len(fall)==1
        actual=np.array([rise[0]-a,s[0]-a,op[0]-a,s[1]-a,fall[0]-a,b-a])
        def markers(z):return np.array([z[1],(z[3]+z[4])/2,z[5],(z[6]+z[7])/2,z[9],z[10]])
        ev.append(markers(ts)-actual)
        B=[progress(x+l)*k for l,k in zip(ls,K)]
        diff=np.array([float(B[i+1]-B[i]) for i in range(10)])
        tsc=np.r_[0,np.cumsum(np.diff(ts)+diff)]
        eadj.append(markers(tsc)-actual)
        phase_errors.append(float((x+ls[-1]-x2+T/2)%T-T/2))
        durerrs.append(tsc[-1]-(dt2-dt));mins.append(min(np.diff(tsc)));maxs.append(max(abs(diff)))
        for u in range(0,int(min(b-a,ts[-1]))+1,5):
            i=min(9,np.searchsorted(ts,u,side="right")-1)
            D,A=ROWS[i][1]/760,ROWS[i][2]/760
            diff=ROWS[i][-2]/(760*ROWS[i][-1]);v=u-ts[i]
            pred=arcs[i]+(A/D*v+diff*(v*v-D*v)/2)*360/float(C)
            const=arcs[i]+A/D*v*360/float(C)
            obs=wrap(pos(a+u,swe.MARS)[0]-pos(a,swe.MARS)[0])
            curves.append((wrap(pred-obs),wrap(const-obs)))
    assert len(ev)==17 and len(curves)==2637
    print("event MAE",np.mean(np.abs(ev),axis=0),np.mean(np.abs(eadj),axis=0))
    print("curve MAE/RMSE",np.mean(np.abs(curves),axis=0),np.sqrt(np.mean(np.array(curves)**2,axis=0)))
    print("phase closure",min(phase_errors),max(phase_errors))
    print("date closure",min(durerrs),max(durerrs),np.mean(np.abs(durerrs)))
    print("min duration/max correction",min(mins),max(maxs))
if __name__=="__main__":main()
