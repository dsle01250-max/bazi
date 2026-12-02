# GZ543: equivalent of independently executed Python blocks (Swiss Ephemeris 2.10.03).
# No modern phase roots used to produce historical candidates.
import numpy as np, swisseph as s
from scipy.optimize import brentq
from fractions import Fraction as F
U=10100;Y=3688970/U;C=3689088.99/U;H=365.25;M=298259/U;Aperiod=278301.0165/U;Qm=Aperiod/4;off=114.35/360
cf=F("3689088.99")/U;yf=F(3688970,U);wang=182+F("6344.495")/U
assert 2*wang==cf
print("opposition",wang,2*wang-cf,wang-yf/2)
rates=np.array([[1215,1230,1249,1271,1293,1315,1338],[1362,1383,1407,1429,1451,1470,1485],[1485,1470,1451,1429,1407,1385,1362],[1338,1315,1293,1271,1249,1230,1215]])
edges=np.array([k*Qm+i for k in range(4) for i in range(7)]+[Aperiod])
v=np.r_[rates.ravel(),rates[0,0]]/101
width=np.diff(edges);cum=np.r_[0,np.cumsum(v[:-1]*width)]
def J(t):
 n=np.floor(t/Aperiod);q=t-n*Aperiod;j=np.minimum(np.searchsorted(edges,q,side="right")-1,27)
 return n*cum[-1]+cum[j]+v[j]*(q-edges[j])
def E(t):return J(t)-cum[-1]*t/Aperiod
def W(y):
 w=F((716497+y-1001)*3688970,U)%60
 ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==int(w)]
 assert len(ds)==1
 return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(w%1)
def Z(y):
 a=716497+y-1001;w=(123+float(F(a*3688970,U)%(F("3689088.99")/U)))%C-75
 return 74.75+w*.893
def S(t):
 a=897699.5/U;b=946785.5/U;k=2.43;x=t%Y
 if x<a:return k*(2*x/a-(x/a)**2)
 if x<a+b:return k*(1-((x-a)/b)**2)
 if x<a+2*b:
  u=(x-a-b)/b;return -k*(2*u-u*u)
 u=(x-a-2*b)/a;return -k*(1-u*u)
def params(y):
 A=716497+y-1001
 return W(y),float(F(A*3688970,U)%F(298259,U)),float(F(A*3688970,U)%(F("278301.0165")/U))
def wrap(x):return (x+180)%360-180
flags=s.FLG_MOSEPH|s.FLG_NONUT
def elong(t):return wrap(s.calc_ut(t,s.MOON,flags)[0][0]-s.calc_ut(t,s.SUN,flags)[0][0])
def event(y):
 w,l,q=params(y);rows=[]
 for k in range(-4,56):
  d=k*M/4-l
  if not 0<=d<Y:continue
  a=E(q+d);b=S(d)
  t1=d-a/(C/M);t2=d+(b-a)/(C/M)
  r=brentq(lambda z:(z-d)*C/M+E(q+z)-S(z),d-2,d+2)
  truth=brentq(lambda z:wrap(elong(w+z)-(k%4)*90),d-3,d+3)
  rows.append((k,d,t1,t2,r,truth))
 return np.array(rows)
# Printed 升平积 retained including anomalous 2710, 3314, 3964.
acc=np.array([[0,1086,2002,2748,3324,3730,3966],[4031,3946,2710,3304,2728,1982,1066],[0,1086,2002,2748,3314,3730,3964],[4031,3946,3710,3304,2728,1982,1066]])/U
acc[2:]*=-1
def K(q):return np.interp(q%Aperiod,edges,np.r_[acc.ravel(),0])
def anchored(y,ds,mode="root",qscale=C/4):
 w,l,q=params(y);ks=np.arange(-4,57);ms=ks*M/4-l
 if mode=="root":ts=np.array([brentq(lambda z:(z-d)*C/M+E(q+z)-S(z),d-2,d+2) for d in ms])
 elif mode=="table":ts=ms+K(q+ms)+np.array([S(d) for d in ms])/(C/M)
 elif mode=="linear":ts=ms+(np.array([S(d) for d in ms])-E(q+ms))/(C/M)
 else:ts=ms
 out=[];res=[]
 for d in ds:
  i=np.searchsorted(ts,d,side="right")-1
  ta,tb=ts[i:i+2];f=(d-ta)/(tb-ta);a=Z(y)+ta+S(ta)+(ks[i]%4)*qscale
  step=qscale if ks[i]%4!=3 else C-3*qscale
  delta=tb-ta+S(tb)-S(ta)+step
  ji=J(q+d)-J(q+ta);jt=J(q+tb)-J(q+ta)
  out.append([a+ji+f*(delta-jt),a+delta*f,a+ji]);res.append(delta-jt)
 return np.array(out),np.array(res)
if __name__=="__main__":
 ys=[850,1007,1008,1250];rows=np.concatenate([event(y) for y in ys])
 print(s.version,cum[-1],Aperiod*(1+C/M),"drift",1+C/M-cum[-1]/Aperiod,"C-H",C-H)
 for k in range(4):
  a=rows[rows[:,0]%4==k];print("phase",k,len(a),np.mean(abs(a[:,1:5]-a[:,5,None]),0))
 print("pooled",len(rows),np.mean(abs(rows[:,1:5]-rows[:,5,None]),0))
 for y in ys:
  w,l,q=params(y);r=event(y);d=r[:,1];tr=r[:,5]
  print("event",y,len(r),np.mean(abs(r[:,1:5]-tr[:,None]),0),np.max(abs(r[:,1:5]-tr[:,None]),0))
  k0=K(q+d);ss=np.array([S(x) for x in d])
  e=np.c_[d+k0,d+k0+ss/(C/M),d+k0-ss/(C/M)]-tr[:,None]
  print("table",y,np.mean(abs(e),0),np.mean(e,0))
  ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-off,s.julday(y+1,1,1,12,s.JUL_CAL)-off)
  vals=[];res=[]
  for yy in [y-1,y,y+1]:
   mask=(ts>=W(yy))&(ts<W(yy+1))
   if not mask.any():continue
   d=ts[mask]-W(yy);w,l,q=params(yy);base=Z(yy)+d+C/M*((l+d)%M)+E(q+d)
   sp=np.array([s.fixstar2_ut("Spica",t,flags)[0][0] for t in ts[mask]])
   truth=np.array([s.calc_ut(t,s.MOON,flags)[0][0] for t in ts[mask]])
   ar=[]
   for m in ["mean","table","linear","root"]:
    a,r=anchored(yy,d,m);ar.append(a);res.extend(r if m=="root" else [])
   ar=np.column_stack([base]+ar)
   vals.extend(wrap(sp[:,None]+ar*360/H-truth[:,None]))
  print("daily",y,len(vals),np.mean(abs(np.array(vals)),axis=0),min(res),max(res))
 t=s.julday(1007,8,3,12,s.JUL_CAL)-off;y=1007;d=t-W(y);w,l,q=params(y)
 print("target baseline",(Z(y)+d+C/M*((l+d)%M)+E(q+d))%H)
 for mode in ["mean","table","linear","root"]:
  a,r=anchored(y,[d],mode);print("target",mode,a%H,r)
# Source table interpolation K is a candidate; literal fractional-day loss/gain not implemented.
# Quarter anchors C/4 are model choice; exact source full moon C/2 verified.
# Endpoint residual distributed continuously by time, not native morning/evening integer day rules.
# Historical output ring H differs from C; no forced correction. No nine-track latitude.
