"""P465: frozen coefficients and anchor variants, reconstructed from executed Python core."""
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

def corr(a,b):
 return float(np.corrcoef(a,b)[0,1]) if np.std(a)>1e-9 and np.std(b)>1e-9 else None
variants=[(a,s,'actual','leave') for a in ['same','split','splitNegLower','splitNegBoth','splitSolar','prop'] for s in [1,-1]]+[('split',s,'mean','leave') for s in [1,-1]]+[('split',s,'actual','dual') for s in [1,-1]]+[('same',1,'actual','raw')]
def anchor(mode):
 k=np.where(ty==0,K[0],K[6]) if mode.startswith('split') else K[0]
 s=np.where(ty==1,-1,1) if mode=='splitNegLower' else (-1 if mode=='splitNegBoth' else 1)
 c=s*G(x)*k/760
 sc=sol(p+c)
 if mode=='splitSolar': sc=np.where(ty==1,-sc,sc)
 t=p+c+sc
 if mode=='prop':
  ix=np.where(ty[1:]==1)[0]+1;t[ix]=t[ix-1]+P/2
 return t
def run465(lo,hi):
 a,b=jd(lo),jd(hi+1);grid=np.arange(a,b,5);truth=np.array([mod(z)[0] for z in grid])
 cc=roots(el,a-150,b+150,2,True);st=roots(vel,a-150,b+150,.75)
 c1=np.array([z for z,j in cc if j==1]);u=np.array([z for z,j in st if j==1]);v=np.array([z for z,j in st if j==0])
 tbase=anchor('same');matches=[]
 for i in np.where((ty==1)&(tbase>=a)&(tbase<b))[0]:
  ct=c1[np.argmin(abs(c1-tbase[i]))];l=u[u<ct][-1];r=v[v>ct][0];matches.append([i,ct,l,r,r-l,-wrap(mod(r)[0]-mod(l)[0])])
 m=np.array(matches);assert len(set(m[:,1]))==len(m)
 result={};errs={};anchors={}
 for mode,sg,phmode,kind in variants:
  name=f'{mode}/{sg}/{phmode}/{kind}';t=anchor(mode);ph=x+t-p if phmode=='actual' else x
  D=DD[ty].copy();V=VV[ty].copy();bs=np.column_stack([np.zeros(len(p)),np.cumsum(D,axis=1)])
  BB=sg*G(ph[:,None]+bs)*K[ty[:,None]*6+np.arange(7)]/760
  delta=np.diff(BB,axis=1)
  if kind!='raw':
   D+=delta;V+=np.where(V==0,0,delta)
   for j in (0,1):
    q=ty==j;f,s,l,r=(1,4,3,5) if j==0 else (4,1,2,0)
    V[q,l]+=delta[q,s]
    if kind=='dual':
     V[q,f]-=2*delta[q,r];D[q,f]=DD[j,f];D[q,s]+=delta[q,f]
     spill=np.maximum(0,-D[q,s]);D[q,s]+=spill;D[q,l]-=spill
  valid=np.all(D>=-1e-10,axis=1)&np.all((D>1e-10)|(abs(V)<1e-10),axis=1)&np.all(np.sign(V)==np.sign(VV[ty]),axis=1)
  assert np.all(np.diff(t)>0)
  es=np.full(len(grid),np.nan);ix=np.searchsorted(t,grid,side='right')-1
  for i in np.unique(ix):
   js=np.where(ix==i)[0];bd=np.r_[0,np.cumsum(D[i])];va=np.r_[0,np.cumsum(V[i])]
   js=js[(grid[js]-t[i]<bd[-1])&valid[i]]
   es[js]=wrap(sun(t[i])+np.interp(grid[js]-t[i],bd,va)*360/C-truth[js])
  ii=np.where((t[:-1]<b)&(t[1:]>a))[0];jj=ii[valid[ii]]
  gap=np.diff(t)-D[:-1].sum(1);angle=wrap(sun(t[:-1])+V[:-1].sum(1)*360/C-sun(t[1:]))
  up=np.diff(t-p)[ii];down=delta[:-1].sum(1)[ii]
  ar=[]
  for i,ct,l,r,rd,ra in m:
   i=int(i)
   if not(valid[i-1] and valid[i]):continue
   ar.append([i,rd,ra,D[i-1,5]+D[i,0],-(V[i-1,5]+V[i,0])*360/C])
  z=np.array(ar)
  result[name]=dict(cover=int(np.isfinite(es).sum()),bad=int(len(ii)-len(jj)),events=len(z),gap=float(np.mean(abs(gap[jj]))),end=float(np.mean(abs(angle[jj]))),up=float(np.mean(abs(up))),down=float(np.mean(abs(down))),rUD=corr(up,down),time=float(np.mean(abs(z[:,3]-z[:,1]))),arc=float(np.mean(abs(z[:,4]-z[:,2]))),rt=corr(z[:,3],z[:,1]),ra=corr(z[:,4],z[:,2]),internal=corr(z[:,3],z[:,4]))
  errs[name]=es
  if mode not in anchors:
   anchors[mode]=[]
   for q in (0,1):
    tr=np.array([z for z,j in cc if j==q and a<=z<b]);pr=t[ty==q];ind=np.argmin(abs(tr[:,None]-pr),axis=1)
    anchors[mode].append([len(tr),len(set(ind)),float(np.mean(abs(pr[ind]-tr)))])
 mask=np.logical_and.reduce([np.isfinite(e) for e in errs.values()])
 for name,e in errs.items():result[name]['mae']=float(np.mean(abs(e[mask])))
 return dict(years=[lo,hi],grid=len(grid),common=int(mask.sum()),modernR=corr(m[:,4],m[:,5]),anchors=anchors,models=result)
if __name__=='__main__':
 import json
 print(json.dumps([run465(724,762),run465(820,839)],ensure_ascii=False,indent=2))
