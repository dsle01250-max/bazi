"""P433: standalone calculation wrapper over frozen P432. All modern inputs score only."""
import runpy
from pathlib import Path
from itertools import combinations
import json
import numpy as np
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P432_古印度摆动岁差与绝对黄经_chatgpt.py"))).items() if not k.startswith("__")})
def polar(l,b,e):
    l,b,e=np.deg2rad([l,b,e])
    x=np.cos(b)*np.cos(l); y=np.cos(e)*np.cos(b)*np.sin(l)-np.sin(e)*np.sin(b); z=np.sin(e)*np.cos(b)*np.sin(l)+np.cos(e)*np.sin(b)
    a=np.arctan2(y,x); d=np.arcsin(z); p=np.arctan2(np.sin(a),np.cos(a)*np.cos(e))
    d0=np.arcsin(np.sin(e)*np.sin(p))
    return np.rad2deg(p)%360,np.rad2deg(d-d0)
def inverse(p,v,e):
    p,v,e=np.deg2rad([p,v,e])
    a=np.arctan2(np.cos(e)*np.sin(p),np.cos(p)); d=np.arcsin(np.sin(e)*np.sin(p))+v
    x=np.cos(d)*np.cos(a); y=np.cos(d)*np.sin(a); z=np.sin(d)
    return np.rad2deg(np.arctan2(y*np.cos(e)+z*np.sin(e),x))%360,np.rad2deg(np.arcsin(z*np.cos(e)-y*np.sin(e)))
def stats(err,pe):
    c=err.mean(1);cen=err-c[:,None]
    assert np.max(np.abs(err))<90
    assert np.allclose(np.mean(err**2),np.mean(c*c)+np.mean(cen**2))
    assert np.allclose(np.mean(pe**2),2.5*np.mean(cen**2))
    return dict(n=len(err),abs_mae=np.abs(err).mean(0).tolist(),pair_mae=np.abs(pe).mean(0).tolist(),pair_rmse=np.sqrt(np.mean(pe**2,0)).tolist(),common_mse=np.mean(c*c),centered_mse=np.mean(cen**2),absolute_mse=np.mean(err**2),pair_mse=np.mean(pe**2),common_mean=np.mean(c))
def main():
    out={};pairs=list(combinations(range(5),2));old=[];new=[];maxinv=0
    for lo,hi in wins+[(820,839)]:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        d=[F(j-jdK)+offset for j in grid];sun=angle(d,R["Sun"]);ay=np.array([float(ayana(x-offset)) for x in d]);pred=[];truth=[]
        for p,(mp,sp,I,inner,planet) in params.items():
            body=angle(d,R[p]);ap=angle(d,aps[p],1000*B);m,u=(sun,body) if inner else (body,sun)
            pred.append(four(m,u,ap,mp,sp)[3]/60)
            truth.append([swe.calc_ut(j,planet,swe.FLG_MOSEPH|swe.FLG_NONUT)[0][0] for j in grid])
        pred=np.array(pred).T;truth=np.array(truth).T;err=wrap(pred+ay[:,None]-truth)
        pe=np.stack([wrap((pred[:,i]-pred[:,j])-(truth[:,i]-truth[:,j])) for i,j in pairs],1)
        pe2=np.stack([wrap((pred[:,i]+ay-pred[:,j]-ay)-(truth[:,i]-truth[:,j])) for i,j in pairs],1)
        maxinv=max(maxinv,np.max(np.abs(wrap(pe-pe2))));out[str(lo)]=stats(err,pe)
        (old if lo<820 else new).append((err,pe))
    for label,rows in [("old",old),("new",new)]:
        out[label]=stats(np.concatenate([x[0] for x in rows]),np.concatenate([x[1] for x in rows]))
    stars=[]
    for year in [499,560,724,820]:
        j=jdK+float(F(B,1200)) if year==499 else swe.julday(year,3,21,0,swe.JUL_CAL)
        e=swe.calc_ut(j,swe.ECL_NUT,swe.FLG_MOSEPH)[0][1];rr=[]
        for name,p0,v0 in [("Spica",180,-2),("Revati",359+50/60,0)]:
            pos=swe.fixstar2_ut(name,j,swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_TRUEPOS)[0];p,v=polar(*pos[:2],e);l2,b2=inverse(p,v,e)
            assert abs(wrap(l2-pos[0]))<1e-10 and abs(b2-pos[1])<1e-10
            rr.append(dict(name=name,lon=pos[0],lat=pos[1],polar_lon=p,polar_lat=v,offset=wrap(p-p0)))
        stars.append(dict(year=year,jd=j,eps=e,stars=rr,gap=wrap(rr[1]["offset"]-rr[0]["offset"])))
    print(json.dumps(dict(version=swe.version,jdK=jdK,pairs=[(list(params)[i],list(params)[j]) for i,j in pairs],windows=out,max_invariance=maxinv,stars=stars,ancient_inverse=[inverse(180,-2,24),inverse(359+50/60,0,24)]),indent=2))
if __name__=="__main__":main()
