# GZ523 actual Python experiment, reconstructed wrapper over immutable GZ521 data.
# Uploaded wrapper not separately CLI-run; independently executed equivalent blocks.
from pathlib import Path
import runpy
import numpy as np
from fractions import Fraction as Q
import swisseph as s
g=runpy.run_path(str(Path(__file__).with_name("GZ521_火星周率异文与双列留点留出_chatgpt.py")))
D,dd,dl,c,fc,solar,phases,events,stations,p=[g[k] for k in ("D","dd","dl","c","fc","solar","phases","events","stations","p")]
L=np.r_[0,np.cumsum(dl)]
def baseline(r):
    y,w,d,x,t,pred,t1,t2=r
    f=np.array([fc(q) for q in phases(x,"lower",True)]);f[1]*=.9
    pts=w+d+D+f
    for j in [0,1,11,12]:pts[j]-=solar(d+D[j]+f[j])
    return pts,f
def gate(a,k=2.6):
    H=182.62;a=a%(2*H);sign=1 if a<=H else -1;u=a if sign==1 else a-H
    return sign*(.04*u if u<=72 else k/100*(H-u))
def adjusted(r):
    pts,f=baseline(r);y,w,d,x,*_=r;a=L+f
    front=gate(124.5-a[4]);back=3*gate(246.25+a[7])
    pts[5]=w+d+D[5]+f[4]+front;pts[8]+=back
    return pts
def score(rows,func):
    q=[]
    for r in rows:
        pts=func(r);t1,t2=r[-2:]
        q.append([pts[4]<=t1<=pts[5],pts[7]<=t2<=pts[8],abs((pts[4]+pts[5])/2-t1),abs((pts[7]+pts[8])/2-t2)])
    a=np.array(q);return a[:,:2].sum(0),np.sum(a[:,:2].sum(1)==2),a[:,2:].mean(0)
def lon(t):return s.calc_ut(t,s.MARS,s.FLG_MOSEPH)[0][0]
def wrap(x):return (x+180)%360-180
def test_motion(rows):
    result=[]
    for r in rows:
        t,f=baseline(r);a=L+f;G=gate(124.5-a[4])
        for j,kind in [(3,"pre"),(8,"post")]:
            T=t[j+1]-t[j]
            arc=(a[j+1]-a[j])*360/365.25
            arc2=arc+G/3*360/365.25 if j==3 else arc
            assert T>0
            n=int(T);tau=np.arange(1,n+1)/T
            actual=np.array([wrap(lon(t[j]+i)-lon(t[j])) for i in range(1,n+1)])
            endpoint=wrap(lon(t[j+1])-lon(t[j]))
            shape=2*tau-tau*tau if kind=="pre" else tau*tau
            es=[np.mean(abs(arc*tau-actual)),np.mean(abs(arc*shape-actual)),np.mean(abs(arc2*tau-actual)),np.mean(abs(arc2*shape-actual))]
            result.append((kind,n,T,arc,arc2,endpoint,*es,abs(arc-endpoint),abs(arc2-endpoint)))
    return result
if __name__=="__main__":
    checks=bad=0
    for n in range(2,121):
        for v0,v1 in [(Q(7,10),Q(0)),(Q(0),Q(7,10)),(Q(-1,10),Q(-4,10))]:
            delta=(v1-v0)/(n-1);seq=[v0+i*delta for i in range(n)]
            for k in range(1,n+1):
                assert sum(seq[:k])==k*(2*v0+(k-1)*delta)/2
                checks+=1
            assert sum(seq)==n*(v0+v1)/2
            bad+=sum(v0+i*(v1-v0)/n for i in range(n))!=sum(seq)
    print("exact prefix equality",checks,"wrong denominator failures",bad)
    n=64;A=Q(23);v0=2*A/n;v1=Q(0)
    print("N64 A23",float(v0),float((v1-v0)/(n-1)),float(sum(v0+i*(v1-v0)/n for i in range(n))))
    samples=[stations(events(range(900,1126),p)),stations(events(list(range(800,900))+list(range(1126,1226)),p)),stations(events(list(range(700,800))+list(range(1226,1326)),p))]
    print(s.version,[len(z) for z in samples],D[-1],L[-1])
    for rows in samples:
        print(len(rows),score(rows,lambda r:baseline(r)[0]),score(rows,adjusted))
        print("front station before start",sum(r[-2]<baseline(r)[0][4] for r in rows))
        rr=test_motion(rows)
        for kind in ["pre","post"]:
            m=np.array([r[1:] for r in rr if r[0]==kind])
            print(len(rows),kind,"days",sum(m[:,0]),"MAE equal event",m[:,5:9].mean(0),"daily weighted",np.average(m[:,5:9],axis=0,weights=m[:,0]),"endpoint",m[:,9:].mean(0),"improved",np.sum(m[:,6]<m[:,5]),"frontcorrect",np.sum(m[:,8]<m[:,6]))
# The continuous shape test is NOT integer native daily rates and not absolute longitude.
# Modern longitude at segment start is used only to define relative displacement.
# Existing 294 events are reused; no newly held-out historical events.
