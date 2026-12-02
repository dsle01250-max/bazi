# GZ544 consolidated equivalent of actual Python blocks; not independently CLI-run.
import numpy as np, swisseph as s
from fractions import Fraction as F
from scipy.optimize import brentq
U=10100;Y=F(3688970,U);C=F("3689088.99")/U;M=F(298259,U);N=F("274843.2279")/U
Nh=F("137421.6121")/U;Nm=F("23415.7721")/U;Nw=F("149129.5")/U
assert M-N==Nm and Nw==M/2
print(s.version,float(N),float(Nh),float(N/2-Nh),float(M-N))
Ap=F("278301.0165")/U;H=365.25
rates=np.array([[1215,1230,1249,1271,1293,1315,1338],[1362,1383,1407,1429,1451,1470,1485],[1485,1470,1451,1429,1407,1385,1362],[1338,1315,1293,1271,1249,1230,1215]])
edges=np.array([float(k*Ap/4+i) for k in range(4) for i in range(7)]+[float(Ap)])
v=np.r_[rates.ravel(),rates[0,0]]/101
cum=np.r_[0,np.cumsum(v[:-1]*np.diff(edges))]
def E(q):
    q=q%float(Ap);j=np.searchsorted(edges,q,side="right")-1
    return cum[j]+v[j]*(q-edges[j])-cum[-1]*q/float(Ap)
Karr=np.array([[0,1086,2002,2748,3324,3730,3966],[4031,3946,2710,3304,2728,1982,1066],[0,1086,2002,2748,3314,3730,3964],[4031,3946,3710,3304,2728,1982,1066]],float)/U
Karr[2:]*=-1
def K(q):return np.interp(q%float(Ap),edges,np.r_[Karr.ravel(),0])
def W(y):
    w=F((716497+y-1001)*3688970,U)%60
    ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==int(w)]
    assert len(ds)==1
    return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-114.35/360+float(w%1)
def Z(y):
    a=716497+y-1001;w=(123+float((a*Y)%C))%float(C)-75
    return 74.75+.893*w
flags=s.FLG_MOSEPH|s.FLG_NONUT
def beta(t):return s.calc_ut(t,s.MOON,flags)[0][1]
def lon(t,p):return s.calc_ut(t,p,flags)[0][0]
def wrap(x):return (x+180)%360-180
V=float(C/N)
def phase(y,t):
    A=716497+y-1001;d=t-W(y);p=float(A*Y%N)+d;q=float(A*Y%Ap)+d
    return np.array([p,p+E(q)/V,p-E(q)/V,p+45/572*K(q),p-45/572*K(q)])
def mo(y,t):
    A=716497+y-1001;d=t-W(y);q=float(A*Y%Ap)+d;l=float(A*Y%M)
    return Z(y)+d+float(C/M)*((l+d)%float(M))+E(q)
def angle_pred(y,t):
    moon=s.fixstar2_ut("Spica",t,flags)[0][0]+mo(y,t)*360/H
    return (moon-360*phase(y,t)/float(N)+180)%360
def plane_project(u,i):
    a=np.radians(u);inc=np.radians(i)
    return np.degrees(np.arctan2(np.sin(a)*np.cos(inc),np.cos(a)))%360,np.degrees(np.arcsin(np.sin(inc)*np.sin(a)))
def plane_inverse(lam,i):
    a=np.radians(lam);inc=np.radians(i)
    return np.degrees(np.arctan2(np.sin(a)/np.cos(inc),np.cos(a)))%360
if __name__=="__main__":
    rate=360/float(N)-(1+float(C/M))*360/float(C)
    print("node regression candidate",rate,360/rate,360/rate/float(Y))
    i=6*360/float(C)
    for y in [850,1007,1008,1250]:
        w=W(y);q=float((716497+y-1001)*Y%N)
        ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-114.35/360,s.julday(y+1,1,1,12,s.JUL_CAL)-114.35/360)
        ps=np.array([phase(y,t) for t in ts]);b=np.array([beta(t) for t in ts]);a=2*np.pi*ps/float(N)
        ast=np.array([angle_pred(y,t) for t in ts])
        nd=np.array([lon(t,s.MEAN_NODE) for t in ts]);true=np.array([lon(t,s.TRUE_NODE) for t in ts])
        errs=[];direction=[]
        for k in range(-2,30):
            d=k*float(N)/2-q
            if 0<=d<float(Y):
                tr=brentq(beta,w+d-2,w+d+2)
                pr=[brentq(lambda t:phase(y,t)[j]-k*float(N)/2,w+d-2,w+d+2) for j in range(5)]
                errs.append(np.array(pr)-tr);direction.append((k%2==1)==(beta(tr+.01)>0))
        print(y,len(errs),sum(direction),"date",np.mean(abs(np.array(errs)),0),"lat6",np.mean(abs(-i*np.sin(a)-b[:,None]),0),"lat5",np.mean(abs(-5.145*np.sin(a)-b[:,None]),0),"mean node",np.mean(abs(wrap(ast-nd[:,None])),0),"true node",np.mean(abs(wrap(ast-true[:,None])),0))
        out=-np.degrees(np.arctan(np.tan(np.radians(i))*np.sin(a[:,1])))
        nn=ast[:,1];lm=np.array([s.fixstar2_ut("Spica",t,flags)[0][0]+mo(y,t)*360/H for t in ts]);snap=(np.round(nn/45)*45)%360
        snapped=np.degrees(np.arctan(np.tan(np.radians(i))*np.sin(np.radians(lm-snap))))
        print("great circle",np.mean(abs(out-b)),"eight proxy",np.mean(abs(snapped-b)),"snap max",np.max(abs(wrap(snap-nn))))
    t=s.julday(1007,8,3,12,s.JUL_CAL)-114.35/360
    print("example",t,phase(1007,t)%float(N),angle_pred(1007,t),lon(t,s.MEAN_NODE),lon(t,s.TRUE_NODE),beta(t),-i*np.sin(2*np.pi*phase(1007,t)/float(N)))
    u=np.linspace(0,360,36001);lam,b=plane_project(u,i)
    print("geom",i,len(u),max(abs(wrap(plane_inverse(lam,i)-u))),max(abs(wrap(lam-u))),max(abs(b)),max(abs(b-np.degrees(np.arctan(np.tan(np.radians(i))*np.sin(np.radians(lam)))))))
# Node longitude uses modern Spica only as external coordinate anchor; modern nodes never enter candidate.
# 5.145 deg amplitude is a modern sensitivity control, not a recovered historical value.
# Eight nearest seasonal node directions is a constructed control, NOT native 九道 classification.
# Civil days use each named year's W without reanchoring final few days; tiny old H/C seam retained.
