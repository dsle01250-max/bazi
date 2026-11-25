"""P464: frozen P463 upstream/downstream signs and boundary diagnostics.
Python core actually executed; saved entry reconstructed from the executed code.
"""
import numpy as np, swisseph as swe
from scipy.optimize import brentq
from fractions import Fraction as F
U,S,N0=3040,1110343,96961740
C=4441519/12160;Y=S/U;D0=N0*S//U
jd0=swe.julday(723,12,18,0,swe.JUL_CAL)-108.95/360
A=np.array([0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0])
kn=np.arange(25)*Y/24+A/U
R=F(35227972,100);d=F(13678,100);P=float(R/U);T=float((S+d)/U);Q=T/4;L=T/24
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
def jd(y):return swe.julday(y,1,1,0,swe.JUL_CAL)
ev=[]
for n in range(N0-3,N0+123):
 Dn=n*S//U;limit=(n+1)*S//U-Dn;O=float((n*d%(F(4441519,12160)*U))/U)
 first=((R-Dn*U%R)/U)%(R/U);x=first-R/U/2 if first>=R/U/2 else first;typ=int(first>=R/U/2)
 while x<limit:
  ev.append((jd0+Dn-D0+float(x),typ,float(x)-O,n));x+=R/U/2;typ=1-typ
ev=np.array(ev);p=ev[:,0];ty=ev[:,1].astype(int);x=ev[:,2];n=ev[:,3].astype(int)
DD=np.array([[16+715/760,12,9,6,3,11.],[11.,3,6,9,12,16+715/760]])
VV=np.array([[33+715/760,17,9,4,0,-6.],[-6.,0,4,9,17,33+715/760]])
K=np.array([286/287,286/287,495/194,496/195,497/196,498/197,500/198,498/198,497/196,496/195,493/194,286/287,286/287])
flag=swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED
def mod(t,p=swe.MERCURY):return swe.calc_ut(float(t),p,flag)[0]
def el(t):return wrap(mod(t)[0]-mod(t,swe.SUN)[0])
def vel(t):return mod(t)[3]
def roots(fun,a,b,step,angle=False):
 ts=np.arange(a,b+step,step);v=np.array([fun(i) for i in ts]);ix=np.where((v[:-1]*v[1:]<0)&((abs(np.diff(v))<180) if angle else True))[0]
 return [(brentq(fun,ts[i],ts[i+1],xtol=1e-7),int(v[i]>0)) for i in ix]
def run(lo,hi):
 a,b=jd(lo),jd(hi+1);grid=np.arange(a,b,5);truth=np.array([mod(z)[0] for z in grid])
 cc=roots(el,a-150,b+150,2,True);st=roots(vel,a-150,b+150,.75)
 c1=np.array([z for z,j in cc if j==1]);u=np.array([z for z,j in st if j==1]);v=np.array([z for z,j in st if j==0])
 c0=G(x)*K[0]/760;tbase=p+c0+sol(p+c0)
 match=[]
 for i in np.where((ty==1)&(tbase>=a)&(tbase<b))[0]:
  ct=c1[np.argmin(abs(c1-tbase[i]))];l=u[u<ct][-1];r=v[v>ct][0]
  match.append([i,ct,l,r,r-l,-wrap(mod(r)[0]-mod(l)[0])])
 match=np.array(match); assert len(set(match[:,1]))==len(match)
 res={};rows=[]
 variants=[('raw',1,1,'raw'),('base',1,1,'leave'),('half',1,-1,'leave'),('upflip',-1,1,'leave'),('bothflip',-1,-1,'leave'),('retflip',1,1,'retflip'),('half_retflip',1,-1,'retflip'),('base_shared',1,1,'shared'),('half_shared',1,-1,'shared'),('base_dual',1,1,'dual'),('half_dual',1,-1,'dual')]
 for name,up,dn,kind in variants:
  c=up*c0;t=p+c+sol(p+c);ph=x+t-p
  D=DD[ty].copy();V=VV[ty].copy();bs=np.column_stack([np.zeros(len(p)),np.cumsum(D,axis=1)])
  kk=K[ty[:,None]*6+np.arange(7)]
  BB=dn*G(ph[:,None]+bs)*kk/760
  mismatch=BB[1:,0]-BB[:-1,-1]
  dd=np.diff(BB,axis=1)
  if kind=='shared': dd[:-1,-1]+=mismatch
  if kind!='raw':
   D+=dd;V+=np.where(V==0,0,dd)
   for j in (0,1):
    m=ty==j;f,s,l,r=(1,4,3,5) if j==0 else (4,1,2,0)
    V[m,l]+=dd[m,s]
    if kind=='retflip': V[m,r]-=2*dd[m,r]
    if kind=='dual':
     V[m,f]-=2*dd[m,r];D[m,f]=DD[j,f];D[m,s]+=dd[m,f]
     spill=np.maximum(0,-D[m,s]);D[m,s]+=spill;D[m,l]-=spill
  valid=np.all(D>=-1e-10,axis=1)&np.all((D>1e-10)|(abs(V)<1e-10),axis=1)&np.all(np.sign(V)==np.sign(VV[ty]),axis=1)
  es=np.full(len(grid),np.nan);ix=np.searchsorted(t,grid,side='right')-1
  for i in np.unique(ix):
   js=np.where(ix==i)[0];bd=np.r_[0,np.cumsum(D[i])];va=np.r_[0,np.cumsum(V[i])]
   js=js[(grid[js]-t[i]<bd[-1])&valid[i]]
   es[js]=wrap(sun(t[i])+np.interp(grid[js]-t[i],bd,va)*360/C-truth[js])
  ii=np.where((t[:-1]<b)&(t[1:]>a))[0];jj=ii[valid[ii]]
  gap=np.diff(t)-D[:-1].sum(1);angle=wrap(sun(t[:-1])+V[:-1].sum(1)*360/C-sun(t[1:]))
  arr=[]
  for i,ct,l,r,rd,ra in match:
   i=int(i)
   if not(valid[i-1] and valid[i]):continue
   pd=D[i-1,5]+D[i,0];pa=-(V[i-1,5]+V[i,0])*360/C
   arr.append([i,ct,rd,ra,pd,pa])
  z=np.array(arr)
  def corr(a,b):return float(np.corrcoef(a,b)[0,1]) if np.std(a)>1e-9 and np.std(b)>1e-9 else None
  dt=D[:-1].sum(1)-DD[ty[:-1]].sum(1)
  expect=BB[1:,0]-BB[:-1,0] if kind=='shared' else BB[:-1,-1]-BB[:-1,0]
  closure=float(np.max(abs(dt[jj]-expect[jj]))) if kind!='raw' else None
  res[name]=dict(cover=int(np.isfinite(es).sum()),bad=int(len(ii)-len(jj)),events=len(z),gap=float(np.mean(abs(gap[jj]))),end=float(np.mean(abs(angle[jj]))),boundary=float(np.mean(abs(mismatch[ii]))),time=float(np.mean(abs(z[:,4]-z[:,2]))),arc=float(np.mean(abs(z[:,5]-z[:,3]))),rt=corr(z[:,4],z[:,2]),ra=corr(z[:,5],z[:,3]),internal=corr(z[:,4],z[:,5]),telescoping=closure)
  rows.append((name,es,z))
 mask=np.logical_and.reduce([np.isfinite(e) for _,e,_ in rows])
 for name,e,z in rows:res[name]['mae']=float(np.mean(abs(e[mask])))
 i=np.where((tbase[:-1]<b)&(tbase[1:]>a))[0]
 diff=wrap((x[1:]-x[:-1]-P/2)*360/T)*T/360
 drift={str(j):dict(n=int(sum((n[i+1]!=n[i])==j)),max=float(np.max(abs(diff[i][(n[i+1]!=n[i])==j]))),mean=float(np.mean(abs(diff[i][(n[i+1]!=n[i])==j])))) for j in (False,True)}
 return dict(lo=lo,hi=hi,grid=len(grid),common=int(mask.sum()),modern_r=corr(match[:,4],match[:,5]),events=len(match),drift=drift,models=res),rows
def decom(lo,hi):
 a,b=jd(lo),jd(hi+1);c0=G(x)*K[0]/760;t=p+c0+sol(p+c0);ph=x+t-p
 D=DD[ty];bs=np.column_stack([np.zeros(len(p)),np.cumsum(D,axis=1)])
 bb=G(ph[:,None]+bs)*K[ty[:,None]*6+np.arange(7)]/760
 ii=np.where((t[:-1]<b)&(t[1:]>a))[0]
 h=np.diff(t-p)[ii];f=np.diff(bb,axis=1).sum(1)[ii];m=(bb[1:,0]-bb[:-1,-1])[ii]
 e=P/2-D[:-1].sum(1)[ii]
 z={}
 for sign in (1,-1):
  g=e+h-sign*f
  z[str(sign)]={"gap":float(np.mean(abs(g))),"identity_max":float(max(abs(g-(np.diff(t)[ii]-(D[:-1].sum(1)[ii]+sign*f))))),"updown_corr":float(np.corrcoef(h,sign*f)[0,1])}
 return dict(n=len(ii),nominal=float(max(abs(e))),up_mae=float(np.mean(abs(h))),down_mae=float(np.mean(abs(f))),boundary_mae=float(np.mean(abs(m))),boundary_max=float(max(abs(m))),corr=float(np.corrcoef(h,f)[0,1]),branches=z)
if __name__=='__main__':
 import json,csv
 print('events',len(p),'max interval error',max(abs(np.diff(p)-P/2)),'alternating',np.all(ty[:-1]!=ty[1:]))
 out=[]
 for lo,hi in [(724,762),(820,839)]:
  r,rows=run(lo,hi);r['decomposition']=decom(lo,hi);out.append(r)
  print(json.dumps(r,ensure_ascii=False))
  with open(f'P464_{lo}_{hi}_events.csv','w',newline='') as f:
   w=csv.writer(f);w.writerow(['model','index','modern_conj_JD','modern_retro_days','modern_retro_arc_deg','ancient_retro_days','ancient_retro_arc_deg'])
   for name,e,z in rows:
    for row in z:w.writerow([name,*row])
 ii=np.where(n[1:]!=n[:-1])[0];delta=wrap((x[1:]-x[:-1]-P/2)*360/T)*T/360
 frac=np.array([(int(a)*S%U)/U for a in n])
 print('year diff values',np.unique(np.round(delta[ii],9),return_counts=True),'fraction residual',max(abs(delta[ii]-np.diff(frac)[ii])))
