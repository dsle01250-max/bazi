"""P474: reproduction entry assembled from actual Python core and P468 upstream.
Saved entry not separately run. Modern ephemeris scoring only."""
import importlib.util,pathlib,math,json
import numpy as np,swisseph as swe
from scipy.optimize import brentq
p=pathlib.Path(__file__).with_name("历推P468_金水算子顺序与双退外验_chatgpt.py")
spec=importlib.util.spec_from_file_location("p468",p);m0=importlib.util.module_from_spec(spec);spec.loader.exec_module(m0)
def make(name,var):
 m=m0.getmodel(name,var);t,D,V,_=m0.apply(m,m0.prep(m,'same',-1,False,1),'L')
 qh=[22,-50,0,-76,0,-31] if name=='M' else [16/3,-9/5,0,-10,0,-9,15]
 q=np.array([qh,[-x for x in qh[::-1]]])[m['ty']]/760
 return dict(t=t,D=D,V=V,q=q,ty=m['ty'],planet=m['planet'],ids=[x[:3] for x in m['ids']])
def alloc(D,mode):
 D=np.rint(D*760).astype(np.int64);b=np.r_[0,np.cumsum(D)];T=b[-1];total=T//760*760
 if mode=='raw':return D/760
 if mode=='F':z=np.diff(b//760)*760
 if mode=='R':z=np.diff(-((T-b)//760))*760
 if mode=='P':
  z=D//760*760
  for i in range(0,len(D),2):
   j=min(i+2,len(D));target=(b[j]//760-b[i]//760)*760;idx=sorted(range(i,j),key=lambda h:(-(D[h]%760),h))
   for h in idx[:int((target-sum(z[i:j]))//760)]:z[h]+=760
 z[-1]+=T-total
 assert z.sum()==T and np.all(z>0)
 return z/760
def pieces(start,d):
 cuts=np.r_[0,np.arange(math.floor(start)+1,start+d-1e-10)-start,d]
 return cuts,np.diff(cuts)
def solve(t,d,v,q,ty,model):
 h=len(d);p=2 if ty==0 else h-3;s=4 if ty==0 else h-5
 mu=v/d;a=np.zeros(h);z=np.zeros(h);b=np.zeros(h);c=np.zeros(h)
 cuts=[pieces(t+sum(d[:i]),d[i])[0] for i in range(h)]
 alpha=np.array([np.dot(np.diff(x),np.arange(len(x)-1))/d[i]/max(1,len(x)-2) for i,x in enumerate(cuts)])
 if model in ('daily_anchor','linear_anchor'):
  lam=alpha if model=='daily_anchor' else np.full(h,.5)
  a[p]=z[p]=mu[p];direction=1 if ty==0 else -1
  for step in (-direction,direction):
   prev=p
   for i in range(p+step,h if step>0 else -1,step):
    if i==s:a[i]=z[i]=0;prev=i;continue
    if step>0:a[i]=z[prev];z[i]=(mu[i]-(1-lam[i])*a[i])/lam[i]
    else:z[i]=a[prev];a[i]=(mu[i]-lam[i]*z[i])/(1-lam[i])
    prev=i
  b=z-a
 elif model=='quadratic_anchor':
  edge=np.zeros(h+1);edge[0]=mu[0];edge[-1]=mu[-1]
  for i in range(1,h):
   x,y=mu[i-1:i+1];edge[i]=2*x*y/(x+y) if x*y>0 else 0
  edge[p:p+2]=mu[p];edge[s:s+2]=0
  a=edge[:-1];z=edge[1:];b=6*mu-4*a-2*z;c=3*a+3*z-6*mu
 elif model=='fixed':
  k=q*(d-1)/d;a=mu-k*d/2;z=mu+k*d/2;b=z-a
 return a,z,b,c,cuts,p,s
def evaluate_stage(a,z,b,c,cut,d,v,model):
 if model=='daily_anchor':
  w=np.diff(cut);r=np.linspace(a,z,len(w));x=np.r_[0,np.cumsum(w*r)]
  return min(r),max(r),x[-1],r,x
 candidates=[a,z]
 if abs(c)>1e-14 and 0<-b/(2*c)<1:candidates.append(a-b*b/(4*c))
 return min(candidates),max(candidates),d*(a+b/2+c/3),None,None
def modern(m,lo,hi):
 a,b=m0.jd(lo),m0.jd(hi+1);grid=np.arange(math.ceil(a),b);flag=swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED
 def calc(t,p=m['planet']):return swe.calc_ut(float(t+m0.epoch),p,flag)[0]
 def el(t):return m0.wrap(calc(t)[0]-calc(t,swe.SUN)[0])
 def roots(fun,step,ang=False):
  ts=np.arange(a-350,b+350+step,step);v=np.array([fun(t) for t in ts]);ix=np.where((v[:-1]*v[1:]<0)&((abs(np.diff(v))<180) if ang else True))[0]
  return [(brentq(fun,ts[i],ts[i+1],xtol=1e-8),int(v[i]>0)) for i in ix]
 cc=roots(el,2,True);st=roots(lambda t:calc(t)[3],.75);c1=np.array([t for t,j in cc if j==1]);u=np.array([t for t,j in st if j==1]);v=np.array([t for t,j in st if j==0])
 matches=[]
 for i in np.where((m['ty']==1)&(m['t']>=a)&(m['t']<b))[0]:
  ct=c1[np.argmin(abs(c1-m['t'][i]))];l=u[u<ct][-1];r=v[v>ct][0];matches.append([i,ct,l,r])
 return grid,np.array([calc(t) for t in grid]),np.array(matches)
models=['fixed','daily_anchor','linear_anchor','quadratic_anchor'];modes=['raw','F','R','P']
def run_group(name,var,lo,hi):
 m=make(name,var);t=m['t'];ii=np.where((t[:-1]<m0.jd(hi+1))&(t[1:]>m0.jd(lo)))[0]
 grid,truth,mt=modern(m,lo,hi);ix=np.searchsorted(t,grid,side='right')-1
 out={};pred={};gates={};sc={}
 for mode in modes:
  dd={i:alloc(m['D'][i],mode) for i in ii};vv={i:np.rint(m['V'][i]*760)/760 for i in ii}
  ratios=[]
  for i in ii:
   d=dd[i];v=vv[i];ty=m['ty'][i];p=2 if ty==0 else len(d)-3;s=m['ids'][ty][1];j=s-1 if ty==0 else s+1
   ratios.append((v[j]/d[j])/(v[p]/d[p]))
  x=np.array(ratios);sc[mode]=dict(n=len(x),min=float(min(x)),max=float(max(x)),linear=int(np.sum(abs(x-.5)<1e-9)),quadraticMonotone=int(np.sum((x>=1/3-1e-9)&(x<=2/3+1e-9))),generalMonotone=int(np.sum((x>0)&(x<1))))
  for model in models:
   pos=np.full(len(grid),np.nan);vel=pos.copy();gap=[];slow=[];viol=0;badstage=0;integral=0;halfok=0;monobad=0;monocheck=0
   for i in ii:
    d=dd[i];v=vv[i];q=m['q'][i];ty=m['ty'][i];a,z,b,c,cuts,p,s=solve(t[i],d,v,q,ty,model)
    gaps=abs(a[1:]-z[:-1]);gap.extend(gaps);jslow=s-1 if ty==0 else s+1;slow.append(abs(z[jslow] if ty==0 else a[jslow]))
    bd=np.r_[0,np.cumsum(d)];arc=np.r_[0,np.cumsum(v)];bh=0
    for j in range(len(d)):
     mn,mx,integ,r,x=evaluate_stage(a[j],z[j],b[j],c[j],cuts[j],d[j],v[j],model);integral=max(integral,abs(integ-v[j]))
     wrong=(v[j]>0 and mn<-1e-9) or (v[j]<0 and mx>1e-9) or (v[j]==0 and max(abs(mn),abs(mx))>1e-9)
     badstage+=int(wrong);bh+=int(wrong)
     if abs(q[j])>1e-12:
      monocheck+=1;slopes=[z[j]-a[j]] if model=='daily_anchor' else [b[j],b[j]+2*c[j]]
      monobad+=int(min(np.sign(q[j])*np.array(slopes))<-1e-9)
     jj=np.where((ix==i)&(grid>=t[i]+bd[j])&(grid<t[i]+bd[j+1]))[0];local=grid[jj]-t[i]-bd[j];u=local/d[j]
     if model=='daily_anchor':
      k=np.clip(np.searchsorted(cuts[j],local,side='right')-1,0,len(r)-1);off=x[k]+r[k]*(local-cuts[j][k]);rate=r[k]
     else:off=d[j]*(a[j]*u+b[j]*u*u/2+c[j]*u*u*u/3);rate=a[j]+b[j]*u+c[j]*u*u
     pos[jj]=m0.wrap(m0.sun(t[i])+(arc[j]+off)*360/m0.C-truth[jj,0]);vel[jj]=rate*360/m0.C-truth[jj,3]
    viol+=int(bh>0);halfok+=int(bh==0 and max(gaps)<1e-8)
   pred[(mode,model)]=(pos,vel);out[(mode,model)]=dict(badstage=badstage,badhalf=viol,halfok=halfok,interfaceMAE=float(np.mean(gap)),interfaceMax=float(max(gap)),slowMAE=float(np.mean(slow)),slowMax=float(max(slow)),integral=float(integral),monoBad=monobad,monoCheck=monocheck)
  dif=[]
  for i,ct,l,r in mt:
   i=int(i)
   if i-1 not in dd or i not in dd:continue
   s0=m['ids'][0][1];s1=m['ids'][1][1];D0=dd[i-1];D1=dd[i]
   l0=t[i-1]+sum(D0[:s0]);r0=l0+D0[s0];l1=t[i]+sum(D1[:s1]);r1=l1+D1[s1]
   dif.append([l0-l,r0-l,(l0+r0)/2-l,l1-r,r1-r,(l1+r1)/2-r])
  gates[mode]=dict(events=len(dif),unique=len(set(mt[:,1])),mae=np.mean(np.abs(dif),axis=0).tolist())
 mask=np.logical_and.reduce([np.isfinite(p[0]) for p in pred.values()])
 for k,(p,v) in pred.items():out[k].update(mae=float(np.mean(abs(p[mask]))),speed=float(np.mean(abs(v[mask]))))
 return dict(halves=len(ii),grid=len(grid),common=int(mask.sum()),stages=len(ii)*len(m['D'][0]),quantD=float(np.max(abs(m['D'][ii]*760-np.rint(m['D'][ii]*760)))),quantV=float(np.max(abs(m['V'][ii]*760-np.rint(m['V'][ii]*760)))),rows={'/'.join(k):v for k,v in out.items()},stay=gates,slowRatio=sc)
if __name__=='__main__':
 print(json.dumps({f'{n}/{v}/{lo}':run_group(n,v,lo,hi) for n,v in [('M','raw'),('V','raw'),('V','7'),('V','43')] for lo,hi in [(724,762),(820,839)]},indent=2))
