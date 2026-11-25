"""P463 reconstructed reproducible entry; not separately executed after saving."""
import numpy as np
import swisseph as swe
from fractions import Fraction as F
from scipy.optimize import brentq
U,S,N0=3040,1110343,96961740
C=4441519/12160;Y=S/U;D0=N0*S//U
jd0=swe.julday(723,12,18,0,swe.JUL_CAL)-108.95/360
A=np.array([0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0])
kn=np.arange(25)*Y/24+A/U
R=F(35227972,100);d=F(13678,100);T=float((S+d)/U);Q=T/4;L=T/24
rs=[643,585,501,391,255,93];c=2*rs[1]-rs[0]-rs[2];B=[None]+[F(rs[i]+rs[i+1],2)+F(c,4) for i in range(4)]
B[0]=2*rs[0]-B[1];B.append(2*rs[4]-B[4]);B.append(2*rs[5]-B[5]);B=np.array(B,float);cs=np.r_[0,np.cumsum(rs)]
def G(x):
 x=np.asarray(x)%T;i=(x//Q).astype(int);z=x-i*Q;z=np.where(i%2,Q-z,z);j=np.minimum(5,(z//L).astype(int));u=(z-j*L)/L
 return (cs[j]+B[j]*u+(B[j+1]-B[j])*u*u/2)*np.where(i<2,1,-1)
def phase(t):
 t=np.asarray(t);n=N0+np.floor((t-jd0)/Y).astype('int64');z=t-(jd0+n*Y-D0);z=np.where(z<0,z+Y,z);return np.where(z>=Y,z-Y,z)
def sol(t):return np.interp(phase(t),kn,A/U)
def sun(t):return (270+360*(phase(t)-sol(t))/Y)%360
def wrap(x):return (x+180)%360-180
ev=[]
for n in range(N0-3,N0+100):
 Dn=n*S//U;limit=(n+1)*S//U-Dn;O=float((n*d%(F(4441519,12160)*U))/U)
 first=((R-Dn*U%R)/U)%(R/U);x=first-R/U/2 if first>=R/U/2 else first;typ=int(first>=R/U/2)
 while x<limit:
  ev.append((jd0+Dn-D0+float(x),typ,float(x)-O));x+=R/U/2;typ=1-typ
ev=np.array(ev);p=ev[:,0];typ=ev[:,1].astype(int);x=ev[:,2];c0=G(x)*286/(760*287);t=p+c0+sol(p+c0);xx=x+t-p
DD=np.r_[[16+715/760,12,9,6,3,11.],[11.,3,6,9,12,16+715/760]]
VV=np.r_[[33+715/760,17,9,4,0,-6.],[-6.,0,4,9,17,33+715/760]]
K=np.array([286/287,286/287,495/194,496/195,497/196,498/197,500/198,498/198,497/196,496/195,493/194,286/287,286/287])
def seg(ph,ty,shift,sgn,kind):
 a=ty*6;D=DD[a:a+6].copy();V=VV[a:a+6].copy()
 f,stay,slow,ret=(1,4,3,5) if ty==0 else (4,1,2,0)
 delta=np.diff(G(sgn*(ph+np.r_[0,np.cumsum(D)])+shift)*K[a:a+7]/760)
 if kind=="raw":return D,V
 D+=delta;V+=np.where(V==0,0,delta);V[slow]+=delta[stay]
 if kind=="dual":
  V[f]-=2*delta[ret];D[f]=DD[a+f];D[stay]+=delta[f];spill=max(0.,-D[stay]);D[stay]+=spill;D[slow]-=spill
 return D,V
flag=swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED
def mod(t,p=swe.MERCURY):return swe.calc_ut(float(t),p,flag)[0]
def el(t):return wrap(mod(t)[0]-mod(t,swe.SUN)[0])
def vel(t):return mod(t)[3]
def roots(fun,a,b,step,angle=False):
 ts=np.arange(a,b+step,step);v=np.array([fun(i) for i in ts]);ix=np.where((v[:-1]*v[1:]<0)&((abs(np.diff(v))<180) if angle else True))[0]
 return [(brentq(fun,ts[i],ts[i+1],xtol=1e-7),int(v[i]>0)) for i in ix]
def jd(y):return swe.julday(y,1,1,0,swe.JUL_CAL)
phaseprop=xx.copy();phaseprop[1:]=np.where(typ[1:]==1,xx[:-1]+float(R/U/2),xx[1:])
tprop=t.copy();tprop[1:]=np.where(typ[1:]==1,t[:-1]+float(R/U/2),t[1:])
tf=p-c0+sol(p-c0);xf=x+tf-p
variants=[("raw",t,xx,0,1,"raw"),("baseline",t,xx,0,1,"leave"),("shift90",t,xx,T/4,1,"leave"),("shift180",t,xx,T/2,1,"leave"),("shift270",t,xx,3*T/4,1,"leave"),("reverse",t,xx,0,-1,"leave"),("meanphase",t,x,0,1,"leave"),("meananchor",p,x,0,1,"leave"),("propPhase",t,phaseprop,0,1,"leave"),("propBoth",tprop,phaseprop,0,1,"leave"),("dual",t,xx,0,1,"dual"),("dual180",t,xx,T/2,1,"dual"),("conjFlipOnly",tf,xf,0,1,"leave"),("bothFlip",tf,xf,T/2,1,"leave"),("bothFlipDual",tf,xf,T/2,1,"dual")]
def calcvariant(tt,ph,shift,sgn,kind,grid,yy,st):
 es=np.full(len(grid),np.nan);ds=[];vs=[];valid=[];gaps=[];arcends=[]
 for i in range(len(tt)-1):
  D,V=seg(ph[i],typ[i],shift,sgn,kind);ds.append(D);vs.append(V)
  ok=np.all(D>=-1e-10)&np.all((D>1e-10)|(abs(V)<1e-10))&np.all(np.sign(V)==np.sign(VV[typ[i]*6:typ[i]*6+6]));valid.append(ok)
  if not ok or tt[i+1]<=grid[0] or tt[i]>grid[-1]:continue
  bd=np.r_[0,np.cumsum(D)];va=np.r_[0,np.cumsum(V)]
  j=np.where((grid>=tt[i])&(grid<tt[i+1])&(grid-tt[i]<bd[-1]))[0]
  if len(j):es[j]=wrap(sun(tt[i])+np.interp(grid[j]-tt[i],bd,va)*360/C-yy[j])
  gaps.append(tt[i+1]-tt[i]-bd[-1]);arcends.append(wrap(sun(tt[i])+va[-1]*360/C-sun(tt[i+1])))
 arr=[]
 for i,ct,l,r,rd,ra in st:
  i=int(i)
  if not(valid[i-1] and valid[i]):continue
  D0,D1=ds[i-1],ds[i];V0,V1=vs[i-1],vs[i]
  s0=tt[i-1]+sum(D0[:4])+D0[4]/2;s1=tt[i]+D1[0]+D1[1]/2
  arr.append([i,D0[-1]+D1[0],-(V0[-1]+V1[0])*360/C,rd,ra,s0-l,s1-r])
 arr=np.array(arr)
 def corr(a,b):return float(np.corrcoef(a,b)[0,1]) if np.std(a)>1e-8 and np.std(b)>1e-8 else None
 return es,arr,dict(cover=int(np.isfinite(es).sum()),events=len(arr),timeMAE=float(np.mean(abs(arr[:,1]-arr[:,3]))),arcMAE=float(np.mean(abs(arr[:,2]-arr[:,4]))),rt=corr(arr[:,1],arr[:,3]),ra=corr(arr[:,2],arr[:,4]),rinternal=corr(arr[:,1],arr[:,2]),stationMAE=list(np.mean(abs(arr[:,5:7]),axis=0)),gapMAE=float(np.mean(abs(np.array(gaps)))),endMAE=float(np.mean(abs(np.array(arcends)))))
if __name__=="__main__":
 for lo,hi in [(724,762),(763,779),(780,799),(800,819)]:
  a,b=jd(lo),jd(hi+1);grid=np.arange(a,b,5);c=roots(el,a-150,b+150,2,True);s=roots(vel,a-150,b+150,.75)
  cs1=[z for z,j in c if j==1];u=np.array([z for z,j in s if j==1]);v=np.array([z for z,j in s if j==0]);st=[]
  for i in np.where((typ==1)&(t>=a)&(t<b))[0]:
   ct=min(cs1,key=lambda z:abs(z-t[i]));l=u[u<ct][-1];r=v[v>ct][0];st.append([i,ct,l,r,r-l,-wrap(mod(r)[0]-mod(l)[0])])
  yy=np.array([mod(z)[0] for z in grid]);zz={n:calcvariant(tt,ph,sh,sg,k,grid,yy,st) for n,tt,ph,sh,sg,k in variants};mask=np.logical_and.reduce([np.isfinite(v[0]) for v in zz.values()])
  print(lo,"common",int(mask.sum()),"modern_r",np.corrcoef(np.array(st)[:,4:6].T)[0,1])
  for n,(e,arr,m) in zz.items():print(n,m,"absMAE",np.mean(abs(e[mask])))
  for n,tt in [("same",t),("flip",tf),("mean",p)]:
   print(n,[np.mean([min(abs(tt[typ==ty]-z)) for z,j in c if j==ty and a<=z<b]) for ty in [0,1]])
