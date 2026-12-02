# GZ534 equivalent of independently executed Python blocks.
# The consolidated file has not been separately CLI-run after upload.
import numpy as np, math, swisseph as s
from fractions import Fraction as F
from scipy.optimize import brentq
U=10100;S=3688970;Y=S/U;C=F("3689088.99");c=float(C/U);off=114.35/360
H=np.array([13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75])
raw=H.copy();raw[10]=10+63.99/10100;raw[13]=9.75;raw[15]=13;raw[26]=19
params={"木":("4028587.756","98.95",s.JUPITER,.2),"土":("3818608.35","100.11",s.SATURN,.13),"火":("7877191.11","98.38",s.MARS,.5),"金":("5897489.54","120.8309",s.VENUS,2),"水":("1170387.28","98.003",s.MERCURY,2)}
def W(y):
 a=716497+y-1001;w=F(a*S,U)%60
 ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==int(w)]
 return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(w%1) if len(ds)==1 else None
def solar(d):
 a=897699.5/U;b=946785.5/U;k=24543/U;x=d%(2*(a+b))
 if x<a:return k*(2*x/a-(x/a)**2)
 if x<a+b:return k*(1-((x-a)/b)**2)
 if x<a+2*b:
  u=(x-a-b)/b;return -k*(2*u-u*u)
 u=(x-a-2*b)/a;return -k*(1-u*u)
tab={
"木":((205,160.2563),[[0,1.895,3.175,5.205,6.605,7.305,7.75,7.305,5.87,5.005,1.38,1.38],[0,.91,2.60,4.12,6.31,7.11,7.51,7.655,7.145,7.65,4.995,2.59]],[[111,106,88,82,41,26,-26,-84,-50,-128,-81,-81],[68,127,138,120,60,30,11,7,-7,-199,-195,-179]]),
"土":((182.6381,182.6381),[[0,1.02,2.31,4,6.19,7.39,7.74,7.39,6.19,4,2.31,1.02],[0,3.01,5.26,7.24,7.74,7.39,7.19,7.04,6.98,5.38,3.69,1]],[[67,85,111,144,79,23,-23,-79,-144,-111,-85,-67],[198,148,130,33,-23,-13,-10,-4,-105,-111,-118,-125]]),
"火":((196.8,168.4563),[[0,12.17,21.27,24.98,26.98,26.64,24.69,21.48,17.41,13.02,8.47,3.97],[0,3.93,8.39,12.98,17.42,21.45,24.71,26.75,27.02,24.97,20.24,12.13]],None),
"金":((197.16,168.0963),[[0,2.48,4.65,5.47,5.78,5.93,6.01,5.93,5.98,5.47,4.65,2.48],[0,2.38,4.20,5.31,5.74,5.94,6.01,5.94,5.74,5.32,4.20,2.38]],[[151,132,50,19,9,5,-5,-9,-19,-50,-132,-151],[140,130,80,30,16,5,-5,-16,-30,-80,-130,-170]]),
"水":((182.63,182.6263),[[0,.91,1.67,2.25,2.66,2.90,2.99,2.90,2.66,2.25,1.67,.91]]*2,[[60,50,38,27,16,6,-6,-16,-27,-38,-50,-60]]*2)}
E=np.array([15.21,30.44,45.66,60.88,76.11,91.31,106.54,121.76,136.98,152.20,167.42,182.63])
def fc(n,x):
 lim,B,R=tab[n];side=int(x>=lim[0]);u=x-side*lim[0];width=lim[side]/12
 if n=="水":
  j=min(np.searchsorted(E,u,side="right"),11);v=u-(0 if j==0 else E[j-1])
 else:j=min(int(u/width),11);v=u-j*width
 z=B[side][j]+v*((B[side][j+1] if j<11 else 0)-B[side][j])/width if R is None else B[side][j]+v*R[side][j]/1000
 return (-1 if side else 1)*z
def wrap(x):return (x+180)%360-180
flags=s.FLG_MOSEPH|s.FLG_NONUT
def lon(t,p):return s.calc_ut(t,p,flags)[0][0]
def root(t,p,span):
 def f(q):return wrap(lon(q,p)-lon(q,s.SUN))
 rs=[]
 for j in range(-span,span+1):
  a,b=t+j,t+j+1;fa,fb=f(a),f(b)
  if fa*fb<=0 and abs(fa-fb)<180:rs.append(brentq(f,a,b))
 return min(rs,key=lambda q:abs(q-t)) if rs else None
def native_z(y):
 a=716497+y-1001;rr=(123+float(a*S%C/U))%c-75
 return sum(H[:7])+rr*(1-.107)
def rows(n,ys):
 p,r,pl,k=params[n];p,r=F(p),F(r);out=[]
 for y in ys:
  a=716497+y-1001;w=W(y);d=float((-a*S%p)/U);z=float(a*r%C/U)
  if w is None or d>=Y:continue
  x={"金":z,"水":d+z}.get(n,d-z)%c
  f=fc(n,x);sg=1 if n in "金水" else -1
  b=d+f;t=w+b+sg*solar(b);tr=root(w+d,pl,25 if n=="水" else 45)
  if tr is None:continue
  assert n not in "金水" or s.calc_ut(tr,pl,flags)[0][2]>s.calc_ut(tr,s.SUN,flags)[0][2]
  sp=s.fixstar2_ut("Spica",t,flags)[0][0];truth=lon(t,pl);pos0=native_z(y)+b
  v=[]
  for q in [solar(b),solar(t-w)]:
   for mult in [0,k,1]:
    pos=pos0+sg*mult*q
    e=wrap(sp+pos*360/H.sum()-truth)
    e2=wrap(270+(pos-native_z(y))*360/H.sum()-truth)
    ec=wrap(sp+pos*360/H.sum()-lon(tr,pl))
    v.append((e,e2,ec))
  out.append((y,t,tr,x,sp,pos0,np.array(v)))
 return out
G=[range(900,1126),list(range(800,900))+list(range(1126,1226)),list(range(700,800))+list(range(1226,1326))]
if __name__=="__main__":
 print(s.version)
 R={}
 for n in params:
  for i,ys in enumerate(G):
   rr=rows(n,ys);R[n,i]=rr;a=np.array([v[-1] for v in rr])
   print(n,i,len(rr),"dateMAE",np.mean([abs(v[1]-v[2]) for v in rr]),"MAE rows pre/post solar x 0,k,1; cols Spica same time,270 same time,Spica pred-vs-true event",np.mean(abs(a),axis=0))
  rr=R[n,0]+R[n,1];a=np.array([v[-1] for v in rr])
  print(n,"pooled",len(rr),np.mean(abs(a),axis=0)[:3],sum(abs(a[:,1,0])<abs(a[:,0,0])),sum(abs(a[:,1,0])>abs(a[:,0,0])))
  a=np.array([v[-1] for v in R[n,2]])
  print(n,"third paired",sum(abs(a[:,1,0])<abs(a[:,0,0])),sum(abs(a[:,1,0])>abs(a[:,0,0])))
 print("raw host sum",raw.sum(),"old",H.sum(),"raw quarters",raw.reshape(4,7).sum(1),"old quarters",H.reshape(4,7).sum(1))
 print("raw quarters discrepancy",raw.reshape(4,7).sum(1)-np.array([74.75,97.5+63.99/10100,82.5,109.75]))
# Frozen numerical phase/sign models differ from literal L62/250: not historical lock.
# Raw host table is audited, not normalized or substituted into predictions.
# At true conjunction comparison uses anchor at prediction time: cross-event diagnostic only.
# No modern planet coordinates enter historical candidate calculation; no native daily five-star chart.
