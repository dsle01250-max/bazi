"""P469: Venus event definitions and independent correction sign diagnostics.
The saved entry uses P468 as frozen dependency; actual Python kernel executed the core below.
No historical parameter fitting. Entry not separately run after saving.
"""
from pathlib import Path
import runpy, json
g=runpy.run_path(str(Path(__file__).with_name("历推P468_金水算子顺序与双退外验_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
def build469(m, mode, kind):
 t,D,V,sd,sv=prep(m,mode,1,False,1)
 ty=m['ty']; nom=m['DD'][ty]; arc=m['VV'][ty]; d=D-nom
 D=nom.copy(); V=arc.copy(); rd=arc<0
 if kind!='raw':
  ds=np.ones_like(D); vs=np.ones_like(V)
  if kind=='bothflip':ds*=-1;vs*=-1
  if kind=='dayflip':ds[rd]=-1
  if kind=='arcflip':vs[rd]=-1
  if kind=='dayallflip':ds*=-1
  if kind=='arcallflip':vs*=-1
  if kind=='nearstayflip':
   for j,(_,s,l,rr) in enumerate(m['ids']):ds[ty==j,rr[0] if j==0 else rr[-1]]=-1
  if kind=='nearconjflip':
   for j,(_,s,l,rr) in enumerate(m['ids']):ds[ty==j,rr[-1] if j==0 else rr[0]]=-1
  D+=ds*d;V+=np.where(arc==0,0,vs*d)
  for j,(f,s,l,rr) in enumerate(m['ids']):V[ty==j,l]+=D[ty==j,s]-nom[ty==j,s]
 valid=np.all((D>=-1e-9)&((D>1e-9)|(abs(V)<1e-9))&(np.sign(V)==np.sign(arc)),axis=1)
 return t,D,V,valid
def events469(m,b,tr):
 t,D,V,valid=b; arr=[]
 for i,ct,l,r,rd,ra in tr[-1]:
  i=int(i)
  if not(valid[i-1] and valid[i]):continue
  s0=m['ids'][0][1];s1=m['ids'][1][1]
  d0,d1=D[i-1],D[i];v0,v1=V[i-1],V[i]
  retro=sum(d0[s0+1:])+sum(d1[:s1])
  arc=-(sum(v0[s0+1:])+sum(v1[:s1]))*360/C
  gap=t[i]-t[i-1]-sum(d0)
  p0=t[i-1]+sum(d0[:s0]);p1=t[i]+sum(d1[:s1])
  mid=p1+d1[s1]/2-(p0+d0[s0]/2)
  outer=p1+d1[s1]-p0;strictspan=p1-(p0+d0[s0])
  arr.append([i,ct,l,r,rd,ra,retro,arc,gap,strictspan,mid,outer,p0+d0[s0]/2-l,p1+d1[s1]/2-r,d0[s0],d1[s1]])
 return np.array(arr)
def stat469(a):
 def r(x,y):return float(np.corrcoef(x,y)[0,1]) if np.std(x)>1e-9 and np.std(y)>1e-9 else None
 out={'n':len(a),'actualMean':float(np.mean(a[:,4])),'actualArc':float(np.mean(a[:,5])),'modernR':r(a[:,4],a[:,5]),'arcMAE':float(np.mean(abs(a[:,7]-a[:,5]))),'arcR':r(a[:,7],a[:,5]),'gapMAE':float(np.mean(abs(a[:,8]))),'stayMAE':np.mean(abs(a[:,12:14]),axis=0).tolist()}
 for key,k in [('strict',6),('span',9),('mid',10),('outer',11)]:
  out[key]=[float(np.mean(a[:,k])),float(np.mean(abs(a[:,k]-a[:,4]))),r(a[:,k],a[:,4]),r(a[:,k],a[:,7])]
 return out
kinds469=['raw','base','bothflip','dayflip','arcflip','dayallflip','arcallflip','nearstayflip','nearconjflip']
def run469():
 results={};evs={};masks={}
 for table in ['raw','7','43']:
  m=getmodel('V',table)
  for lo,hi in [(724,762),(820,839)]:
   tr=modern(m,lo,hi);assert len(set(tr[-1][:,1]))==len(tr[-1])
   rows={};errors={}
   for mode in ['split','same']:
    for kind in kinds469:
     key=mode+'/'+kind;b=build469(m,mode,kind);er,sc=score(m,b,tr);a=events469(m,b,tr)
     assert np.max(abs(a[:,9]-a[:,6]-a[:,8]))<1e-8
     assert np.max(abs(a[:,10]-a[:,9]-(a[:,14]+a[:,15])/2))<1e-8
     rows[key]={**stat469(a),'cover':sc['cover'],'bad':sc['bad'],'end':sc['end']}
     errors[key]=er;evs[(table,lo,key)]=a
   mask=np.logical_and.reduce([np.isfinite(e) for e in errors.values()])
   for k,e in errors.items():rows[k]['mae']=float(np.mean(abs(e[mask])))
   results[(table,lo)]={'grid':len(tr[2]),'common':int(mask.sum()),'rows':rows};masks[(table,lo)]=errors
 return results,evs,masks
if __name__=='__main__':
 r,e,ms=run469()
 cross={lo:int(np.logical_and.reduce([np.isfinite(x) for tb in ['raw','7','43'] for x in ms[(tb,lo)].values()]).sum()) for lo in [724,820]}
 print(json.dumps({'epoch':epoch,'results':{str(k):v for k,v in r.items()},'crossCommon':cross,'events':{str(k):v.tolist() for k,v in e.items()}},ensure_ascii=False))
