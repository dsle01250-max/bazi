"""P441: fixed stage boundaries, arithmetic progression controls, identifiability witness."""
from pathlib import Path
import hashlib,json
p=Path(__file__).with_name('历推P440_定合事件与归一相位_实跑_chatgpt.py')
raw=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='f997ae761875aa970412387d3d4b9b02bc924507'
exec(compile(raw.decode().split('\ndef main440():')[0],str(p),'exec'))
# Signed daily displacement increment, ancient degrees/day^2. Reverse motion uses negative displacement.
acc=[-F(7,5*760),-F(4,9*760),-F(4,760),F(0),-F(5,6*760),F(5,6*760),F(0),F(4,760),F(4,9*760),F(7,5*760)]
def H(x):
 n=np.floor(x);return n*(n-1)/2+(x-n)*n

def main441():
 rr=roots(swe.MARS,start-1000,end+1000);rt=np.array([r[0] for r in rr]);stages=[];station=[];scores=[];cycle_count=0;missing=0;used=set();literal=[]
 for (st,D,V),(nt,_,_) in zip(EV['Mars'],EV['Mars'][1:]):
  if st<start or nt>=end:continue
  j=int(np.argmin(abs(rt-st)));k=int(np.argmin(abs(rt-nt)))
  assert k==j+1 and j not in used and abs(rt[j]-st)<25 and abs(rt[k]-nt)<25;used.add(j);cycle_count+=1
  r0,r1=rt[j],rt[k];B=np.r_[0,np.cumsum(D)];A0=np.r_[0,np.cumsum(V)];scale=(r1-r0)/(nt-st)
  # Independent modern stationary points: true geocentric longitude instantaneous speed.
  def vel(t):return swe.calc_ut(float(t),swe.MARS,flags|swe.FLG_SPEED)[0][3]
  z=np.arange(r0,r1,1);z=np.r_[z,r1];vv=np.array([vel(t) for t in z]);roots_v=[]
  for a,b,va,vb in zip(z,z[1:],vv,vv[1:]):
   if va*vb<0:
    l,h=a,b
    for _ in range(30):
     m=(l+h)/2
     if vel(m)*va>0:l=m
     else:h=m
    roots_v.append((l+h)/2)
  assert len(roots_v)==2
  for q,bidx in enumerate((3,6)):
   # ancient zero-net-arc stay interval begins at B[bidx], ends B[bidx+1]
   a,b=r0+B[bidx]*scale,r0+B[bidx+1]*scale;root=roots_v[q];station.append([q,a-root,b-root,(a+b)/2-root,int(a<=root<=b)])
  for i in range(10):
   if B[i+1]>nt-st:missing+=1;continue
   t=np.array([st+B[i],st+B[i+1]]);t2=r0+B[i:i+2]*scale
   # Integrate unwrapped differences on a <=5-day mesh, including both endpoints.
   def net(t,model):
    mesh=np.linspace(t[0],t[1],int(np.ceil((t[1]-t[0])/5))+1);a=model(mesh);d=wrap(np.diff(a));assert np.max(abs(d))<30
    return float(d.sum())
   mod=lambda ts:np.array([modern(v,swe.MARS) for v in ts]);india=lambda ts:ind(ts,'Mars')
   ca=V[i]*360/float(C);sa=net(t,mod);pa=net(t2,mod);ia=net(t2,india);it=net(t,india)
   stages.append([i,D[i],D[i]*scale,ca,sa,pa,ia,it,ca/D[i],sa/D[i],pa/(D[i]*scale),ia/(D[i]*scale)])
   # Compare interpolants on fixed 19 interior fractions; exact endpoints held by centered formulas.
   u=D[i]*np.arange(1,20)/20;tc=st+B[i]+u;truth=np.array([modern(v,swe.MARS) for v in tc]);m0=modern(st,swe.MARS);ref=wrap(truth-m0);a0=A0[i];rate=float(acc[i]);rate2=rate*(D[i]-1)/D[i]
   shapes=[V[i]*u/D[i],V[i]*u/D[i]+rate*(H(u)-u*H(D[i])/D[i]),V[i]*u/D[i]+rate2*(H(u)-u*H(D[i])/D[i])]
   err=np.array([wrap((a0+arc)*360/float(C)-ref) for arc in shapes]).T;scores.extend([[i,*row] for row in err]);
   # literal mixed reading: start from nominal half difference, then use scaled step. End closure error is diagnostic only.
   v0=V[i]/D[i]-rate*(D[i]-1)/2
   literal.append([i,(D[i]*v0+rate2*H(D[i])-V[i])*360/float(C)])
 a=np.array(stages);s=np.array(scores);z=np.array(station);l=np.array(literal)
 out={'cycles':cycle_count,'full_stages':len(a),'excluded_stages':missing,'interior_n':len(s),'stage':[],'stations':[]}
 for i in range(10):
  v=a[a[:,0]==i];w=s[s[:,0]==i];q=l[l[:,0]==i];out['stage'].append([i+1,len(v),*v[:,1:8].mean(0).tolist(),*np.abs(v[:,3,None]-v[:,4:8]).mean(0).tolist(),*np.abs(v[:,8,None]-v[:,9:12]).mean(0).tolist(),*np.abs(w[:,1:]).mean(0).tolist(),mae(q[:,1])])
 for i in range(2):
  v=z[z[:,0]==i];out['stations'].append([i,len(v),int(v[:,4].sum()),float(v[:,1].mean()),float(v[:,2].mean()),mae(v[:,3])])
 out['all']={'stage_arc_mae':np.abs(a[:,3,None]-a[:,4:8]).mean(0).tolist(),'speed_mae':np.abs(a[:,8,None]-a[:,9:12]).mean(0).tolist(),'shape_mae':np.abs(s[:,1:]).mean(0).tolist(),'literal_endpoint_mae':mae(l[:,1]),'literal_endpoint_max':float(np.max(abs(l[:,1])))}
 # exact rational null perturbation in cumulative angle; all integer day increments preserved.
 def bump(x):return 64*x**3*(1-x)**3
 def der(x):return 192*x*x*(1-x)**2*(1-2*x)
 def second(x):return 384*x*(1-x)*(1-5*x+5*x*x)
 assert all(f(F(0))==f(F(1))==0 for f in [bump,der,second]);assert bump(F(1,2))==1
 # 30 discrete days, arithmetic day increments, arbitrary same smooth intraday perturbation.
 base=lambda t: F(1)*t+F(1,100)*t*(t-1)/2
 pert=lambda t:base(t)+F(1,100)*bump(t-t//1)
 assert all(pert(F(i))==base(F(i)) for i in range(31))
 assert all(pert(F(i+1))-pert(F(i))==1+F(i,100) for i in range(30))
 out['witness']={'days':30,'arc':str(base(F(30))),'integer_positions_equal':31,'daily_steps_equal':30,'midday_difference_deg':str(pert(F(15,2))-base(F(15,2))),'endpoint_C2':True}
 print(json.dumps(out,indent=2))
if __name__=='__main__':main441()
