# P400 ChatGPT-Web | Python 3, Swiss Ephemeris 2.10.03, numpy, scipy
from fractions import Fraction as F
import swisseph as s
import numpy as np
from scipy.optimize import brentq
for name,den,ff1,ff2,rr in [('Dayan',760,735,736,473),('Wuji',335,322,323,210)]:
    dur=636+142+F(ff1+ff2,den)
    hidden=108+F(ff1+(ff2 if name=='Dayan' else ff1),den)
    retro=-(16+F(rr*2,den))
    arc=322+retro+hidden
    print(name,float(dur),float(hidden),float(retro),float(arc),float(dur-arc))
Y=F(489428,1340); C=365+F(34270,134000)
P=779+F(122883,134000); D=779+F(310,335)
arc=322-(16+F(420,335))+108+F(644,335)
print('Wuji year, circle, printed period, stages, stage-period, arc, stage-arc-circle',*[float(x) for x in (Y,C,P,D,D-P,arc,D-arc-C)])
print('Yano hidden',float(109+F(289,335)),float(322-(17+F(85,335))+(109+F(289,335))))
for start,delta in [(22,-1.5),(10,1.5)]:
    stepped=sum((start+delta*(i//30))/30 for i in range(274))
    cont=start*274/30+delta/2*(274/30)**2
    print('QR ramp',start,stepped,cont)
def jd(y,m,d):return s.julday(y,m,d,0,s.JUL_CAL)
def pos(t,p):return s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_SPEED)[0]
def wrap(x):return (x+180)%360-180
def elong(t):return wrap(pos(t,s.MARS)[0]-pos(t,s.SUN)[0])
t0=jd(794,1,1); t1=jd(873,1,1)
def events(angle):
    prev=None; out=[]
    for t in np.arange(t0,t1+5,5):
        e=elong(t)
        if prev and prev[1]>angle>=e and prev[1]-e<100:
            out.append(brentq(lambda u:elong(u)-angle,prev[0],t))
        prev=(t,e)
    return out
rows=[77,77,101,134,30,74,59,79,144,82,69,71,100,89,71,72,87,102,74,68,107]
for a in (17,14,20):
    eve=events(a); morn=events(-a)
    pairs=[(t,next((u for u in morn if u>t),None)) for t in eve]
    pairs=[(t,u) for t,u in pairs if u is not None and u-t<300]
    dur=np.array([u-t for t,u in pairs])
    arcs=np.array([(pos(u,s.MARS)[0]-pos(t,s.MARS)[0])%360*365.25/360 for t,u in pairs])
    print(a,len(eve),len(morn),len(pairs),dur.min(),dur.max(),dur.mean(),arcs.min(),arcs.max(),arcs.mean(),np.mean(abs(arcs-99.60810810810813)),np.mean(abs(arcs-(108+644/335))))
    print('P399 pooled range only',sum(arcs.min()<=x<=arcs.max() for i,x in enumerate(rows) if i!=6))
    print('dur/arcs',list(zip(np.round(dur,3),np.round(arcs,3))))
assert 636==274+13+62+13+274
