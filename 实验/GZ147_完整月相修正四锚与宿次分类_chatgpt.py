# GZ147: full phase roots and fixed-boundary projection.
# Reuses GZ146 table interpolation and GZ144 conditional lunar/solar models.
from pathlib import Path
import runpy
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("GZ146_逐朔朔望锚点独立弦根与原表出差_chatgpt.py"))).items() if not k.startswith("__")})
# Yuan shi 54 yellow-path widths. Fixed GZ129 reference, not epoch-varying historical sky.
W=np.array([12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75])
assert abs(W.sum()-C)<1e-10
z0=270-(W[:6].sum()+9.221738727895513)*scale
cum=np.r_[0,np.cumsum(W)]
B=cum[:-1]*scale
pidx=[11,14,16,18,21,23,25,27,2,5,7,9]
poff=[12.6491,1.7363,3.7456,6.8805,8.3494,3.8680,15.2606,10.0797,1.1452,3.0115,2.7685,2.0638]
PB=np.sort((cum[pidx]+poff)*scale)
def mansion(x):return np.searchsorted(B,(x-z0)%360,side='right')-1
def palace(x):return (np.searchsorted(PB,(x-z0)%360,side='right')-1)%12
def run147(N,R,U):
    mid=N*(Y-math.floor(N/100)*.0001);start=mid-(mid+R)%S
    ss=lambda x:(x-mid+solar(x-mid))*scale
    ts0=lambda i:start+i*S/4
    def d1(i):
        t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)
    ia=np.arange(-8,65); aa=np.array([d1(i) for i in ia])
    ids=ia[(aa>=mid)&(aa<mid+Y)]
    true=np.array([brentq(lambda x:wrap(moon(x)-sun(x)-90*i),ts0(i)-.9,ts0(i)+.9) for i in ids])
    xref=[]
    for i,t,tb in zip(ia[:-1],aa[:-1],aa[1:]):
        if not mid<=t<mid+Y:continue
        d,db=day(t),day(tb);n=round(db-d)
        xref.extend(d+l+frac(d+l,mid,i%4<2) for l in range(1,n))
    actual=np.array([moon(x) for x in xref]);out={}
    for model in ["none","india","modern","ptolemy"]:
        def newroot(i):
            t=ts0(i);tt=d1(i)
            F=lambda x:(x-t)*360/S-(solar(x-mid)+lunar(x+U))*scale
            return brentq(lambda x:F(x)-F(tt)+correction(x,start,U,model),t-.9,t+.9)
        ca=np.array([newroot(i) for i in ia])
        shape=lambda x:(M*x-lunar(x+U))*scale+correction(x,start,U,model)
        for mode,step in [("syzygy",2),("newmoon",4),("all",1),("corrected_all",1),("corrected_syzygy",2),("corrected_newmoon",4)]:
            sel=ia%step==0; inds=ia[sel];times=(ca if mode.startswith("corrected") else aa)[sel]
            anchors=np.array([ss(x)+90*i for i,x in zip(inds,times)])
            offsets=anchors-np.array([shape(x) for x in times])
            def L(x):return shape(x)+np.interp(x,times,offsets)
            roots=np.array([brentq(lambda x:L(x)-ss(x)-90*i,ts0(i)-.9,ts0(i)+.9) for i in ids])
            pred=np.array([270+L(x) for x in xref])
            out[(mode,model)]=(roots,wrap(pred-actual),mansion(pred)==mansion(actual),palace(pred)==palace(actual),np.floor(pred%360/30)==np.floor(actual%360/30))
    return (N,R,ids,true,actual,out)
def agg(res):
    out={}
    ids=np.concatenate([r[2] for r in res]);true=np.concatenate([r[3] for r in res])
    for k in res[0][-1]:
        roots=np.concatenate([r[-1][k][0] for r in res]);e=(roots-true)*1440
        err,ms,ps,zs=[np.concatenate([r[-1][k][i] for r in res]) for i in range(1,5)]
        out['/'.join(k)]={'n':len(err),'n_events':len(e),'rmse':float(np.sqrt(np.mean(err**2))),'phase_mae': [float(np.mean(abs(e[ids%4==i]))) for i in range(4)],'phase_n':[int(sum(ids%4==i)) for i in range(4)],'date_match':[int(sum(np.floor(roots[ids%4==i]+.06)==np.floor(true[ids%4==i]+.06))) for i in range(4)],'mansion_match':int(ms.sum()),'palace_match':int(ps.sum()),'tropical_sign_match':int(zs.sum())}
    return out
if __name__=="__main__":
    Ns=[0,19,313,166,319,95,241,47,287]
    res=[run147(N,R,U) for N in Ns for R,U in [(20.185,13.1904),(20.205,13.0205)]]
    results={'all':agg(res),'prior':agg(res[:14]),'new':agg(res[14:])}
    assert results['all']['all/none']['n']==5720
    assert results['all']['all/none']['n_events']==896
    print(json.dumps(results,indent=2))
