"""Mercury diagnostic: independent time shift and anchor substitution, fixed same-date intersection."""
from pathlib import Path
import hashlib,json
p=Path(__file__).with_name('历推P440_定合事件与归一相位_实跑_chatgpt.py')
raw=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='f997ae761875aa970412387d3d4b9b02bc924507'
exec(compile(raw.decode().split('\ndef main440():')[0],str(p),'exec'))
def main():
 rr=roots(swe.MERCURY,start-100,end+100);rt=np.array([r[0] for r in rr]);es=ev['Mercury'];out=[];used=set();n_base=0
 for i,((st,typ,x),(nt,_,_)) in enumerate(zip(es,es[1:])):
  j=int(np.argmin(abs(rt-st)));k=int(np.argmin(abs(rt-nt)))
  if not start<=rt[j]<end:continue
  assert k==j+1 and j not in used and abs(rt[j]-st)<25 and abs(rt[k]-nt)<25;used.add(j)
  r0,r1=rt[j],rt[k];D,V=segments('Mercury',water,typ,x,'special');ds=dm if typ==0 else [-a for a in dm[::-1]];model=cum(D,V,ds);dur=float(sum(D))
  ids=np.arange(math.ceil(max(start,st)-jd0),math.ceil(min(end,nt,st+dur)-jd0));ts=jd0+ids;ts=ts[(ts>st)&(ts<nt)&(ts<st+dur)];n_base+=len(ts)
  ts=ts[(ts>=r0)&(ts<r1)&(ts<r0+dur)]
  if len(ts)==0:continue
  arc0=calc_at(model,ts-st)*360/float(C);arc1=calc_at(model,ts-r0)*360/float(C);truth=np.array([modern(t,swe.MERCURY) for t in ts]);a0=sun(st);a_same=modern(st,swe.MERCURY);a_shift=modern(r0,swe.MERCURY)
  # Four controls: baseline, anchor-only, time-only keeping old anchor, joint.
  er=wrap(np.column_stack([a0+arc0,a_same+arc0,a0+arc1,a_shift+arc1])-truth[:,None]);out.append((typ,er))
 result={'events':len(used),'baseline_eligible_days':n_base,'stats':{str(k):[len(a),*np.abs(a).mean(0).tolist()] for k,a in [('all',np.concatenate([e for t,e in out])),(0,np.concatenate([e for t,e in out if t==0])),(1,np.concatenate([e for t,e in out if t==1]))]}}
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
