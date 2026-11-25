# P481F: actual notebook core. CLI wrapper not independently run.
# python this.py frozen_B2.py P481EF_近均率构造核心_chatgpt.py
import sys, hashlib
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=="0c522b4cb8257e5728b62ff787e3608e7085f428"
exec(raw.decode().split("\nout=[]\n",1)[0])
exec(Path(sys.argv[2]).read_text())
def obs_lon(x):
    return np.array([swe.calc_ut(float(v+epoch),swe.MERCURY,flags)[0][0] for v in x])
obs_day=wrap(obs_lon(gt+.5)-obs_lon(gt-.5))
anchor_day=(gt-.5>=t[gi])&(gt+.5<t[gi+1])
def arc_at(b,m,offset,curve=None):
    ix=gridcase[m]; X=b['x'][ix]; V=b['y'][ix]/760
    dur=(gt+offset-t[gi])*760; ends=np.cumsum(X,axis=1)
    cov=b['valid'][ix]&(dur>=0)&(dur<=ends[:,-1])
    j=(dur[:,None]>=ends).sum(axis=1).clip(0,5); k=np.arange(len(gt))
    starts=np.c_[np.zeros(len(gt)),ends[:,:-1]]
    pref=np.c_[np.zeros(len(gt)),np.cumsum(V,axis=1)[:,:-1]]
    h=np.clip(dur-starts[k,j],0,X[k,j]); mu=b['mu'][ix,j]
    arc=h*mu/760; speed=mu
    if curve is not None:
        cov &= curve['valid'][ix]
        w=curve['w0'][ix,j]; inner=curve['inner'][ix,j]; a=curve['a'][ix,j]; z=curve['z'][ix,j]; mid=curve['mid'][ix,j]
        arc=(np.minimum(h,w)*a+np.minimum(np.maximum(h-w,0),inner)*mid+np.maximum(h-w-inner,0)*z)/760
        speed=np.where(h<w,a,np.where(h<w+inner,mid,z))
    return factor*(pref[k,j]+arc),cov,speed*factor
def integ_pred(b,m,curve=None):
    a,c,_=arc_at(b,m,-.5,curve); d,e,_=arc_at(b,m,.5,curve)
    mid,pc,v=arc_at(b,m,0,curve)
    pc &= gt-t[gi] < b['x'][gridcase[m]].sum(axis=1)/760
    return np.array([wrap(sun(t[gi])+mid-obs[:,0]),d-a-obs_day,v-obs[:,3]]),c&e&pc&anchor_day
flat_day=[[integ_pred(b,m) for b in allmodels] for m in range(4)]
def evalF(kind,C):
    curves=[construct(b,kind,C) for b in allmodels]; out=[]
    for m in range(4):
        pp=flat_day[m]; p=[integ_pred(b,m,c) for b,c in zip(allmodels,curves)]
        co=np.logical_and.reduce([c for _,c in pp])
        for w in [724,820]:
            own=co&(gw==w)&in186&p[0][1]
            def metric(e,s): return np.mean(abs(e[:,s]),axis=1) if s.any() else np.full(3,np.nan)
            rows=[]
            for j in range(1,193):
                sm=own&p[j][1]
                rows.append([int(sm.sum()),*metric(p[0][0],sm),*metric(p[j][0],sm),*metric(pp[0][0],sm),*metric(pp[j][0],sm)])
            a=np.array(rows); bd=a[:,4:7]; bf=a[:,10:13]; ld=a[:,1:4]
            joint=lambda x,y,k: int(((x[:,0]<y[:,0]-1e-10)&(x[:,k]<y[:,k]-1e-10)).sum())
            out.append(dict(mode=modes[m],win=w,n=int(own.sum()),base_daily=metric(p[0][0],own).tolist(),base_flat=metric(pp[0][0],own).tolist(),pairs=[int(a[:,0].min()),int(a[:,0].max())],wins_integral=int((bd[:,1]<bf[:,1]-1e-10).sum()),joint_integral=joint(bd,bf,1),joint_instant=joint(bd,bf,2),joint_L=joint(bd,ld,1),rows=rows))
    return dict(kind=kind,cap=C,groups=out,counts=[int(curves[0]['valid'].sum()),min(int(c['valid'].sum()) for c in curves[1:]),max(int(c['valid'].sum()) for c in curves[1:])])
Fres=[evalF(k,C) for k in ['phase','civil'] for C in [2.25,2.5]]
def digest(a): return hashlib.sha256(np.asarray(a,dtype='<f8').tobytes()).hexdigest()
print(json.dumps(dict(obsday_hash=digest(obs_day),metric_hash=digest([g['rows'] for v in Fres for g in v['groups']]),results=Fres)))
