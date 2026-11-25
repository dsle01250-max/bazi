#!/usr/bin/env python3
"""P479B2: independent Python port of frozen P479B1 model.
Run with numpy and pyswisseph 2.10.03. Prints branch and group data as JSON.
The notebook core was executed; this combined CLI has not independently run.
No modern observations enter predictions.
"""
import numpy as np, itertools, swisseph as swe, json, hashlib
U,S,N=3040,1110343,96961740
Y=S/U; epoch=1985484.1973611112; frac=(N*S%U)/U
A=np.array([0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0])/U
knots=np.arange(25)*Y/24+A
def sol(t): return np.interp((np.asarray(t)-frac)%Y,knots,A)
def sun(t): return (270+360*(((np.asarray(t)-frac)%Y)-sol(t))/Y)%360
def jdate(y):
    yy=y+4799
    return 1+(153*10+2)//5+365*yy+yy//4-32083-.5-epoch
R,d=35227972,13678
rs=np.array([643,585,501,391,255,93]); dh=np.array([16+715/760,12,9,6,3,11]); vh=np.array([33+715/760,17,9,4,0,-6])
K=np.array([286/287,286/287,495/194,496/195,497/196,498/197,500/198,498/198,497/196,496/195,493/194,286/287,286/287])
qh=np.array([22,-50,0,-76,0,-31])
P=R/(100*U); T=(S+d/100)/U; Q=T/4; L=T/24; c=2*rs[1]-rs[0]-rs[2]
B=np.r_[0,(rs[:4]+rs[1:5])/2+c/4,0.,0.]
B[0]=2*rs[0]-B[1]; B[5]=2*rs[4]-B[4]; B[6]=2*rs[5]-B[5]; cs=np.r_[0,np.cumsum(rs)]
def G(x):
    x=np.asarray(x)%T; i=np.floor(x/Q).astype(int); z=x-i*Q; z=np.where(i%2,Q-z,z); j=np.minimum(5,np.floor(z/L).astype(int)); u=(z-j*L)/L
    return (cs[j]+B[j]*u+(B[j+1]-B[j])*u*u/2)*np.where(i<2,1,-1)
ev=[]; D0=N*S//U
for n in range(N-3,N+123):
    dn=n*S//U; lim=(n+1)*S//U-dn; O=(n*d%111037975)/(100*U); first=(-dn*100*U)%R/(100*U); ty=int(first>=P/2); x=first-ty*P/2
    while x<lim:
        p=dn-D0+x; xx=x-O; cor=G(xx)*K[0]/760; t=p+cor+sol(p+cor)
        D=dh[::-1].copy() if ty else dh.copy(); V=vh[::-1].copy() if ty else vh.copy(); nom=D.copy(); bd=np.r_[0,np.cumsum(D)]
        bb=-G(xx+t-p+bd)*K[ty*6:ty*6+7]/760
        delta=np.diff(bb); D+=delta; V+=np.where(V!=0,delta,0)
        f,s,l=(4,1,2) if ty else (1,4,3)
        D[f]=nom[f]; ev.append((float(t),D,V,ty,f,s,l))
        x+=P/2; ty=1-ty
t=np.array([e[0] for e in ev]); D=np.array([e[1] for e in ev]); V=np.array([e[2] for e in ev]); ty=np.array([e[3] for e in ev]); f=np.array([e[4] for e in ev]); s=np.array([e[5] for e in ev]); l=np.array([e[6] for e in ev]); r=np.where(ty,0,5); ids=np.arange(len(t))
nomD=np.where(ty[:,None],dh[::-1],dh); nomV=np.where(ty[:,None],vh[::-1],vh)
assert len(t)==795 and abs(t[20:265:2].sum()-877980.2355657466)<1e-6
assert abs((t[20:265:2]*np.arange(20,265,2)).sum()-160610791.30382645)<1e-3
assert abs(t[626:751:2].sum()-2442743.3178013833)<1e-6
sd=np.zeros_like(D); sv=np.zeros_like(D); od=np.zeros_like(D); ov=np.zeros_like(D)
for i in range(1,len(t)):
    j=i-1; sg=-1 if ty[i] else 1
    a=sg*(sol(t[i])-sol(t[i]+D[i,:f[i]].sum()))
    b=sg*(sol(t[j]+D[j,:f[j]].sum())-sol(t[j]+D[j,:5].sum()))
    sv[i,0]+=a;sd[j,5]+=a;sd[i,f[i]]+=a;sd[j,f[j]]-=b;sv[j,5]-=b;sv[i,f[i]]-=b;ov[i,0]+=a;od[j,5]+=a
def stage(order,solar,sg,hard):
    x=D.copy(); y=V.copy()
    for op in order:
        if op=="S":
            x+=od if solar=="oldSparse" else sd; y+=ov if solar=="oldSparse" else sv
        if op=="R": y[ids,f]+=sg*2*(y[ids,r]-nomV[ids,r])
        if op=="T":
            x[ids,s]+=y[ids,f]-nomV[ids,f]; spill=np.maximum(-x[ids,s],0); x[ids,s]+=spill; x[ids,l]-=spill
        if op=="L": y[ids,l]+=x[ids,s]-nomD[ids,s]
    if hard: x[ids,f]=nomD[ids,f]
    return np.floor(x*760+.5).astype(np.int64),np.floor(y*760+.5).astype(np.int64)
modes=['raw','F','R','P']
cases=[(lo,mode,i) for lo,hi in [(724,762),(820,839)] for mode in modes for i in range(len(t)-1) if t[i]<jdate(hi+1) and t[i+1]>jdate(lo)]
ci=np.array([i for _,_,i in cases]); cm=np.array([modes.index(m) for _,m,_ in cases]); cr=np.arange(len(ci)); cstay=s[ci]; cret=r[ci]
def allocate(x,mode):
    b=np.c_[np.zeros(len(x),dtype=np.int64),np.cumsum(x,axis=1)]; total=b[:,-1]; whole=total//760*760
    if mode==0:return x.copy()
    if mode==1:z=np.diff(b//760,axis=1)*760
    if mode==2:z=np.diff(-((-(b-total[:,None]))//760),axis=1)*760
    if mode==3:
        z=x//760*760
        for i in range(0,6,2):
            target=(b[:,i+2]//760-b[:,i]//760)*760
            need=(target-z[:,i:i+2].sum(axis=1))//760
            choice=np.argsort(-(x[:,i:i+2]%760),axis=1,kind='stable')
            for h in range(2):
                rows=np.where(need>h)[0];z[rows,i+choice[rows,h]]+=760
    z[:,-1]+=total-whole
    return z
q=np.where(ty[ci,None],-qh[::-1],qh)
def calc_bounds(x,y):
    mu=np.divide(y,x,out=np.zeros_like(y,dtype=float),where=x!=0)
    lo=np.full((len(x),7),-np.inf); hi=np.full((len(x),7),np.inf)
    for j in range(6):
        m=mu[:,j]; k=q[:,j]; flat=(m==0)|(k==0)
        for z in [j,j+1]:
            lo[:,z]=np.maximum(lo[:,z],np.where(flat,m,np.where(m>0,0,-np.inf)))
            hi[:,z]=np.minimum(hi[:,z],np.where(flat,m,np.where(m<0,0,np.inf)))
        hi[:,j]=np.minimum(hi[:,j],np.where(~flat&(k>0),m-1e-9,np.inf))
        lo[:,j+1]=np.maximum(lo[:,j+1],np.where(~flat&(k>0),m+1e-9,-np.inf))
        lo[:,j]=np.maximum(lo[:,j],np.where(~flat&(k<0),m+1e-9,-np.inf))
        hi[:,j+1]=np.minimum(hi[:,j+1],np.where(~flat&(k<0),m-1e-9,np.inf))
    return mu,lo,hi,~(lo>hi+1e-10).any(axis=1)
def make_rows(order,solar,sg,hard):
    X,Y=stage(order,solar,sg,hard); x0=X[ci]; y=Y[ci]; x=x0.copy()
    staymask=np.arange(6)[None,:]==cstay[:,None]; retmask=np.arange(6)[None,:]==cret[:,None]
    wrong=np.where(staymask,y!=0,np.where(retmask,y>=0,y<=0)).any(axis=1)
    for m in range(4):
        ix=cm==m;x[ix]=allocate(x0[ix],m)
    valid=~(wrong|((x0<0)|((x0==0)&~staymask)).any(axis=1)|((x<0)|((x==0)&~staymask)).any(axis=1)|((x0[cr,cstay]==0)&(x[cr,cstay]!=0))|(x.sum(axis=1)!=x0.sum(axis=1)))
    old=~(wrong|(x0<=0).any(axis=1)|(x<=0).any(axis=1)|(x.sum(axis=1)!=x0.sum(axis=1)))
    mu,lo,hi,cont=calc_bounds(x,y)
    return dict(x=x,y=y,valid=valid,old=old,mu=mu,lo=lo,hi=hi,cont=cont&valid)
base=make_rows("L","oldSparse",-1,False)
labels=[]; br=[]
for so,sg,hard,order in itertools.product(["oldSparse","newDual"],[-1,1],[False,True],itertools.permutations("SLRT")):
    order=''.join(order);labels.append('/'.join([so,str(sg),"finalFixed" if hard else "stageOnly",order]));br.append(make_rows(order,so,sg,hard))
oldcommon=base['old']&np.logical_and.reduce([b['old'] for b in br]);newcommon=base['valid']&np.logical_and.reduce([b['valid'] for b in br])
assert (len(cases),base['valid'].sum(),base['cont'].sum(),oldcommon.sum(),newcommon.sum())==(1492,1492,1346,598,1492)
assert (min(b['cont'].sum() for b in br),max(b['cont'].sum() for b in br))==(484,1284)
C=4441519/12160; factor=360/C
def wrap(x):return (x+180)%360-180
gt=np.concatenate([np.arange(jdate(lo),jdate(hi+1),5.) for lo,hi in [(724,762),(820,839)]])
gw=np.concatenate([np.full(len(np.arange(jdate(lo),jdate(hi+1),5.)),lo) for lo,hi in [(724,762),(820,839)]])
gi=np.searchsorted(t,gt,side='right')-1
flags=swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED
obs=np.array([swe.calc_ut(float(x+epoch),swe.MERCURY,flags)[0] for x in gt])
def H(u): return u*u*(3-2*u)
def J(u): return u**3-.5*u**4
lookup={(lo,m,i):j for j,(lo,m,i) in enumerate(cases)}
gridcase=np.array([[lookup[(int(w),m,int(i))] for w,i in zip(gw,gi)] for m in modes])
def predict(b,m,smooth=False):
    ix=gridcase[m]; D=b['x'][ix]/760; V=b['y'][ix]/760; dur=gt-t[gi]; ends=np.cumsum(D,axis=1)
    cov=b['valid'][ix]&(dur>=0)&(dur<ends[:,-1])
    jj=(dur[:,None]>=ends).sum(axis=1).clip(0,5); kk=np.arange(len(gt)); starts=np.c_[np.zeros(len(gt)),ends[:,:-1]]
    prefix=np.c_[np.zeros(len(gt)),np.cumsum(V,axis=1)[:,:-1]]
    d=D[kk,jj]; mu=b['mu'][ix,jj]; u=np.divide(dur-starts[kk,jj],d,out=np.zeros(len(gt)),where=d>0).clip(0,1)
    speed=mu.copy(); arc=d*u*mu
    if smooth:
        low=np.maximum(b['lo'][ix],-16); high=np.minimum(b['hi'][ix],16)
        feasible=b['cont'][ix]&(low<=high+1e-10).all(axis=1)
        end=(low+high)/2; aa=end[kk,jj]; bb=end[kk,jj+1]
        moving=np.abs(bb-aa)>1e-12
        rr=np.divide(mu-aa,bb-aa,out=np.full(len(gt),.5),where=moving)
        good=(~moving)|((rr>0)&(rr<1))
        dd=np.minimum(rr,1-rr); qq=np.divide(rr-dd/2,1-dd,out=np.full(len(gt),.5),where=(1-dd)!=0)
        w=np.minimum(qq,1-qq); ll=1-qq-w/2
        x=np.divide(u-ll,w,out=np.zeros(len(gt)),where=w>0)
        v=np.clip(x,0,1)
        g=dd*H(u)+(1-dd)*H(v)
        integ=dd*J(u)+(1-dd)*(w*J(v)+np.maximum(u-ll-w,0))
        speed=np.where(moving,aa+(bb-aa)*g,mu)
        arc=np.where(moving,d*(aa*u+(bb-aa)*integ),arc)
        cov &= feasible&good
    return np.array([wrap(sun(t[gi])+factor*(prefix[kk,jj]+arc)-obs[:,0]),factor*speed-obs[:,3]]),cov
def met(err,mask):
    z=err[:,mask]
    if not z.shape[1]:return np.full(8,np.nan)
    eids=gi[mask]+(ty[gi[mask]]==0)
    _,grp=np.unique(eids,return_inverse=True); counts=np.bincount(grp)
    evmae=np.array([np.mean(np.bincount(grp,weights=np.abs(v))/counts) for v in z])
    return np.r_[np.mean(abs(z),axis=1),np.sqrt(np.mean(z*z,axis=1)),np.max(abs(z),axis=1),evmae]
allmodels=[base]+br
eidsall=gi+(ty[gi]==0)
in186=((gw==724)&(eidsall>=20)&(eidsall<=264))|((gw==820)&(eidsall>=626)&(eidsall<=750))
out=[]
for m in range(4):
    p=[predict(b,m) for b in allmodels]; ps=[predict(b,m,True) for b in allmodels]
    common=np.logical_and.reduce([c for _,c in p])
    smoothcommon=common&np.logical_and.reduce([c for _,c in ps])
    assert not smoothcommon.any()
    for w in [724,820]:
        assert int((common&(gw==w)).sum())=={724:2637,820:1350}[w]
        for name,mask in [('new',common&(gw==w)),('old',common&(gw==w)&oldcommon[gridcase[m]]),('B1matched',common&(gw==w)&in186)]:
            bm=met(p[0][0],mask); a=np.array([met(e,mask) for e,_ in p[1:]])
            assert not (a[:,1]<bm[1]).any()
            pairs=[]
            for (e,c),(se,sc1) in zip(p[1:],ps[1:]):
                sm=mask&ps[0][1]&sc1
                pairs.append([int(sm.sum()),*met(ps[0][0],sm),*met(se,sm),*met(e,sm)])
            out.append(dict(mode=modes[m],win=w,mask=name,n=int(mask.sum()),event_groups=int(len(np.unique(eidsall[mask]))),base=bm.tolist(),branches=a.tolist(),smooth_pairs=pairs))
def digest(a): return hashlib.sha256(np.asarray(a,dtype='<f8').tobytes()).hexdigest()
print(json.dumps(dict(swiss=swe.version,grid_hash=digest(gt+epoch),obs_hash=digest(obs[:,[0,3]]),labels=labels,metric_fields=['lon_mae','speed_mae','lon_rmse','speed_rmse','lon_max','speed_max','lon_event_mae','speed_event_mae'],smooth_pair_fields='n, 8 metrics smooth L, 8 metrics smooth branch, 8 metrics flat same branch',groups=out),allow_nan=False))
