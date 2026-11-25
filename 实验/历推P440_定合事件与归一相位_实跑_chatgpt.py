"""P440: event-level roots and phase-shape controls; no modern fitting."""
from pathlib import Path
import hashlib,json
p=Path(__file__).with_name('历推P439_火水定合锚点与运动误差_实跑_chatgpt.py')
raw=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c16d29782539810d7ac8f23a467b7e43c462a770'
exec(compile(raw.decode().split('\ndef main439():')[0],str(p),'exec'))
start=swe.julday(724,1,1,0,swe.JUL_CAL);end=swe.julday(820,1,1,0,swe.JUL_CAL)
def roots(sp,lo,hi):
 def f(t):return wrap(modern(t,sp)-modern(t,swe.SUN))
 a=lo;fa=f(a);out=[]
 for b in np.arange(lo+1,hi+1,1):
  fb=f(b)
  if fa*fb<0 and abs(fa-fb)<180:
   l,h=a,b;fl=fa
   for _ in range(35):
    m=(l+h)/2;fm=f(m)
    if fm*fl>0:l=m;fl=fm
    else:h=m
   t=(l+h)/2
   pd=swe.calc_ut(t,sp,flags)[0][2];sd=swe.calc_ut(t,swe.SUN,flags)[0][2]
   out.append((t,int(pd<sd),pd/sd,float(wrap(f(t+.1)-f(t-.1))/.2)))
  a,fa=b,fb
 return out
def candidates(name,mode):
 R,d,rs,m,k,p=PARS[name];R=F(R,100);d=F(d,100);prog=make_prog(rs,d);P=R/U;out=[];up=None
 for n in range(N0-3,N0+102):
  Dn=n*S//U;limit=(n+1)*S//U-Dn;O=(n*d%(C*U))/U;first=((R-Dn*U%R)/U)%P
  x=first-P/2 if first>=P/2 else first;typ=1 if first>=P/2 else 0
  while x<limit:
   t=jd0+Dn-D0+float(x);c=prog(x-O)*F(m,760*k)
   fac=1 if mode=='single' or name=='Mercury' else 2
   if mode=='mean':q=t
   elif mode=='prop' and typ==1:
    if up is None:x+=P/2;typ=1-typ;continue
    q=up+float(P/2)
   else:
    tc=t+float(fac*c);q=tc+sol(tc)
    if typ==0:up=q
   out.append((q,typ));x+=P/2;typ=1-typ
 return out
def ind(t,name):
 d=[F(float(j)-jdK)+offsetI for j in t];s=angleI(d,RI['Sun']);body=angleI(d,RI[name]);ap=angleI(d,apsI[name],1000*BI);m,u=(s,body) if name=='Mercury' else (body,s)
 return four(m,u,ap,*paramsI[name])/60+np.array([float(ayana(x-offsetI)) for x in d])
def mae(a):return float(np.mean(np.abs(a)))
def main440():
 out={}
 # Reference roots independently enumerated before matching; padding for boundary matches.
 mr=roots(swe.MERCURY,start-100,end+100);mt=np.array([r[0] for r in mr]);mm={};matched={}
 for mode in ('mean','ind','single','prop'):
  cand=candidates('Mercury',mode);z=[];used=set()
  for i,(t,typ) in enumerate(cand):
   j=int(np.argmin(abs(mt-t)))
   if not start<=mt[j]<end:continue
   if abs(mt[j]-t)>25:continue
   assert j not in used;used.add(j);z.append((j,i,t,typ))
  matched[mode]=z
 common=set.intersection(*(set(x[0] for x in v) for v in matched.values()));target={i for i,r in enumerate(mr) if start<=r[0]<end}
 assert np.allclose([t for t,k in candidates('Mercury','ind')],[t for t,k,x in ev['Mercury']])
 for mode,z in matched.items():
  rows=[]
  for j,i,t,typ in z:
   if j not in common:continue
   rt,ct,dist,vel=mr[j];a=wrap(sun(t)-modern(t,swe.MERCURY));se=wrap(sun(t)-modern(t,swe.SUN));e=wrap(modern(t,swe.MERCURY)-modern(t,swe.SUN));rows.append((typ,ct,t-rt,a,se,e))
  a=np.array(rows);mm[mode]={str(k):[len(v),int(sum(v[:,1]==0)),int(sum(v[:,1]==1)),mae(v[:,2]),float(v[:,2].mean()),mae(v[:,3]),mae(v[:,4]),mae(v[:,5])] for k,v in [('all',a),(0,a[a[:,0]==0]),(1,a[a[:,0]==1])]}
 out['mercury_match']=dict(target=len(target),common=len(common),by_mode={k:len(v) for k,v in matched.items()},stats=mm,classification_sign_agree=sum((r[1]==1)==(r[3]<0) for j,r in enumerate(mr) if j in common))
 # Discontinuity of endpoint and actual overlapping reset, event-level not weighted by days.
 seam=[]
 for j,i,t,typ in matched['ind']:
  if j not in common or i>=len(ev['Mercury'])-1:continue
  st,typ,x=ev['Mercury'][i];nt=ev['Mercury'][i+1][0];D,V=segments('Mercury',water,typ,x,'special');ds=dm if typ==0 else [-a for a in dm[::-1]];total=float(sum(D));finish=st+total
  ep=sun(st)+float(sum(V))*360/float(C);endjump=wrap(sun(nt)-ep);gap=nt-finish
  # subtract solar drift between stage end and next event; this does not fill the gap.
  closure=wrap(sun(finish)-ep)
  ov=np.nan
  if gap<=0:
   ov=wrap(sun(nt)-(sun(st)+calc_at(cum(D,V,ds),np.array([min(nt-st,np.nextafter(total,0))]))[0]*360/float(C)))
  seam.append([typ,gap,endjump,closure,ov])
 a=np.array(seam);out['mercury_seam']={str(k):[len(v),int(sum(v[:,1]>0)),int(sum(v[:,1]<=0)),mae(v[:,1]),mae(v[:,2]),mae(v[:,3]),mae(v[np.isfinite(v[:,4]),4])] for k,v in [('all',a),(0,a[a[:,0]==0]),(1,a[a[:,0]==1])]}
 # Mars: consecutive ancient events and consecutive independent roots; no stretch fitting.
 rr=roots(swe.MARS,start-1000,end+1000);rt=np.array([r[0] for r in rr]);phase=np.arange(100)/100;records=[];bins=[];used=set()
 for (st,D,V),(nt,_,_) in zip(EV['Mars'],EV['Mars'][1:]):
  if st<start or nt>=end:continue
  j=int(np.argmin(abs(rt-st)));k=int(np.argmin(abs(rt-nt)))
  assert k==j+1 and j not in used and abs(rt[j]-st)<25 and abs(rt[k]-nt)<25;used.add(j)
  tc=st+phase*(nt-st);tm=rt[j]+phase*(rt[k]-rt[j]);u=tc-st;B=np.r_[0,np.cumsum(D)];A0=np.r_[0,np.cumsum(V)];valid=u<B[-1]
  tc,tm,u,ph=tc[valid],tm[valid],u[valid],phase[valid];ix=np.searchsorted(B,u,side='right')-1
  ca=(A0[ix]+(u-B[ix])*V[ix]/D[ix])*360/float(C)
  trc=np.array([modern(t,swe.MARS) for t in tc]);trm=np.array([modern(t,swe.MARS) for t in tm]);m0=modern(st,swe.MARS);r0=modern(rt[j],swe.MARS)
  # same-time arc, aligned phase arc, Indian arc at real cycle times (not fitted Indian epoch), absolute same-time.
  ia=ind(tm,'Mars');ic=ind(tc,'Mars');
  er=np.column_stack([wrap(ca-(trc-m0)),wrap(ca-(trm-r0)),wrap((ia-ia[0])-(trm-r0)),wrap(sun(st)+ca-trc),wrap(ic-trc),wrap(ia-trm)])
  records.append(er);bins.extend(zip(ph,er));
 a=np.concatenate(records);out['mars_phase']=dict(cycles=len(records),n=len(a),mae=np.abs(a).mean(0).tolist(),bins=[dict(phase=f'{i/10:.1f}-{(i+1)/10:.1f}',n=len(v),mae=np.abs(v).mean(0).tolist()) for i in range(10) if len(v:=np.array([e for ph,e in bins if min(9,int(ph*10+1e-8))==i]))])
 print(json.dumps(out,indent=2));Path(__file__).with_name('p440_result.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main440()
