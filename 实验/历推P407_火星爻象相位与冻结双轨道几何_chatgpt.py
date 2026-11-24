"""P407 frozen-era geometry controls, NOT historical Dayan reconstruction.
Requires P405, P406 sibling scripts and Swiss Ephemeris. No fitting to event residuals.
"""
from pathlib import Path
import runpy
from math import atan2, radians, degrees, sin, cos, sqrt, hypot, asin
from statistics import mean
from bisect import bisect_right
p=runpy.run_path(str(Path(__file__).with_name("历推P405_大衍火星历元异文与现代会合对抗_chatgpt.py")))
q=runpy.run_path(str(Path(__file__).with_name("历推P406_太阳先后与年度相位不变量_chatgpt.py")))
F,swe,U,S,C,R,N0,T,calc,progress,jul,elong,root,lam=[p[k] for k in ("F","swe","U","S","C","R","N0","T","calc","progress","jul","elong","root","lam")]
Y=F(S,U); A=q["A"]; knots=[float(x) for x in q["true_knots"]]
K=F(127,30*760)
jd0=jul(723,12,18)-108.95/360; D0=calc(N0)[0]
def signed(a):return (a+180)%360-180
def solar_at(tc,N):
    n=N
    while tc<jd0+float(F(n*S,U)-D0):n-=1
    while tc>=jd0+float(F((n+1)*S,U)-D0):n+=1
    x=(tc-(jd0+float(F(n*S,U)-D0)))%float(Y)
    j=bisect_right(knots,x)-1
    f=(x-knots[j])/(knots[j+1]-knots[j])
    return (A[j]+f*(A[j+1]-A[j]))/U
def ecenter(Mdeg,e):
    M=radians(signed(Mdeg)); E=M
    for _ in range(12):E-=(E-e*sin(E)-M)/(1-e*cos(E))
    nu=atan2(sqrt(1-e*e)*sin(E),cos(E)-e)
    return signed(degrees(nu-M))
def main():
    M=swe.get_orbital_elements(jd0+swe.deltat(jd0),swe.MARS,swe.FLG_MOSEPH)
    E=swe.get_orbital_elements(jd0+swe.deltat(jd0),swe.EARTH,swe.FLG_MOSEPH)
    vx=M[1]*cos(radians(M[5]))+E[1]*cos(radians(E[5]))
    vy=M[1]*sin(radians(M[5]))+E[1]*sin(radians(E[5]))
    phi=degrees(atan2(vy,vx))%360
    a,end=jul(723,12,1),jul(763,12,31);roots=[];fa=elong(a)
    while a<end:
        b=a+5;fb=elong(b)
        if fa*fb<=0 and abs(fa-fb)<180:roots.append(root(elong,a,b))
        a,fa=b,fb
    rows=[]
    for N in range(N0,N0+39):
        D,P,O=calc(N)
        if P>=calc(N+1)[0]-D:continue
        t0=jd0+D-D0+float(P);t=min(roots,key=lambda t:abs(t-t0))
        f=F(N*S%U,U)
        lon=(270+float(P-f)/float(Y)*360)%360
        origin=(270+float(O)*360/float(C/U))%360
        c=float(progress(P-O)*K)
        out=[t0+c+solar_at(t0+c,N)-t]
        for o in [origin,M[5],phi]:
            cc=float(progress(F((lon-o)%360/360)*T)*K)
            out.append(t0+cc+solar_at(t0+cc,N)-t)
        shift=degrees(2*(M[1]*sin(radians(lon-M[5]))+E[1]*sin(radians(lon-E[5]))))/(E[11]-M[11])
        out.append(t0+shift-t)
        for mars,earth in [(True,True),(True,False),(False,True)]:
            def fn(dt):
                cm=ecenter(lon-M[5]+M[11]*dt,M[1]) if mars else 0
                ce=ecenter(lon+180-E[5]+E[11]*dt,E[1]) if earth else 0
                return (M[11]-E[11])*dt+cm-ce
            assert fn(-60)*fn(60)<0
            out.append(t0+root(fn,-60,60)-t)
        rows.append((t,*out))
    assert len(rows)==len(set(r[0] for r in rows))==18
    for i in range(1,9):
        e=[r[i] for r in rows];print(i,mean(abs(x) for x in e),sqrt(mean(x*x for x in e)))
    print("phi",phi,"amp",degrees(2*hypot(vx,vy)))
    assert abs(mean(abs(r[1]) for r in rows)-6.245694089551559)<1e-8
if __name__=="__main__":main()
