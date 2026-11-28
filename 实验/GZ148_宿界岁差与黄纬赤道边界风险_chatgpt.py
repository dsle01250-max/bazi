# GZ148. Core was run separately in Python; this saved standalone entry awaits rerun.
# Fixed/moving boundary and right ascension controls; not historical white-path reconstruction.
from pathlib import Path
import runpy
from scipy.optimize import brentq
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("GZ144_离散迟疾分数积分与黄道独立窗口_chatgpt.py"))).items() if not k.startswith("__")})
base=2188925.56-116.5/360
W=np.array([12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75])
assert abs(W.sum()-C)<1e-10
z0=270-(W[:6].sum()+9.221738727895513)*scale
cum=np.r_[0,np.cumsum(W)]
B=z0+cum[:-1]*scale
pidx=[11,14,16,18,21,23,25,27,2,5,7,9]
poff=[12.6491,1.7363,3.7456,6.8805,8.3494,3.8680,15.2606,10.0797,1.1452,3.0115,2.7685,2.0638]
PB=z0+(cum[pidx]+poff)*scale
def correction(x,start,U,amp):
    D=2*math.pi*(x-start)/S; A=2*math.pi*(x+U)/T
    return amp*math.sin(D)*math.cos(D-A)
def run148(N,R,U,E):
    mid=N*(Y-math.floor(N/100)*.0001);start=mid-(mid+R)%S
    ss=lambda x:(x-mid+solar(x-mid))*scale
    ts0=lambda i:start+i*S/4
    def d1(i):
        t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)
    ia=np.arange(-8,65); aa=np.array([d1(i) for i in ia]);xref=[]
    for i,t,tb in zip(ia[:-1],aa[:-1],aa[1:]):
        if not mid<=t<mid+Y:continue
        d,db=day(t),day(tb);n=round(db-d)
        xref.extend(d+l+frac(d+l,mid,i%4<2) for l in range(1,n))
    actual=np.array([swe.calc_ut(base+x,swe.MOON,swe.FLG_MOSEPH)[0][:2] for x in xref])
    eps=np.array([swe.calc_ut(base+x,swe.ECL_NUT,0)[0][0] for x in xref]);out={}
    for name,amp,step,corrected in [('old',0,1,False),('syzygy_india',2+29/60,2,False),('corrected_all_india',2+29/60,1,True),('corrected_all_modern',2.548,1,True)]:
        sel=ia%step==0; inds=ia[sel]
        def newroot(i):
            t=ts0(i);tt=d1(i)
            F=lambda x:(x-t)*360/S-(solar(x-mid)+lunar(x+U))*scale
            return brentq(lambda x:F(x)-F(tt)+correction(x,start,U,amp),t-.9,t+.9)
        times=np.array([newroot(i) for i in inds]) if corrected else aa[sel]
        shape=lambda x:(M*x-lunar(x+U))*scale+correction(x,start,U,amp)
        offsets=np.array([ss(x)+90*i-shape(x) for i,x in zip(inds,times)])
        out[name]=np.array([270+shape(x)+np.interp(x,times,offsets) for x in xref])%360
    return N,np.array(xref),actual,eps,out,U,E
def ra(lon,lat,eps):
    l,b,e=np.radians(lon),np.radians(lat),np.radians(eps)
    return np.degrees(np.arctan2(np.sin(l)*np.cos(e)-np.tan(b)*np.sin(e),np.cos(l)))%360
def cls(x,b):
    a=(x-b[:,0])%360;bb=np.sort((b-b[:,0,None])%360,axis=1)
    return np.sum(bb<=a[:,None],axis=1)-1
def evaluate(res):
    ts=np.concatenate([r[1] for r in res]);actual=np.concatenate([r[2] for r in res]);eps=np.concatenate([r[3] for r in res])
    lon,lat=actual.T;shift=ts/Y*50.29/3600
    rt=ra(lon,lat,eps);rz=ra(lon,0,eps);data={}
    for name in res[0][4]:
        h=np.concatenate([r[4][name] for r in res]);e=wrap(h-lon)
        row=dict(n=len(e),rmse=float(np.sqrt(np.mean(e**2))),max_error=float(np.max(abs(e))),match={},changes={},bins={})
        for kind,b in [('mansion',B),('palace',PB)]:
            fixed=np.broadcast_to(b,(len(ts),len(b)));moving=fixed+shift[:,None];hist=fixed+(ts/Y*.015*scale)[:,None]
            eq=ra(moving,0,eps[:,None]);cf,cm,ct=cls(lon,fixed),cls(lon,moving),cls(rt,eq);pm=cls(h,moving)
            row['match'].update({kind+'_fixed':int(sum(cls(h,fixed)==cf)),kind+'_moving':int(sum(pm==cm)),kind+'_historical_rate':int(sum(cls(h,hist)==cls(lon,hist))),kind+'_ra_beta0':int(sum(cls(ra(h,0,eps),eq)==ct)),kind+'_ra_truebeta':int(sum(cls(ra(h,lat,eps),eq)==ct))})
            row['changes'].update({kind+'_latitude':int(sum(cls(rz,eq)!=ct)),kind+'_epoch':int(sum(cf!=cm)),kind+'_rate_choice':int(sum(cm!=cls(lon,hist))),kind+'_consistent_project':int(sum(cls(rz,eq)!=cm))})
            dist=np.min(abs(wrap(lon[:,None]-moving)),axis=1);edges=[0,.25,.5,1,2,np.inf]
            row['bins'][kind]=[[int(sum(m)),int(sum((pm!=cm)&m))] for lo,hi in zip(edges[:-1],edges[1:]) if (m:=(dist>=lo)&(dist<hi)).size]
            row['changes'][kind+'_bound_violation']=int(sum((abs(e)<dist)&(pm!=cm)))
        row['lat_ra_shift_rmse']=float(np.sqrt(np.mean(wrap(rt-rz)**2)));row['lat_ra_shift_max']=float(max(abs(wrap(rt-rz))))
        row['epoch_shift_range']=[float(min(shift)),float(max(shift))];data[name]=row
    E=np.concatenate([np.full(len(r[1]),r[6]) for r in res]);U=np.concatenate([np.full(len(r[1]),r[5]) for r in res])
    ph=2*np.pi*(ts+E)/27.212224
    betas={'zero':np.zeros(len(ts)),'mean_node':-5.145*np.sin(ph),'node_lunar':-np.degrees(np.arcsin(np.sin(np.radians(5.145))*np.sin(ph-np.radians([lunar(t+u)*scale for t,u in zip(ts,U)])))),'true':lat}
    pred=np.concatenate([r[4]['corrected_all_india'] for r in res]);rows={}
    for name,bt in betas.items():
        rp=ra(pred,bt,eps);row={'beta_rmse':float(np.sqrt(np.mean((bt-lat)**2))),'beta_max':float(max(abs(bt-lat))),'ra_rmse':float(np.sqrt(np.mean(wrap(rp-rt)**2)))}
        for kind,b in [('mansion',B),('palace',PB)]:
            eq=ra(b[None,:]+shift[:,None],0,eps[:,None]);row[kind+'_match']=int(sum(cls(rp,eq)==cls(rt,eq)))
        rows[name]=row
    return {'longitude':data,'latitude':rows}
if __name__=='__main__':
    res=[run148(N,R,U,E) for N in [0,19,313,166,319,95,241,47,287] for R,U,E in [(20.185,13.1904,26.018786),(20.205,13.0205,26.0388)]]
    assert sum(len(r[1]) for r in res)==5720
    results=evaluate(res)
    assert abs(results['longitude']['old']['rmse']-1.363840904306307)<1e-10
    print(json.dumps(results,indent=2))
