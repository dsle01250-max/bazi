"""P439: frozen P438 predictions; same-time event anchor and speed diagnostics."""
from pathlib import Path
import hashlib,json
p=Path(__file__).with_name('历推P438_中印五星统一网格_实跑_chatgpt.py')
raw438=p.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw438)).encode()+b'\0'+raw438).hexdigest()=='485d670957aeabbdc76f1bcf7f6f1b41032f26c6'
exec(compile(raw438.decode().split('\ndef stats(e,rel):')[0],str(p),'exec'))
# Do not change P438 parameters. For Mercury retain exact P437 discrete integral.
TH=.05 # diagnostic deadband degrees/day; also report strict sign

def modern(t,p):return swe.calc_ut(float(t),p,flags)[0][0]
def cn_meta(name,grid):
 if name=='Mars':
  es=[(t,D,V,None,0) for t,D,V in EV[name]]
 else:
  es=[]
  for t,typ,x in ev[name]:
   D,V=segments(name,water,typ,x,'special');ds=dm if typ==0 else [-a for a in dm[::-1]]
   es.append((t,np.array(D,float),np.array(V,float),cum(D,V,ds),typ))
 ts=[e[0] for e in es];data=np.full((len(grid),5),np.nan)
 for j,t in enumerate(grid):
  i=bisect_right(ts,t)-1
  if i<0 or i==len(es)-1:continue
  st,D,V,model,typ=es[i];B=np.r_[0,np.cumsum(D)];u=t-st
  if u<=0 or u>=B[-1]:continue
  k=np.searchsorted(B,u,side='right')-1
  arc=(np.sum(V[:k])+V[k]*(u-B[k])/D[k]) if model is None else calc_at(model,np.array([u]))[0]
  data[j]=[sun(st)+arc*360/float(C),i,k,typ,st]
 return data,es

def roots_near(st,sp):
 # local conjunction (not opposition); only independent modern diagnostic.
 def f(t):return wrap(modern(t,sp)-modern(t,swe.SUN))
 roots=[];a=st-25;fa=f(a)
 for b in np.arange(a+1,st+26,1):
  fb=f(b)
  if fa*fb<0 and abs(fa-fb)<180:
   l,h=a,b;fl=fa
   for _ in range(35):
    m=(l+h)/2;fm=f(m)
    if fl*fm>0:l=m;fl=fm
    else:h=m
   roots.append((l+h)/2)
  a,fa=b,fb
 return roots

def cl(x):return np.where(x>TH,1,np.where(x<-TH,-1,0))
def speed_stat(c,i,t):
 return [len(t),*np.mean(abs(np.column_stack([c-t,i-t])),axis=0).tolist(),int(sum(cl(c)==cl(t))),int(sum(cl(i)==cl(t))),int(sum(np.sign(c)==np.sign(t))),int(sum(np.sign(i)==np.sign(t))),*[int(sum(cl(t)==j)) for j in [1,0,-1]]]

def main439():
 out={};saved={};anchor_cache={};all_joint={}
 for lo,hi in wins:
  ids=np.arange(math.ceil(swe.julday(lo,1,1,0,swe.JUL_CAL)-jd0),math.ceil(swe.julday(hi+1,1,1,0,swe.JUL_CAL)-jd0));grid=jd0+ids
  d=[F(j-jdK)+offsetI for j in grid];s=angleI(d,RI['Sun']);ay=np.array([float(ayana(x-offsetI)) for x in d]);suntrue=np.array([modern(t,swe.SUN) for t in grid]);st_i=(s+eq(s,angleI(d,apsI['Sun'],1000*BI),(14,13+2/3),'m'))/60
  for name,sp in [('Mars',swe.MARS),('Mercury',swe.MERCURY)]:
   cn,es=cn_meta(name,grid);mask=np.isfinite(cn[:,0]);truth=np.array([modern(t,sp) for t in grid]);body=angleI(d,RI[name]);ap=angleI(d,apsI[name],1000*BI);mp,ss=paramsI[name];m,u=(s,body) if name=='Mercury' else (body,s)
   ip=four(m,u,ap,mp,ss)/60+ay;no=(m+eq(m,u,ss,'s'))/60+ay
   ce=wrap(cn[:,0]-truth);ie=wrap(ip-truth);ne=wrap(no-truth)
   # anchor at ancient event time, NOT substituting an event epoch.
   a=np.full(len(grid),np.nan);solerr=a.copy();elong=a.copy()
   for j in np.flatnonzero(mask):
    key=(name,int(cn[j,1]));t=cn[j,4]
    if key not in anchor_cache:
     tplanet=modern(t,sp);tsun=modern(t,swe.SUN);roots=roots_near(t,sp)
     anchor_cache[key]=(wrap(sun(t)-tplanet),wrap(sun(t)-tsun),wrap(tplanet-tsun),t,roots)
    a[j],solerr[j],elong[j],_,_=anchor_cache[key]
   b=wrap(ce-a);assert np.max(abs(ce[mask]-a[mask]-b[mask]))<1e-8
   assert np.max(abs(a[mask]-solerr[mask]+elong[mask]))<1e-8
   # Same daily interval and exact same Chinese event/stage identity.
   cvel=wrap(np.diff(cn[:,0]));ivel=wrap(np.diff(ip));tvel=wrap(np.diff(truth));nvel=wrap(np.diff(no))
   valid=mask[:-1]&mask[1:];same_event=cn[:-1,1]==cn[1:,1];same_stage=cn[:-1,2]==cn[1:,2]
   groups={'all':valid,'within':valid&same_event&same_stage,'stage_boundary':valid&same_event&~same_stage,'event_boundary':valid&~same_event}
   assert sum(groups[k].sum() for k in ('within','stage_boundary','event_boundary'))==valid.sum()
   assert np.max(abs(wrap(np.diff(ce))[valid]-(cvel-tvel)[valid]))<1e-8
   vals=np.column_stack([ce,ie,a,b,solerr,elong,ne]);speed=np.column_stack([cvel,ivel,tvel,nvel]);saved[lo,name]=(vals,mask,speed,groups,cn)
   old=outer_calc('Mars',grid) if name=='Mars' else np.array([get.get(int(j),(0,np.nan,0))[1] for j in ids]) if False else None
   if name=='Mercury':
    rr,_=get_china(lo,hi,name,water,dm,'special');old=np.array([rr[j][1] if j in rr else np.nan for j in ids])
   assert np.array_equal(mask,np.isfinite(old));assert np.max(abs(wrap(cn[mask,0]-old[mask])))<1e-8
  all_joint[lo]=saved[lo,'Mars'][1]&saved[lo,'Mercury'][1]
 def pos(v):
  e,i,a,b,ss,el,no=v.T;return [len(v),*np.mean(abs(v),axis=0).tolist(),float(np.mean(e*e)),float(np.mean(a*a)),float(np.mean(b*b)),float(2*np.mean(a*b)),float(np.mean(abs(b)<abs(e)))]
 for name in ('Mars','Mercury'):
  for lo in [x[0] for x in wins]+['all']:
   ls=[lo] if lo!='all' else [x[0] for x in wins];rr=[saved[l,name] for l in ls];row={}
   row['position']=pos(np.concatenate([v[m] for v,m,sp,g,c in rr]));row['joint_position']=pos(np.concatenate([saved[l,name][0][all_joint[l]] for l in ls]))
   for k in ('all','within','stage_boundary','event_boundary'):
    a=np.concatenate([sp[g[k]] for v,m,sp,g,c in rr]);row[k]=speed_stat(*a[:,:3].T) if len(a) else [0];
    if k=='within':row['no_q3_speed_mae']=float(np.mean(abs(a[:,3]-a[:,2])));row['by_truth_motion']={str(j):speed_stat(*a[cl(a[:,2])==j,:3].T) for j in (1,0,-1)}
   # phase/stage stratification at same-date samples
   row['stage']={str(k):pos(np.concatenate([v[m&(c[:,2]==k)] for v,m,sp,g,c in rr])) for k in range(10 if name=='Mars' else 6)}
   out[f'{name}/{lo}']=row
  anchors=[v for (n,j),v in anchor_cache.items() if n==name];unique=[v for v in anchors if len(v[4])==1];times=np.array([v[3]-v[4][0] for v in unique]);out[name+'/events']={'n':len(anchors),'unique':len(unique),'none':sum(len(v[4])==0 for v in anchors),'multiple':sum(len(v[4])>1 for v in anchors),'time_mae':float(np.mean(abs(times))),'bias':float(times.mean()),'max':float(max(abs(times)))}
 result={'version':swe.version,'numpy':np.__version__,'threshold':TH,'out':out}
 Path(__file__).with_name('p439_result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main439()
