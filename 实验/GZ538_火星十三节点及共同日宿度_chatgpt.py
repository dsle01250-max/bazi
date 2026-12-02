# GZ538 equivalent of actually executed independent Python blocks.
# No native daily integer rate claimed. Consolidated file not independently CLI-run.
import numpy as np, swisseph as s
from fractions import Fraction as F
U=10100;S=3688970;Y=S/U;C=F("3689088.99");c=float(C/U);off=114.35/360
p=F("7877191.11");r=F("98.38");P=float(p/U)
dd=np.array([72,112,102,64.5,9,34.16,24.15,9,64.5,102,112,72.0096])
dl=np.array([55,76.21,60.5,23,0,-9.25,-9.5,0,23,64.5,76.21,55.0051])
dx=np.array([41,81.5,48.5,33.96,0,-2.32,-4.83,0,31.49,46,72,53.0068])
D=np.r_[0,np.cumsum(dd)];L=np.r_[0,np.cumsum(dl)];X=np.r_[0,np.cumsum(dx)]
lim=(196.8,168.4563)
B=[[0,12.17,21.27,24.98,26.98,26.64,24.69,21.48,17.41,13.02,8.47,3.97],[0,3.93,8.39,12.98,17.42,21.45,24.71,26.75,27.02,24.97,20.24,12.13]]
def W(y):
 a=716497+y-1001;w=F(a*S,U)%60
 ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==int(w)]
 return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(w%1) if len(ds)==1 else None
def fc(x):
 side=int(x>=lim[0]);u=x-side*lim[0];w=lim[side]/12;j=min(int(u/w),11);v=u-j*w
 return (-1 if side else 1)*(B[side][j]+v*((B[side][j+1] if j<11 else 0)-B[side][j])/w)
def solar(d):
 a=897699.5/U;b=946785.5/U;k=24543/U;x=d%(2*(a+b))
 if x<a:return k*(2*x/a-(x/a)**2)
 if x<a+b:return k*(1-((x-a)/b)**2)
 if x<a+2*b:
  u=(x-a-b)/b;return -k*(2*u-u*u)
 u=(x-a-2*b)/a;return -k*(1-u*u)
def phase(y):
 a=716497+y-1001;d=float((-a*S%p)/U)
 return (d,(d-float(a*r%C/U))%c) if d<Y and W(y) is not None else None
def z(y):
 a=716497+y-1001;w=(123+float(a*S%C/U))%c-75
 return 74.75+w*(1-.107)
flags=s.FLG_MOSEPH|s.FLG_NONUT
def wrap(x):return (x+180)%360-180
def nodes(y):
 d,x=phase(y);f=np.array([fc(q) for q in (x+X)%c]);f[1]*=.9
 q=np.array([solar(t) for t in d+D+f]);g=np.zeros(13);g[[0,1,11,12]]=q[[0,1,11,12]]
 t=W(y)+d+D+f-g
 origin=z(y)+d+f[0]-.5*q[0]
 A=origin+L
 Bv=z(y)+d+L+f-.5*q[0]
 kv=np.zeros(13);kv[0]=.5;kv[1]=.7 if q[1]>=0 else .5;kv[11]=.7;kv[12]=.5
 Cv=z(y)+d+L+f-kv*q
 return t,np.array([A,Bv,Cv])
if __name__=="__main__":
 print(s.version,P,dd.sum(),dl.sum(),D[-1]-P,L[-1]-(P-Y))
 groups=[range(900,1126),list(range(800,900))+list(range(1126,1226)),list(range(700,800))+list(range(1226,1326))]
 for ys in groups:
  ys=[y for y in ys if phase(y)];err=[];sign=[];times=[]
  for y in ys:
   t,v=nodes(y);true=np.array([s.calc_ut(q,s.MARS,flags)[0][0] for q in t]);sp=np.array([s.fixstar2_ut("Spica",q,flags)[0][0] for q in t])
   err.append(wrap(sp+v*360/365.25-true))
   dv=np.diff(v,axis=1);sgn=np.sign(dl)
   sign.append(np.sum((dv*sgn<0)&(sgn!=0),axis=1));times.append(np.all(np.diff(t)>0))
  a=np.array(err)
  print(len(ys),np.mean(abs(a),axis=(0,2)),np.mean(abs(a),axis=0),np.sum(sign,axis=0),sum(times))
 ys=[y for y in range(700,1326) if phase(y)];seams=[]
 for y,y2 in zip(ys,ys[1:]):
  t,v=nodes(y);t2,v2=nodes(y2)
  seams.append([t[-1]-t2[0],*wrap((v[:,-1]-v2[:,0])*360/365.25)])
 seams=np.array(seams)
 print(len(ys),len(seams),np.mean(abs(seams),axis=0),seams.min(0),seams.max(0),sum(seams[:,0]<0),sum(seams[:,0]>0))
 H=np.array([13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75])
 hs=np.r_[0,np.cumsum(H)];order=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
 for y in [1007,1008,850,1250]:
  pp=[(a,*nodes(a)) for a in range(y-4,y+2) if phase(a)]
  ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-off,s.julday(y+1,1,1,12,s.JUL_CAL)-off)
  es=[];miss=over=0
  for t in ts:
   avail=[(a,tt,v) for a,tt,v in pp if tt[0]<=t<=tt[-1]]
   if not avail:miss+=1;continue
   over+=len(avail)>1;a,tt,v=avail[-1]
   k=min(np.searchsorted(tt,t,side="right")-1,11);q=(t-tt[k])/(tt[k+1]-tt[k])
   pos=v[:,k]+q*(v[:,k+1]-v[:,k])
   h=2*q-q*q if k==3 else q*q if k==8 else q
   curve=v[2,k]+h*(v[2,k+1]-v[2,k])
   sp=s.fixstar2_ut("Spica",t,flags)[0][0];true=s.calc_ut(t,s.MARS,flags)[0][0]
   es.append(wrap(sp+np.r_[pos,curve]*360/365.25-true))
   if abs(t-(s.julday(1007,8,3,12,s.JUL_CAL)-off))<1e-8:
    v0=pos[2]%365.25;j=np.searchsorted(hs,v0,side="right")-1
    print("event",a,k,q,v0,order[j],v0-hs[j],true,wrap(sp+v0*360/365.25-true))
  e=np.array(es);print(y,len(ts),len(e),miss,over,np.mean(abs(e),0),np.max(abs(e),0))
# All historical inputs are independent of modern planet longitude.
# Fixed lower phase with retro sign, equal cell interpolation, 0.9 morning multiplier.
# B freezes initial solar angle correction; C k11=.7 and k12=.5 are provisional.
# No special leave/retro correction or front-slow coupling. No extrapolation in gaps.
