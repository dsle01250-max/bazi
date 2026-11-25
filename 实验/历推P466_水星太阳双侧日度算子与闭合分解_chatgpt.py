"""P466 solar operators; reconstructed from actually executed Python core, saved entry not independently run."""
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

def anchor(mode):
 k=np.where(ty==0,K[0],K[6]) if mode.startswith('split') else K[0]
 s=-1 if mode=='splitNegBoth' else 1
 c=s*G(x)*k/760
 return p+c+sol(p+c)
def construct(mode,sg,phmode,solar,transfer,arcMode='signed',sample='corrected'):
 t=anchor(mode);ph=x+t-p if phmode=='actual' else x
 D=DD[ty].copy();V=VV[ty].copy()
 bs=np.column_stack([np.zeros(len(p)),np.cumsum(D,axis=1)])
 BB=sg*G(ph[:,None]+bs)*K[ty[:,None]*6+np.arange(7)]/760
 delta=np.diff(BB,axis=1)
 D+=delta;V+=np.where(V==0,0,delta)
 if transfer=='dual':
  for j in (0,1):
   q=ty==j;f=1 if j==0 else 4;D[q,f]=DD[j,f]
 i=np.arange(1,len(t));prev=i-1;fo=np.where(ty[i]==0,1,4);fi=np.where(ty[prev]==0,1,4)
 bd=np.column_stack([np.zeros(len(p)),np.cumsum(D if sample=='corrected' else DD[ty],axis=1)])
 s=np.where(ty[i]==1,-1.,1.)
 f=s*(sol(t[i])-sol(t[i]+bd[i,fo]))
 g=s*(sol(t[prev]+bd[prev,fi])-sol(t[prev]+bd[prev,5]))
 dD=np.zeros_like(D);dV=np.zeros_like(V)
 def av(ii,jj,z):
  if arcMode=='magnitude':z=z*np.sign(VV[ty[ii],jj])
  np.add.at(dV,(ii,jj),z)
 if solar=='old':
  f=s*(sol(t[i])-sol(t[i]+bd[i,1]))
  av(i,0,f);np.add.at(dD,(prev,5),f)
 elif solar in ('new','newReverse','newNoFastDays','newNoEvening'):
  if solar=='newReverse':f=-f;g=-g
  if solar=='newNoEvening':f=f*s;g=g*s
  av(i,0,f);np.add.at(dD,(prev,5),f)
  av(prev,5,-g);av(i,fo,-g)
  if solar!='newNoFastDays':
   np.add.at(dD,(i,fo),f);np.add.at(dD,(prev,fi),-g)
 D+=dD;V+=dV
 for j in (0,1):
  q=ty==j;ff,ss,ll,rr=(1,4,3,5) if j==0 else (4,1,2,0)
  V[q,ll]+=D[q,ss]-DD[j,ss]
  if transfer=='dual':
   V[q,ff]+=-2*(V[q,rr]-VV[j,rr])
   D[q,ss]+=V[q,ff]-VV[j,ff]
   spill=np.maximum(0,-D[q,ss]);D[q,ss]+=spill;D[q,ll]-=spill
 valid=np.all(D>=-1e-10,axis=1)&np.all((D>1e-10)|(abs(V)<1e-10),axis=1)&np.all(np.sign(V)==np.sign(VV[ty]),axis=1)
 return t,D,V,valid,dict(f=f,g=g,dD=dD,dV=dV,delta=delta)
branches=[]
for mode,sg,ph in [('split',1,'actual'),('splitNegBoth',-1,'actual'),('same',-1,'actual'),('split',1,'mean')]:
 for solar,tr,am,sa in [('none','leave','signed','corrected'),('old','leave','signed','corrected'),('new','leave','signed','corrected'),('new','leave','magnitude','corrected'),('new','dual','magnitude','corrected'),('newNoFastDays','dual','magnitude','corrected'),('newReverse','leave','magnitude','corrected'),('newNoEvening','leave','magnitude','corrected'),('new','leave','magnitude','nominal'),('none','dual','signed','corrected')]:
  branches.append((mode,sg,ph,solar,tr,am,sa))
models={'/'.join(map(str,b)):construct(*b) for b in branches}
def score(lo,hi):
 a,b=jd(lo),jd(hi+1);grid=np.arange(a,b,5);truth=np.array([mod(z)[0] for z in grid])
 cc=roots(el,a-150,b+150,2,True);st=roots(vel,a-150,b+150,.75)
 c1=np.array([z for z,j in cc if j==1]);u=np.array([z for z,j in st if j==1]);v=np.array([z for z,j in st if j==0])
 tbase=anchor('same');matches=[]
 for i in np.where((ty==1)&(tbase>=a)&(tbase<b))[0]:
  ct=c1[np.argmin(abs(c1-tbase[i]))];l=u[u<ct][-1];r=v[v>ct][0];matches.append([i,ct,l,r,r-l,-wrap(mod(r)[0]-mod(l)[0])])
 m=np.array(matches);assert len(set(m[:,1]))==len(m)
 result={};errs={}
 for name,(t,D,V,valid,extra) in models.items():
  es=np.full(len(grid),np.nan);ix=np.searchsorted(t,grid,side='right')-1
  for i in np.unique(ix):
   js=np.where(ix==i)[0];bd=np.r_[0,np.cumsum(D[i])];va=np.r_[0,np.cumsum(V[i])]
   js=js[(grid[js]-t[i]<bd[-1])&valid[i]]
   es[js]=wrap(sun(t[i])+np.interp(grid[js]-t[i],bd,va)*360/C-truth[js])
  ii=np.where((t[:-1]<b)&(t[1:]>a))[0];jj=ii[valid[ii]]
  gap=np.diff(t)-D[:-1].sum(1);angle=wrap(sun(t[:-1])+V[:-1].sum(1)*360/C-sun(t[1:]))
  ar=[]
  for i,ct,l,r,rd,ra in m:
   i=int(i)
   if not(valid[i-1] and valid[i]):continue
   ar.append([i,rd,ra,D[i-1,5]+D[i,0],-(V[i-1,5]+V[i,0])*360/C])
  z=np.array(ar);Rangle=(V[:-1].sum(1)-np.diff(t)*C/Y+np.diff(sol(t))*C/Y)
  identity=np.max(abs(wrap(Rangle[jj]*360/C)-angle[jj]))
  result[name]=dict(cover=int(np.isfinite(es).sum()),bad=int(len(ii)-len(jj)),events=len(z),gap=float(np.mean(abs(gap[jj]))),end=float(np.mean(abs(angle[jj]))),time=float(np.mean(abs(z[:,3]-z[:,1]))),arc=float(np.mean(abs(z[:,4]-z[:,2]))),rt=corr(z[:,3],z[:,1]),ra=corr(z[:,4],z[:,2]),dv=float(np.mean(abs(D[jj].sum(1)-V[jj].sum(1)))),angleIdentity=float(identity),fastMax=float(np.max(abs(D[jj,np.where(ty[jj]==0,1,4)]-12))),f=float(np.mean(abs(extra['f'][ii-1]))),g=float(np.mean(abs(extra['g'][ii-1]))))
  errs[name]=es
 mask=np.logical_and.reduce([np.isfinite(e) for e in errs.values()])
 for name,e in errs.items():result[name]['mae']=float(np.mean(abs(e[mask])))
 return dict(years=[lo,hi],grid=len(grid),common=int(mask.sum()),modernR=corr(m[:,4],m[:,5]),models=result),errs
if __name__=='__main__':
 import json
 a,ea=score(724,762);b,eb=score(820,839)
 print(json.dumps([a,b],ensure_ascii=False,indent=2))
 for mode,sg,ph in [('split',1,'actual'),('splitNegBoth',-1,'actual'),('same',-1,'actual'),('split',1,'mean')]:
  name=f'{mode}/{sg}/{ph}/new/leave/signed/corrected'
  t,D,V,valid,z=models[name];f,g=z['f'],z['g'];ix=np.arange(1,len(t)-1)
  r=(z['dD'].sum(1)-z['dV'].sum(1))[ix]-(f[ix]+g[ix-1])
  print(name,'operator residual',max(abs(r)),'D-V mismatch',max(abs((D.sum(1)-V.sum(1))[ix]-(f[ix]+g[ix-1]))))
 for lo,hi in [(724,762),(820,839)]:
  for name in ['split/1/mean/none/leave/signed/corrected','split/1/actual/none/leave/signed/corrected','split/1/mean/new/leave/signed/corrected','split/1/actual/new/dual/magnitude/corrected']:
   t,D,V,valid,z=models[name];i=np.where((t[:-1]<jd(hi+1))&(t[1:]>jd(lo))&valid[:-1])[0];gap=(np.diff(t)-D[:-1].sum(1))[i];ss=np.diff(sol(t))[i]
   residual=(360/C)*(V[i].sum(1)-D[i].sum(1)-gap)+(360/C-360/Y)*np.diff(t)[i]+360/Y*ss
   print(lo,name,'solMAE',np.mean(abs(ss)),'gap-sol',np.mean(abs(gap-ss)),'r',corr(gap,ss),'end formula',np.mean(abs(residual)))
