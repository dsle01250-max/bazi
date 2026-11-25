"""P470: exact nominal daily-rate audit and continuous interpolation diagnostics.
Frozen P469 dependency. Saved entry reconstructed from actual Python execution.
"""
from pathlib import Path
import runpy,json
from fractions import Fraction as F
g=runpy.run_path(str(Path(__file__).with_name("历推P469_金星留点定义与日度独立通道_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
def rates470(ver):
 return np.array([16/3,-9/5,0,-10,0,-9,15 if ver=='new' else -15,-15 if ver=='new' else 15,9,0,10,0,9/5,-16/3])/760
def exact470():
 out=[]
 for tb in ['raw','7','43']:
  dh=[F(41)+F(719,760),F(171),F(12),F(43 if tb=='43' else 42),F(8),F(10),F(7 if tb=='7' else 6)]
  vh=[F(52)+F(719,760),F(206),F(12),F(31),F(0),F(-5),F(-5)]
  d=dh+dh[::-1];v=vh+vh[::-1]
  for ver in ['new','old']:
   k=[F(16,3),-F(9,5),0,-10,0,-9,15 if ver=='new' else -15,-15 if ver=='new' else 15,9,0,10,0,F(9,5),-F(16,3)]
   k=[F(z)/760 for z in k];u=[b/a-c*a/2 for a,b,c in zip(d,v,k)];w=[b/a+c*a/2 for a,b,c in zip(d,v,k)]
   assert all(a*(b+c)/2==z for a,b,c,z in zip(d,u,w,v))
   a=[b/c-z*(c-1)/2 for b,c,z in zip(v,d,k)]
   assert all(n*q+z*n*(n-1)/2==b for n,q,z,b in zip(d,a,k,v))
   out.append(dict(table=tb,ver=ver,retroJump=float(sum(abs(w[i]-u[i+1]) for i in [5,6,7])/3),slowToStay=str(2*v[3]/d[3]-v[2]/d[2]),integralExact=True))
 return out
def coeff470(m,D,V,kind):
 ty=m['ty'];mu=V/D;n,h=D.shape
 if kind=='uniform':return mu,np.zeros_like(mu),np.zeros_like(mu)
 if kind in ['new','old']:
  k=rates470(kind).reshape(2,7)[ty];return mu-k*D/2,k*D,np.zeros_like(mu)
 left=mu[:,:-1];right=mu[:,1:];same=left*right>0
 interior=np.divide(2*left*right,left+right,out=np.zeros_like(left),where=same)
 for j,idx in [(0,2),(1,4)]:
  mask=ty==j;interior[mask,idx-1]=mu[mask,idx];interior[mask,idx]=mu[mask,idx]
 b=np.column_stack([mu[:,0],interior,mu[:,-1]])
 a=b[:,:-1];z=b[:,1:]
 B=6*mu-4*a-2*z;Cq=3*a+3*z-6*mu
 return a,B,Cq
def run470():
 out={};raws={};lin=[]
 for tb in ['raw','7','43']:
  m=getmodel('V',tb)
  for lo,hi in [(724,762),(820,839)]:
   tr=modern(m,lo,hi);a,b,grid,truth,match=tr
   speed=np.array([swe.calc_ut(float(t+epoch),swe.VENUS,swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED)[0][3] for t in grid])
   res={};errs={}
   for base in ['raw','base','dayflip','nearstayflip']:
    t,D,V,valid=build469(m,'same',base);ty=m['ty'];mu=V/D
    ii=np.where((t[:-1]<b)&(t[1:]>a))[0]
    q=np.where(ty==0,2*mu[:,3]-mu[:,2],2*mu[:,3]-mu[:,4])
    lin.append([tb,lo,base,float(np.mean(abs(q[ii]))),float(np.max(abs(q[ii]))),int(np.sum(abs(q[ii])<1e-9)),len(ii)])
    for kind in ['uniform','new','old','cubic']:
     u,B,Cq=coeff470(m,D,V,kind);end=u+B+Cq
     r=np.divide(-B,2*Cq,out=np.zeros_like(B),where=abs(Cq)>1e-12);r=np.clip(r,0,1);mid=u+B*r+Cq*r*r
     loq=np.minimum(np.minimum(u,end),mid);hiq=np.maximum(np.maximum(u,end),mid)
     bad=np.any(((V>0)&(loq<-1e-9))|((V<0)&(hiq>1e-9))|((V==0)&((abs(loq)>1e-9)|(abs(hiq)>1e-9))),axis=1)
     integ=np.max(abs(D*(u+B/2+Cq/3)-V))
     es=np.full(len(grid),np.nan);vs=es.copy()
     ix=np.searchsorted(t,grid,side='right')-1
     for i in np.unique(ix):
      js=np.where(ix==i)[0];bd=np.r_[0,np.cumsum(D[i])];va=np.r_[0,np.cumsum(V[i])]
      js=js[(grid[js]-t[i]<bd[-1])&valid[i]]
      j=np.searchsorted(bd,grid[js]-t[i],side='right')-1
      f=(grid[js]-t[i]-bd[j])/D[i,j]
      es[js]=wrap(sun(t[i])+(va[j]+D[i,j]*(u[i,j]*f+B[i,j]*f*f/2+Cq[i,j]*f**3/3))*360/C-truth[js])
      vs[js]=(u[i,j]+B[i,j]*f+Cq[i,j]*f*f)*360/C-speed[js]
     key=base+'/'+kind;errs[key]=(es,vs)
     res[key]=dict(coverage=int(np.isfinite(es).sum()),bad=int(sum(bad[ii])),integral=float(integ),jump=float(np.mean(abs(end[ii,:-1]-u[ii,1:]))))
   mask=np.logical_and.reduce([np.isfinite(x[0]) for x in errs.values()])
   for key,(e,v) in errs.items():
    res[key].update(mae=float(np.mean(abs(e[mask]))),speed=float(np.mean(abs(v[mask]))))
   out[tb,lo]=dict(n=int(mask.sum()),rows=res);raws[tb,lo]=errs
 return out,lin,raws
if __name__=='__main__':
 out,lin,raws=run470()
 cross={lo:int(np.logical_and.reduce([np.isfinite(e[0]) for tb in ['raw','7','43'] for e in raws[tb,lo].values()]).sum()) for lo in [724,820]}
 print(json.dumps({'exact':exact470(),'linear':lin,'groups':{str(k):v for k,v in out.items()},'cross':cross},ensure_ascii=False,indent=2))
