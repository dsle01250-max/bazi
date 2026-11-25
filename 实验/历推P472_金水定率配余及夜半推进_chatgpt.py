"""P472 reproduction entry, reconstructed from executed Python core; CLI NOT_RUN."""
import importlib.util, pathlib, math, json
import numpy as np
import swisseph as swe
p=pathlib.Path(__file__).with_name("历推P468_金水算子顺序与双退外验_chatgpt.py")
spec=importlib.util.spec_from_file_location("p468",p)
m0=importlib.util.module_from_spec(spec);spec.loader.exec_module(m0)
def alloc(d,mode):
 b=np.r_[0,np.cumsum(d)];T=b[-1];n=len(d);total=math.floor(T)
 if mode=='F': z=np.diff(np.floor(b)).astype(float)
 elif mode=='R': z=np.diff(np.ceil(b-T)+total).astype(float)
 elif mode=='P':
  z=np.zeros(n);f=np.floor(d)
  for i in range(0,n,2):
   j=min(i+2,n);target=math.floor(b[j])-math.floor(b[i]);z[i:j]=f[i:j]
   idx=sorted(range(i,j),key=lambda h:(-(d[h]-f[h]),h))
   for h in idx[:int(target-sum(f[i:j]))]:z[h]+=1
 else:return d.copy()
 z[-1]+=T-total
 assert abs(sum(z)-T)<1e-8 and min(z)>0
 return z
def rates(start,d,v,k,clock):
 cuts=np.r_[0,np.arange(math.floor(start)+1,start+d)-start,d] if clock=='mid' else np.r_[0,np.arange(1,d),d]
 w=np.diff(cuts);j=np.arange(len(w));a=(v-k*np.dot(w,j))/d;r=a+k*j
 return cuts,r,np.r_[0,np.cumsum(w*r)]
def main():
 out={};flag=swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED
 for name,var in [('M','raw'),('V','raw'),('V','7'),('V','43')]:
  m=m0.getmodel(name,var);t,D,V,valid=m0.apply(m,m0.prep(m,'same',-1,False,1),'L')
  ty,ids,planet=m['ty'],m['ids'],m['planet']
  qh=[22,-50,0,-76,0,-31] if name=='M' else [16/3,-9/5,0,-10,0,-9,15]
  q=np.array([qh,[-x for x in qh[::-1]]])[ty]/760
  for lo,hi in [(724,762),(820,839)]:
   a,b=m0.jd(lo),m0.jd(hi+1);grid=np.arange(math.ceil(a),b)
   actual=np.array([swe.calc_ut(float(g+m0.epoch),planet,flag)[0] for g in grid])
   ii=np.where((t[:-1]<b)&(t[1:]>a))[0];ix=np.searchsorted(t,grid,side='right')-1
   pred={};stats={}
   for mode in ['raw','F','R','P']:
    for version in ['old','new']:
     for clock in ['stage','mid']:
      key='/'.join([mode,version,clock]);pos=np.full(len(grid),np.nan);vel=pos.copy();wrong=0;res=0;bdmove=[];gap=[];stay=[];nd=0
      for i in ii:
       d=alloc(D[i],mode);bd=np.r_[0,np.cumsum(d)];arc=np.r_[0,np.cumsum(V[i])]
       bdmove.extend(abs(bd-np.r_[0,np.cumsum(D[i])])[1:-1]);gap.append(abs(sum(d)-sum(D[i])))
       s=ids[ty[i]][1];stay.append(abs(bd[s]+d[s]/2-(sum(D[i,:s])+D[i,s]/2)))
       for j in range(len(d)):
        k=q[i,j]*(d[j]-1)/d[j] if version=='new' else q[i,j]
        cuts,r,x=rates(t[i]+bd[j],d[j],V[i,j],k,clock);res=max(res,abs(x[-1]-V[i,j]));wrong+=int(np.any(r*np.sign(V[i,j])<-1e-10));nd+=len(r)
        jj=np.where((ix==i)&(grid>=t[i]+bd[j])&(grid<t[i]+bd[j+1]))[0]
        local=grid[jj]-t[i]-bd[j];idx=np.clip(np.searchsorted(cuts,local,side='right')-1,0,len(r)-1)
        pos[jj]=m0.wrap(m0.sun(t[i])+(arc[j]+x[idx]+r[idx]*(local-cuts[idx]))*360/m0.C-actual[jj,0]);vel[jj]=r[idx]*360/m0.C-actual[jj,3]
      pred[key]=(pos,vel);stats[key]=dict(boundary=float(np.mean(bdmove)),stay=float(np.mean(stay)),wrong=wrong,arcResid=float(res),daypieces=nd,gap=float(max(gap)))
   common=np.logical_and.reduce([np.isfinite(p[0]) for p in pred.values()])
   for k,(p,v) in pred.items():stats[k].update(mae=float(np.mean(abs(p[common]))),speed=float(np.mean(abs(v[common]))))
   out[f'{name}/{var}/{lo}']=dict(halves=len(ii),grid=len(grid),common=int(common.sum()),differentFR=sum(not np.allclose(alloc(D[i],'F'),alloc(D[i],'R')) for i in ii),differentFP=sum(not np.allclose(alloc(D[i],'F'),alloc(D[i],'P')) for i in ii),rows=stats)
 return out
if __name__=='__main__':print(json.dumps(main(),indent=2))
