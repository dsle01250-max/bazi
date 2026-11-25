"""P426: exact calendar phase identity and independent modern node control.
Modern orbital elements are used ONLY in the separate geometry control.
Run: python this_file.py (requires numpy, pyswisseph).
"""
from fractions import Fraction as F
import numpy as np
import swisseph as swe
U,S,N0=3040,1110343,96961740
Y,C=F(S,U),F(4441519,12160)
jd0=swe.julday(723,12,18,0,swe.JUL_CAL)-108.95/360
def f(a,b=0):return F(a*760+b,760)
J=[(f(17,332),f(3,332),f(1,357)),(f(112),f(18,656),f(9,337)),(f(27),0,f(2,220)),(f(43),-f(5,369),f(3,475)),(f(43),-f(5,369),f(3,475)),(f(27),0,f(3,210)),(f(112),f(18,65),f(9,337)),(f(17,332),f(3,332),f(1,358))]
Jc=J.copy();Jc[2]=Jc[5]=(f(27),0,f(2,210));Jc[6]=(f(112),f(18,656),f(9,337));Jc[-1]=(f(17,333),f(3,333),f(1,358))
M=[(f(71,735),f(54,735),f(38,201)),(f(214),f(136),f(113,596)),(f(60),f(25),f(31,685)),(f(13),0,f(6,693)),(f(31),-f(8,473),f(16,367)),(f(31),-f(8,473),f(16,367)),(f(13),0,f(6,693)),(f(60),f(25),f(31,685)),(f(214),f(136),f(113,596)),(f(71,736),f(54,736),f(38,201))]
Sa=[(f(18,415),f(1,415),f(0,480)),(f(83),f(7,241),f(2,623)),(f(37,380),0,f(1,208)),(f(50),-f(2,334),f(1,531)),(f(50),-f(2,334),f(1,531)),(f(37,380),0,f(1,208)),(f(83),f(7,241),f(2,623)),(f(18,415),f(1,415),f(0,480))]
V0=[(f(41,719),f(52,719)),(f(171),f(206)),(f(12),f(12)),(f(42),f(31)),(f(8),0),(f(10),-f(5)),(f(6),-f(5))]
Me0=[(f(16,715),f(33,715)),(f(12),f(17)),(f(9),f(9)),(f(6),f(4)),(f(3),0),(f(11),-f(6))]
def inner(r):return [(a,b,a) for a,b in r+r[::-1]]
pars={"J":(J,121257906,3414,swe.JUPITER),"Jc":(Jc,121257906,3414,swe.JUPITER),"M":(M,237100386,3202,swe.MARS),"S":(Sa,114939998,2292,swe.SATURN),"V":(inner(V0),177503012,3053,swe.VENUS),"Me":(inner(Me0),35227972,13678,swe.MERCURY)}
wins=[(724,762),(763,779),(780,799),(800,819)]
def ancient():
    for name,(rows,R,delta,p) in pars.items():
        P=F(R,100*U);dd=F(delta,100*U);T=Y+dd
        D,V,L=map(sum,zip(*rows))
        Q=P*Y/(P+Y if name in ("V","Me") else P-Y)
        print(name,"P,T,D,V,L",*[float(a) for a in (P,T,D,V,L)],"L-P+T",float(L-P+T),"L-P+Y",float(L-P+Y),"T-C",float(T-C),"phase period",float(T*D/L),"beat-derived orbit",float(Q),"L/D range",min(float(c/a) for a,b,c in rows),max(float(c/a) for a,b,c in rows),"zero D,V,L",[sum(row[i]==0 for row in rows) for i in range(3)],"negative V",sum(row[1]<0 for row in rows))
        ev=[]
        for n in range(N0-3,N0+102):
            Dn=n*S//U;frac=n*Y-Dn;q=n*dd//C;O=n*dd-q*C
            z=(-F(Dn))%P
            while z<(n+1)*S//U-Dn:
                ev.append((n,Dn+z,z-O,frac,q));z+=P
        assert all(b[1]-a[1]==P for a,b in zip(ev,ev[1:]))
        for a,b in zip(ev,ev[1:]):
            assert b[2]-a[2]==P-(b[0]-a[0])*T+(b[3]-a[3])+(b[4]-a[4])*C
        print("phase",name,len(ev),sum(b[4]!=a[4] for a,b in zip(ev,ev[1:])),float((L-P+T/2)%T-T/2),"offset",float(N0*dd%C),"conditional origin",float((270+360*(N0*dd%C)/Y)%360))
def modern():
    flags=swe.FLG_MOSEPH|swe.FLG_J2000;tt0=jd0+swe.deltat(jd0)
    for name,(rows,R,delta,p) in pars.items():
        if name=="Jc":continue
        el=swe.get_orbital_elements(tt0,p,flags)
        print(name,"epoch elements",el[:12])
        out=[]
        for lo,hi in wins:
            grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
            tts=np.array([t+swe.deltat(t) for t in grid])
            M0=np.deg2rad((el[6]+el[11]*(tts-tt0))%360);E=M0.copy()
            for _ in range(12):E-=(E-el[1]*np.sin(E)-M0)/(1-el[1]*np.cos(E))
            nu=2*np.arctan2(np.sqrt(1+el[1])*np.sin(E/2),np.sqrt(1-el[1])*np.cos(E/2))
            keps=np.sign(np.sin(nu+np.deg2rad(el[4])))
            geo=np.array([swe.calc_ut(t,p,flags|swe.FLG_TRUEPOS|swe.FLG_NONUT)[0][:2] for t in grid])
            hel=np.array([swe.calc_ut(t,p,flags|swe.FLG_HELCTR|swe.FLG_TRUEPOS|swe.FLG_NONUT)[0][:2] for t in grid])
            hsign=np.sign(np.sin(np.deg2rad(hel[:,0]-el[3])))
            gsign=np.sign(np.sin(np.deg2rad(geo[:,0]-el[3])))
            truth=np.sign(geo[:,1])
            out.append([len(grid),sum(keps==truth),sum(hsign==truth),sum(gsign==truth),sum(np.sign(hel[:,1])==truth),sum(truth>0)])
        print("windows",name,out,"total",np.sum(out,axis=0))
if __name__=="__main__":
    print(swe.version);ancient();modern()
