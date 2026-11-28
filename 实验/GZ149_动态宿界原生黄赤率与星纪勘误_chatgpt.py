# GZ149: standalone reconstruction of the executed Python core.
# Original GZ148 script retained for audit; do not use its uncorrected PB.
from pathlib import Path
import runpy
import numpy as np, math, json
from scipy.optimize import brentq
g=runpy.run_path(str(Path(__file__).with_name("GZ148_宿界岁差与黄纬赤道边界风险_chatgpt.py")))
C,Y,scale=g['C'],g['Y'],g['scale']
Q=C/4; D=121.75; rad=D/2; G=56.0268
W=g['W']; R=np.array([12.10,9.20,16.30,5.60,6.50,19.10,10.40,25.20,7.20,11.35,8.9575,15.40,17.10,8.60,16.60,11.80,15.60,11.30,17.40,.05,11.10,33.30,2.20,13.30,6.30,17.25,18.75,17.30])
assert abs(R.sum()-C)<1e-10 and abs(W.sum()-C)<1e-10
wrap=g['wrap'];ra=g['ra']
r0=(R[:10].sum()+6+315.1075)%C
Rbound=np.r_[0,np.cumsum(R)[:-1]]
def red(b):
    x=brentq(lambda x:D*D*b*b-(D**3-D*D*x+(2*D*b-x*x)*x)*x,0,rad) if b else 0
    leg=(rad-x)*G/rad; hc=b-x*x/D; chord=math.hypot(hc,leg)
    return hc*rad/chord+(rad-leg*rad/chord)**2/D
yy=np.r_[np.arange(92),Q]; rr=np.r_[[red(b) for b in range(92)],Q]
def four(x,xp,fp):
    xx=np.asarray(x)%C;k=np.floor(xx/Q);u=xx-k*Q
    return k*Q+np.where(k%2==0,np.interp(u,xp,fp),Q-np.interp(Q-u,xp,fp))
def hmap(a):return four(a,rr,yy)
def proj(a):return (270+hmap(a)*scale)%360
HB0=proj(Rbound-r0)
PC=np.r_[0,np.cumsum(W)]
Wbound=(270-(PC[6]+9.221738727895513)*scale+PC[:-1]*scale)%360
pidx=[11,14,16,18,21,23,25,27,2,5,7,9]
poff=np.array([12.6491,1.7363,3.7456,6.8805,8.3494,3.8680,15.2606,10.0797,1.1452,3.0115,3.7685,2.0638])
bad=poff.copy();bad[10]=2.7685
P0=(PC[pidx[0]]+poff[0]-(PC[6]+9.221738727895513))%C
PR=(r0+four(P0,yy,rr)+np.arange(12)*C/12)%C
HP0=proj(PR-r0)
PB0=(270+(PC[pidx]+poff-(PC[6]+9.221738727895513))*scale)%360
PBbad=(270+(PC[pidx]+bad-(PC[6]+9.221738727895513))*scale)%360
def cls(x,b):
    b=np.asarray(b)
    if b.ndim==1:b=np.broadcast_to(b,(len(x),len(b)))
    return g['cls'](x,b)
def stats(z):return dict(rmse=float(np.sqrt(np.mean(z*z))),max=float(np.max(abs(z))))
def lon_from_ra(a,e):
    a,e=np.radians(a),np.radians(e)
    return np.degrees(np.arctan2(np.sin(a)/np.cos(e),np.cos(a)))%360
def evalgroup(group):
    n=np.concatenate([np.full(len(r[1]),r[0]) for r in group])
    xs=np.concatenate([r[1] for r in group]);eps=np.concatenate([r[3] for r in group]);lon,lat=np.concatenate([r[2] for r in group]).T
    pred=np.concatenate([r[4]['corrected_all_india'] for r in group])
    beta=np.concatenate([r[5] for r in group]);mid=n*(Y-np.floor(n/100)*.0001);ds=n*C-mid
    out={}
    for kind,b,rb,oldb in [('mansion',HB0,Rbound,Wbound),('palace',HP0,PR,PB0)]:
        dynamic=proj(rb[None,:]-r0+ds[:,None]);uniform=(b[None,:]+ds[:,None]*scale)%360
        modern=(oldb[None,:]+xs[:,None]/Y*50.29/3600)%360
        nativeRA=(270+(rb[None,:]-r0+ds[:,None])*scale)%360
        sphere=lon_from_ra(nativeRA,eps[:,None]);ct=cls(lon,dynamic)
        invh=lambda l:(270+four((l-270)/scale,yy,rr)*scale)%360
        physicalRA=ra(lon,lat,eps);betaRA=ra(pred,beta,eps)
        models={"dynamic":dynamic,"uniform_same_shift":uniform,"previous_modern":modern,"spherical":sphere}
        alt=proj(rb[None,:]-r0+ds[:,None]+(n*np.floor(n/100)*.0001)[:,None])
        out[kind]={"boundary_difference":{k:stats(wrap(bd-dynamic)) for k,bd in models.items()},
            "truth_label_change_vs_dynamic":{k:int(sum(cls(lon,bd)!=ct)) for k,bd in models.items()},
            "lunar_match":{k:int(sum(cls(pred,bd)==cls(lon,bd))) for k,bd in models.items()},
            "consistent_ancient_transform_mismatch":int(sum(cls(invh(lon),nativeRA)!=ct)),
            "native_RA_zero_beta_vs_ancient":int(sum(cls(ra(lon,0,eps),nativeRA)!=ct)),
            "native_RA_true_beta_vs_ancient":int(sum(cls(physicalRA,nativeRA)!=ct)),
            "native_RA_pred_match":int(sum(cls(betaRA,nativeRA)==cls(physicalRA,nativeRA))),
            "century_sensitivity":stats(wrap(alt-dynamic)),"century_label_change":int(sum(cls(lon,alt)!=ct))}
    return dict(n=len(xs),annual_shift_deg=[float(min(ds)*scale),float(max(ds)*scale)],results=out)
def window(N,Rp,U,E):
    r=g['run148'](N,Rp,U,E)
    xs=r[1];ph=2*np.pi*(xs+E)/27.212224
    beta=-np.degrees(np.arcsin(np.sin(np.radians(5.145))*np.sin(ph-np.radians([g['lunar'](t+U)*scale for t in xs]))))
    return (*r[:5],beta)
def baseline(group):
    act=np.concatenate([r[2] for r in group])
    return {"n":len(act),"longitude_rmse":{k:stats(wrap(np.concatenate([r[4][k] for r in group])-act[:,0])) for k in group[0][4]},"beta_rmse":stats(np.concatenate([r[5] for r in group])-act[:,1])}
def audit(group):
    xs=np.concatenate([r[1] for r in group]);lon=np.concatenate([r[2][:,0] for r in group]);out={}
    for name in group[0][4]:
        pred=np.concatenate([r[4][name] for r in group]);row={}
        for kind,sh in [('fixed',np.zeros(len(xs))),('modern',xs/Y*50.29/3600),('historical',xs/Y*.015*scale)]:
            before=PBbad[None,:]+sh[:,None];after=PB0[None,:]+sh[:,None]
            row[kind]=[int(sum(cls(pred,before)==cls(lon,before))),int(sum(cls(pred,after)==cls(lon,after)))]
        out[name]=row
    return out
if __name__=='__main__':
    Ns=[0,19,313,166,319,95,241,47,287,62,222]
    res=[window(N,Rp,U,E) for N in Ns for Rp,U,E in [(20.185,13.1904,26.018786),(20.205,13.0205,26.0388)]]
    assert sum(len(r[1]) for r in res[:18])==5720
    assert sum(len(r[1]) for r in res[18:])==1266
    print(json.dumps({'base_mansion_width_rmse_old_deg':stats(wrap(np.roll(HB0,-1)-HB0-W*scale)/scale)['rmse'],'base_palace_bad':stats(wrap(HP0[1:]-PBbad[1:])),'base_palace_corrected':stats(wrap(HP0[1:]-PB0[1:])),'baseline_old':baseline(res[:18]),'baseline_new':baseline(res[18:]),'old':evalgroup(res[:18]),'new':evalgroup(res[18:]),'all':evalgroup(res),'GZ148_audit':audit(res[:18])},indent=2))
