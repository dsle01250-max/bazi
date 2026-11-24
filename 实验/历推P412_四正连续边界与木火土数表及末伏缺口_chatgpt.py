"""P412. Fraction closure, independent source transcription and conditional gap bridge.
The Jupiter amended rows and bridge are hypotheses, not historical emendations.
"""
from fractions import Fraction as F
from bisect import bisect_right
import numpy as np
import swisseph as swe
U,S=3040,1110343
C=F(4441519,12160);Y=F(S,U)
A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0]
H=[Y/24+F(A[i+1]-A[i],U) for i in range(24)]
E=[A[i]-A[i+1] for i in range(24)]
r=[e/h for e,h in zip(E,H)]
def solar_identity():
    for i in range(24):
        j=i if i%6!=5 else i-1
        m=F(E[j]+E[j+1])/(H[j]+H[j+1]);d=r[j]-r[j+1];s=-2*d/(H[j]+H[j+1])
        v=m+d if j==i else m+d+s*H[j]
        assert v*H[i]+s*H[i]**2/2==E[i]
        if j!=i:print("special",i,float(((2*m-d)*H[i]/2-E[i])/U*86400))
def f(d,n=0):return d*760+n
J=[(f(17,332),f(3,332),f(1,357)),(f(112),f(18,656),f(9,337)),(f(27),0,f(2,220)),(f(43),-f(5,369),f(3,475)),(f(43),-f(5,369),f(3,475)),(f(27),0,f(3,210)),(f(112),f(18,65),f(9,337)),(f(17,332),f(3,332),f(1,358))]
M=[(f(71,735),f(54,735),f(38,201)),(f(214),f(136),f(113,596)),(f(60),f(25),f(31,685)),(f(13),0,f(6,693)),(f(31),-f(8,473),f(16,367)),(f(31),-f(8,473),f(16,367)),(f(13),0,f(6,693)),(f(60),f(25),f(31,685)),(f(214),f(136),f(113,596)),(f(71,736),f(54,736),f(38,201))]
Sa=[(f(18,415),f(1,415),480),(f(83),f(7,241),f(2,623)),(f(37,380),0,f(1,208)),(f(50),-f(2,334),f(1,531)),(f(50),-f(2,334),f(1,531)),(f(37,380),0,f(1,208)),(f(83),f(7,241),f(2,623)),(f(18,415),f(1,415),480)]
JK=[(350,281),(350,281),(267,221),(470,403),(510,467),(270,222),(267,227),(350,281)]
SK=[(12,11),(12,11),(10,9),(20,17),(5,4),(20,17),(10,9),(12,11)]
MK=[(127,30),(127,30),(203,54),(203,54),(203,48),(203,48),(203,48),(203,54),(203,54),(127,30),(127,30)]
def tables():
    jc=J.copy();jc[5]=(f(27),0,f(2,220));jc[6]=(f(112),f(18,656),f(9,337));jc[-1]=(f(17,333),f(3,333),f(1,358))
    jc2=jc.copy()
    for i in (2,5):jc2[i]=(f(27),0,f(2,210))
    for name,rows,R in [("J raw",J,F(121257906,100)),("J mirror",jc,F(121257906,100)),("J candidate",jc2,F(121257906,100)),("Mars",M,F(237100386,100)),("Saturn",Sa,F(114939998,100))]:
        P=R/U;D,V,L=[F(sum(z),760) for z in zip(*rows)]
        print(name,"DVL",*[float(x) for x in (D,V,L)],"D-P seconds",float((D-P)*86400),"D-V-Y",D-V-Y,"L/D",float(L/D),"theory",float((P-C)/P),"max phase units",float(max(abs(l-t*(P-C)/P) for t,v,l in rows)))
        if name in ("J candidate","Mars","Saturn"):assert D-V==Y+F(1,U)
    def q(z):
        a,b,c,e=z;return a+(F(b)+F(c,100)+F(e,9600))/760
    for delta,Q,L in [(F(3414,100),(91,238,57,12),(15,166,42,82)),(F(2292,100),(91,237,87,0),(15,166,31,16))]:
        assert 4*q(Q)==24*q(L)==(S+delta)/U
N0=96961740
jd0=swe.julday(723,12,18,0,swe.JUL_CAL)-108.95/360
D0=N0*S//U
R=F(237100386,100);d=F(3202,100);T=(S+d)/U;Q=T/4;L=T/24
rs=[1237,1143,991,781,513,187];Bs=[F(x,2) for x in [2539,2409,2163,1801,1323,729,19]]
def prog(x):
    x=x%T;i=int(x//Q);z=x-i*Q
    if i%2:z=Q-z
    j=min(5,int(z//L));u=(z-j*L)/L
    return (sum(rs[:j])+Bs[j]*u+(Bs[j+1]-Bs[j])*u*u/2)*(1 if i<2 else -1)
kn=np.array([float(i*Y/24+F(a,U)) for i,a in enumerate(A)])
def phase(t):
    n=N0+int((t-jd0)/float(Y))
    while t<jd0+float(F(n*S,U)-D0):n-=1
    while t>=jd0+float(F((n+1)*S,U)-D0):n+=1
    return t-(jd0+float(F(n*S,U)-D0))
def sol(t):return float(np.interp(phase(t),kn,np.array(A)/U))
def sun(t):return (270+360*(phase(t)-sol(t))/float(Y))%360
def wrap(x):return (x+180)%360-180
def gap_diagnostics():
    K=[F(m,760*n) for m,n in MK];ls=[F(0)]
    for t,a,l in M:ls.append(ls[-1]+F(l,760))
    ev=[]
    for n in range(N0-3,N0+59):
        Dn=n*S//U;P=(R-Dn*U%R)/U;O=(n*d%(C*U))/U
        if P>=(n+1)*S//U-Dn:continue
        tc=jd0+Dn-D0+float(P+prog(P-O)*K[0]);a=sol(tc)
        t=tc+a;x=P-O+prog(P-O)*K[0]+F(a)
        b=[prog(x+l)*k for l,k in zip(ls,K)];ds=[v-u for u,v in zip(b,b[1:])]
        days=[F(row[0],760)+z for row,z in zip(M,ds)]
        arcs=[F(row[1],760)+(z if row[1] else 0) for row,z in zip(M,ds)]
        arcs[2]+=ds[3];arcs[7]+=ds[6]
        ev.append((t,float(sum(days)),float(sum(arcs))))
    for lo,hi in [(724,762),(763,779)]:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        tlist=[e[0] for e in ev];gaps=[];overlaps=[];missing=[];err=[]
        for (t,D,a),(t2,_,_) in zip(ev,ev[1:]):
            if t<grid[-1] and t2>=grid[0]:
                z=t2-t-D;(gaps if z>0 else overlaps).append(z)
        for t in grid:
            i=bisect_right(tlist,t)-1;st,D,a=ev[i]
            if t-st>D:
                missing.append(t)
                end=st+D;nextt=ev[i+1][0];l0=sun(st)+a*360/float(C);l1=sun(nextt)
                v=(l0+wrap(l1-l0)*(t-end)/(nextt-end))%360
                err.append(wrap(v-swe.calc_ut(t,swe.MARS,swe.FLG_MOSEPH)[0][0]))
        assert len(missing)==(15 if lo==724 else 8)
        print(lo,hi,len(grid),len(missing),len(gaps),max(gaps),len(overlaps),min(overlaps),np.mean(np.abs(err)))
        print([swe.revjul(t,swe.JUL_CAL)[:3] for t in missing])
if __name__=="__main__":
    solar_identity();tables();gap_diagnostics()
