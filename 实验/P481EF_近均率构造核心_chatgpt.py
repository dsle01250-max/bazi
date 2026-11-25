# P481E/F common construction; run after frozen B2 prefix.
def prep(b,kind):
    x=b['x']; m=b['mu']; start=np.floor(t[ci]*760+.5).astype(np.int64)[:,None]+np.c_[np.zeros(len(ci),dtype=np.int64),np.cumsum(x,axis=1)[:,:-1]]
    w0=np.minimum(x,760-(start%760 if kind=='civil' else np.zeros_like(x)))
    rem=x-w0; wn=np.where(rem>0,(rem-1)%760+1,w0)
    s0=np.divide(w0,x,out=np.zeros_like(m),where=x>0); sn=np.divide(wn,x,out=np.zeros_like(m),where=x>0)
    sign=np.where(m<0,-1,1)
    return np.abs(m),sign,q*sign,s0,sn,(x==0)|(m==0)|(q==0)|(rem==0),w0,wn
def project(lo,hi,m,sign,dire,s0,sn,fixed,C,rev=False):
    if rev: s0,sn,dire=sn,s0,-dire
    l=np.maximum(np.where(sign<0,-hi,lo),0); h=np.minimum(np.where(sign<0,-lo,hi),C)
    ok=(l<=h+1e-10)&(m<=C+1e-10)
    hp=np.minimum(h,m); ln=np.maximum(l,m)
    with np.errstate(divide='ignore',invalid='ignore'):
        a=np.where(dire>0,np.maximum(m,(m-s0*hp)/(1-s0)),np.maximum(0,(m-(1-sn)*h)/sn))
        b=np.where(dire>0,np.minimum(C,(m-(1-sn)*l)/sn),np.minimum(m,(m-s0*ln)/(1-s0)))
    ok &= np.where(fixed,(m>=l-1e-10)&(m<=h+1e-10),np.where(dire>0,l<=hp+1e-10,ln<=h+1e-10)&(a<=b+1e-10))
    a=np.where(fixed,m,a);b=np.where(fixed,m,b)
    mid=(a+b)/2; bad=a>b;a=np.where(bad,mid,a);b=np.where(bad,mid,b)
    return np.where(sign<0,-b,a),np.where(sign<0,-a,b),ok
def construct(b,kind,C,rule='near'):
    pr=prep(b,kind); n=len(ci); lo=np.full(n,-C);hi=np.full(n,C); valid=b['valid'].copy(); F=[(lo,hi)]
    for j in range(6):
        lo,hi,ok=project(lo,hi,*[p[:,j] for p in pr[:6]],C)
        valid &= ok; lo=np.where(valid,lo,0);hi=np.where(valid,hi,0);F.append((lo,hi))
    ix=np.flatnonzero(valid)
    w0,wn=pr[-2:]; x=b['x']; vv=b['y']; mu=b['mu']
    a=np.zeros_like(mu); z=np.zeros_like(mu)
    def choose(lo,hi,target):return np.clip(target,lo,hi) if rule=='near' else (lo+hi)/2
    y=choose(F[-1][0][ix],F[-1][1][ix],mu[ix,-1])
    for j in reversed(range(6)):
        l,h,ok=project(y,y,*[p[ix,j] for p in pr[:6]],C,True)
        l=np.maximum(l,F[j][0][ix]);h=np.minimum(h,F[j][1][ix])
        assert (l<=h+1e-7).all() and ok.all()
        v=choose(l,np.maximum(l,h),mu[ix,j]);a[ix,j]=v;z[ix,j]=y;y=v
    single=x==w0
    inner=np.where(single,0,x-w0-wn)
    mid=np.divide(vv-w0*a-wn*z,inner,out=np.zeros_like(mu),where=inner>0)
    arc=np.where(single,w0*a,w0*a+inner*mid+wn*z)
    assert np.max(abs(arc[valid]-vv[valid]))/760<1e-7
    assert np.max(abs(a[valid,1:]-z[valid,:-1]))<1e-7
    assert np.max(abs(np.stack([a[valid],z[valid],mid[valid]])))<=C+1e-7
    for e1,e2,mk in [(a,mid,inner>0),(mid,z,inner>0),(a,z,(inner==0)&~single)]:
        assert np.min(np.where(mk[valid],(e2-e1)[valid]*np.sign(q[valid]),0))>-1e-7
    return dict(valid=valid,a=a,z=z,mid=mid,w0=w0,wn=wn,inner=inner)
