"""P468: independent Python rebuild of P467; frozen parameters; modern ephemeris only scoring.
This saved entry is a transcription of the actually executed core, not a separately executed remote file.
"""
import numpy as np, swisseph as swe, json
from scipy.optimize import brentq
U=3040; S=1110343; N=96961740; Y=S/U; C=4441519/12160
epoch=swe.julday(723,12,18,0,swe.JUL_CAL)-108.95/360
frac=(N*S%U)/U
A=np.array([0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0])/U
kn=np.arange(25)*Y/24+A
def sol(t):return np.interp((t-frac)%Y,kn,A)
def sun(t):return (270+360*((t-frac)%Y-sol(t))/Y)%360
def wrap(x):return (x+180)%360-180
def jd(y):return swe.julday(y,1,1,0,swe.JUL_CAL)-epoch
def getmodel(name,variant='raw'):
 if name=='M':
  R,d,rs=35227972,13678,[643,585,501,391,255,93]
  dh=[16+715/760,12,9,6,3,11];vh=[33+715/760,17,9,4,0,-6]
  K=[286/287,286/287,495/194,496/195,497/196,498/197,500/198,498/198,497/196,496/195,493/194,286/287,286/287]
  ids=[(1,4,3,[5]),(4,1,2,[0])];planet=swe.MERCURY
 else:
  R,d,rs=177503012,3053,[255,231,198,156,105,45]
  dh=[41+719/760,171,12,42,8,10,6];vh=[52+719/760,206,12,31,0,-5,-5]
  if variant=='7':dh[-1]=7
  if variant=='43':dh[3]=43
  K=[797/209,791/209,515/156,515/137,515/92,515/86,515/84,515/83,515/84,515/86,515/92,515/137,515/156,797/209,797/209]
  ids=[(1,4,3,[5,6]),(5,2,3,[0,1])];planet=swe.VENUS
 P=R/(100*U);T=(S+d/100)/U;Q=T/4;L=T/24
 c=2*rs[1]-rs[0]-rs[2];B=[0]+[(rs[i]+rs[i+1])/2+c/4 for i in range(4)]
 B[0]=2*rs[0]-B[1];B += [2*rs[4]-B[4],0];B[6]=2*rs[5]-B[5]; B=np.array(B);cs=np.r_[0,np.cumsum(rs)]
 def G(x):
  x=np.asarray(x)%T;i=(x//Q).astype(int);z=x-i*Q;z=np.where(i%2,Q-z,z);j=np.minimum(5,(z//L).astype(int));u=(z-j*L)/L
  return (cs[j]+B[j]*u+(B[j+1]-B[j])*u*u/2)*np.where(i<2,1,-1)
 ev=[];D0=N*S//U
 for n in range(N-3,N+123):
  dn=n*S//U;lim=(n+1)*S//U-dn;O=(n*d%111037975)/(100*U)
  first=((R-dn*100*U%R)%R)/(100*U);ty=int(first>=P/2);x=first-ty*P/2
  while x<lim:
   ev.append((dn-D0+x,x-O,ty));x+=P/2;ty=1-ty
 ev=np.array(ev);p,x,ty=ev.T;ty=ty.astype(int);h=len(dh)
 DD=np.array([dh,dh[::-1]]);VV=np.array([vh,vh[::-1]]);K=np.array(K)
 return dict(name=name,variant=variant,planet=planet,p=p,x=x,ty=ty,P=P,G=G,DD=DD,VV=VV,K=K,ids=ids,h=h)
def prep(m,mode,sg,extra,pol):
 p,x,ty,h,K,DD,VV,G,ids=[m[k] for k in ['p','x','ty','h','K','DD','VV','G','ids']]
 k=np.where(ty==0,K[0],K[h]) if mode=='split' else K[0]
 c=G(x)*k/760*(2 if m['name']=='V' else 1);t=p+c+sol(p+c)
 nom=DD[ty];arc=VV[ty];bd=np.column_stack([np.zeros(len(p)),np.cumsum(nom,axis=1)])
 bb=sg*G((x+t-p)[:,None]+bd)*K[ty[:,None]*h+np.arange(h+1)]/760;delta=np.diff(bb,axis=1)
 D=nom+delta;V=arc+np.where(arc==0,0,delta);fi=np.array([ids[j][0] for j in ty]);ix=np.arange(len(p))
 if m['name']=='M':D[ix,fi]=nom[ix,fi]
 bd=np.column_stack([np.zeros(len(p)),np.cumsum(D,axis=1)])
 i=ix[1:];j=i-1;s=pol*np.where(ty[i]==1,-1,1)
 f=s*(sol(t[i])-sol(t[i]+bd[i,fi[i]]));g=s*(sol(t[j]+bd[j,fi[j]])-sol(t[j]+bd[j,h-1]))
 sd=np.zeros_like(D);sv=np.zeros_like(V)
 sv[i,0]+=f;sd[j,h-1]+=f;sd[i,fi[i]]+=f;sd[j,fi[j]]-=g;sv[j,h-1]-=g;sv[i,fi[i]]-=g
 if extra:
  for k,(ff,ss,ll,rr) in enumerate(ids):
   q=ty==k;ssg=pol*(1 if k==0 else -1);sd[q,ss]+=ssg*(sol(t[q]+bd[q,ss+1])-sol(t[q]+bd[q,ss]))
   for r in rr:sv[q,r]+=ssg*(sol(t[q]+bd[q,r+1])-sol(t[q]+bd[q,r]))
 return t,D,V,sd,sv
def apply(m,b,order,fix=False,rscope='all',rsgn=-1):
 t,D,V,sd,sv=b;D=D.copy();V=V.copy();ty,DD,VV,ids=m['ty'],m['DD'],m['VV'],m['ids'];nom=DD[ty];arc=VV[ty]
 for op in order:
  if op=='S':D+=sd;V+=sv;continue
  for k,(f,s,l,rr) in enumerate(ids):
   q=ty==k
   if op=='L':V[q,l]+=D[q,s]-DD[k,s]
   if op=='R':
    rrs=rr if rscope=='all' else [rr[0] if k==0 else rr[-1]] if rscope=='nearstay' else [rr[-1] if k==0 else rr[0]]
    V[q,f]+=rsgn*2*np.sum(V[q][:,rrs]-VV[k,rrs],axis=1)
   if op=='T' and m['name']=='M':
    D[q,s]+=V[q,f]-VV[k,f];spill=np.maximum(0,-D[q,s]);D[q,s]+=spill;D[q,l]-=spill
 for k,(f,s,l,rr) in enumerate(ids):
  if fix:D[ty==k,f]=DD[k,f]
 valid=np.all((D>=-1e-9)&((D>1e-9)|(abs(V)<1e-9))&(np.sign(V)==np.sign(arc)),axis=1)
 return t,D,V,valid
def modern(m,lo,hi):
 planet=m['planet'];a,b=jd(lo),jd(hi+1);grid=np.arange(a,b,5)
 flag=swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED
 def calc(t,p=planet):return swe.calc_ut(float(t+epoch),p,flag)[0]
 def el(t):return wrap(calc(t)[0]-calc(t,swe.SUN)[0])
 def vel(t):return calc(t)[3]
 def roots(fun,step,ang=False):
  ts=np.arange(a-350,b+350+step,step);v=np.array([fun(t) for t in ts]);ix=np.where((v[:-1]*v[1:]<0)&((abs(np.diff(v))<180) if ang else True))[0]
  return [(brentq(fun,ts[i],ts[i+1],xtol=1e-8),int(v[i]>0)) for i in ix]
 cc=roots(el,2,True);st=roots(vel,.75);c1=np.array([t for t,j in cc if j==1]);u=np.array([t for t,j in st if j==1]);v=np.array([t for t,j in st if j==0]);tb=prep(m,'same',1,False,1)[0]
 matches=[]
 for i in np.where((m['ty']==1)&(tb>=a)&(tb<b))[0]:
  ct=c1[np.argmin(abs(c1-tb[i]))];l=u[u<ct][-1];r=v[v>ct][0];matches.append([i,ct,l,r,r-l,-wrap(calc(r)[0]-calc(l)[0])])
 return a,b,grid,np.array([calc(t)[0] for t in grid]),np.array(matches)
def score(m,b,truth):
 t,D,V,valid=b;a,z,grid,yy,mt=truth;ty=m['ty'];ids=m['ids'];es=np.full(len(grid),np.nan);ix=np.searchsorted(t,grid,side='right')-1
 for i in np.unique(ix):
  j=np.where(ix==i)[0];bd=np.r_[0,np.cumsum(D[i])];va=np.r_[0,np.cumsum(V[i])];j=j[(grid[j]-t[i]<bd[-1])&valid[i]]
  es[j]=wrap(sun(t[i])+np.interp(grid[j]-t[i],bd,va)*360/C-yy[j])
 ii=np.where((t[:-1]<z)&(t[1:]>a))[0];jj=ii[valid[ii]]
 gaps=np.diff(t)-D[:-1].sum(1);ends=wrap(sun(t[:-1])+V[:-1].sum(1)*360/C-sun(t[1:]))
 arr=[]
 for i,ct,l,r,rd,ra in mt:
  i=int(i)
  if not(valid[i-1] and valid[i]):continue
  D0,D1=D[i-1],D[i];V0,V1=V[i-1],V[i];s0=ids[0][1];s1=ids[1][1]
  mid0=t[i-1]+sum(D0[:s0])+D0[s0]/2;mid1=t[i]+sum(D1[:s1])+D1[s1]/2
  arr.append([sum(D0[ids[0][3]])+sum(D1[ids[1][3]]),-(sum(V0[ids[0][3]])+sum(V1[ids[1][3]]))*360/C,rd,ra,mid0-l,mid1-r])
 arr=np.array(arr)
 def corr(a,b):return float(np.corrcoef(a,b)[0,1]) if np.std(a)>1e-9 and np.std(b)>1e-9 else None
 return es,dict(cover=int(np.isfinite(es).sum()),n=len(ii),bad=len(ii)-len(jj),gap=float(np.mean(abs(gaps[jj]))),end=float(np.mean(abs(ends[jj]))),events=len(arr),time=float(np.mean(abs(arr[:,0]-arr[:,2]))),arc=float(np.mean(abs(arr[:,1]-arr[:,3]))),rt=corr(arr[:,0],arr[:,2]),ra=corr(arr[:,1],arr[:,3]),rmodern=corr(mt[:,4],mt[:,5]),rinternal=corr(arr[:,0],arr[:,1]),stay=list(np.mean(abs(arr[:,4:6]),axis=0)))
def main():
 resall={};saved={}
 for name,variant in [('M','raw'),('V','raw'),('V','7'),('V','43')]:
  m=getmodel(name,variant)
  for lo,hi in [(724,762),(820,839)]:
   tr=modern(m,lo,hi);assert len(tr[-1])==len(set(tr[-1][:,1]))
   variants={}
   for mode,sg in [('split',1),('same',-1)]:
    b=prep(m,mode,sg,False,1);t,D,V,sd,sv=b
    nom=m['DD'][m['ty']];arc=m['VV'][m['ty']]
    variants[(mode,'raw')]=(t,nom,arc,np.ones(len(t),bool))
    if name=='M':
     for order,fix in [('L',False),('SLRT',False),('SLRT',True),('SLTR',False),('SLTR',True),('SRTL',False),('LRTS',False)]:
      variants[(mode,order+('fix' if fix else ''))]=apply(m,b,order,fix)
     variants[(mode,'SLRTextra')]=apply(m,prep(m,mode,sg,True,1),'SLRT')
    else:
     for order,rscope,sgn in [('L','all',-1),('SLR','all',-1),('SLR','nearstay',-1),('SLR','nearconj',-1),('SLR','all',1),('LRS','all',-1)]:
      variants[(mode,order+'_'+rscope+'_'+str(sgn))]=apply(m,b,order,False,rscope,sgn)
     variants[(mode,'SLRextra')]=apply(m,prep(m,mode,sg,True,1),'SLR')
   rr={k:score(m,v,tr) for k,v in variants.items()};mask=np.logical_and.reduce([np.isfinite(v[0]) for v in rr.values()])
   result={'/'.join(k):{**v[1],'mae':float(np.mean(abs(v[0][mask])))} for k,v in rr.items()}
   resall['/'.join(map(str,(name,variant,lo)))]={'grid':len(tr[2]),'common':int(mask.sum()),'matches':len(tr[-1]),'unique':len(set(tr[-1][:,1])),'rows':result}
   saved[(name,variant,lo)]=(m,tr,variants,rr)
 cross={}
 for lo in [724,820]:
  keys=[('V',v,lo) for v in ['raw','7','43']]
  mask=np.logical_and.reduce([np.isfinite(e[0]) for k in keys for e in saved[k][3].values()])
  cross[lo]={'common':int(mask.sum()),'rows':{k[1]:{'/'.join(n):float(np.mean(abs(e[0][mask]))) for n,e in saved[k][3].items()} for k in keys}}
 return {'version':swe.version,'groups':resall,'cross':cross}
if __name__=='__main__':print(json.dumps(main(),ensure_ascii=False,indent=2))
