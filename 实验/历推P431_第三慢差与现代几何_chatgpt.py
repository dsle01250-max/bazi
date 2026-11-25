"""P431. Ancient parameters from frozen P429. Modern models diagnostic only.
Geometry uses real heliocentric x,y and Earth vector, not a forecast.
Ancient latitude compared against apparent of-date Moshier, geometry against
true geometric J2000, NOT directly comparable sign scores.
"""
import runpy
from pathlib import Path
import numpy as np
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P429_印度五星黄纬四窗_chatgpt.py"))).items() if not k.startswith("__")})
flags=swe.FLG_MOSEPH|swe.FLG_J2000|swe.FLG_NONUT|swe.FLG_TRUEPOS
epoch=swe.julday(723,12,18,0,swe.JUL_CAL)
elements={p:swe.get_orbital_elements(epoch+swe.deltat(epoch),sp,flags|swe.FLG_HELCTR) for p,(*_,sp) in params.items()}
def run431():
    out={}
    for lo,hi in wins:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        d=[F(j-jdK)+offset for j in grid]; sun=angle(d,R["Sun"])
        dt=np.array([j+swe.deltat(j)-(epoch+swe.deltat(epoch)) for j in grid])
        earth=np.array([swe.calc_ut(j,swe.EARTH,flags|swe.FLG_HELCTR|swe.FLG_XYZ)[0][:3] for j in grid])
        for p,(mp,sp,I,inner,planet) in params.items():
            body=angle(d,R[p]); node=angle(d,nodes[p],1000*B); ap=angle(d,aps[p],1000*B)
            m,u=(sun,body) if inner else (body,sun)
            e3,e4,H,L=four(m,u,ap,mp,sp)
            truth=np.array([swe.calc_ut(j,planet,swe.FLG_MOSEPH)[0][1]*60 for j in grid])
            models=np.stack([I*sinT(body-node)/H,I*sinT(body+e3-node)/H,I*sinT(body-e3-node)/H],axis=1)
            matches=(np.sign(models)==np.sign(truth[:,None])).sum(axis=0)
            helio=np.array([swe.calc_ut(j,planet,flags|swe.FLG_HELCTR|swe.FLG_XYZ)[0][:3] for j in grid])
            geo=np.array([swe.calc_ut(j,planet,flags|swe.FLG_XYZ)[0][:3] for j in grid])
            a,e,inc,node0,om,peri,M0,nu0,E0,LM,period,n=elements[p][:12]
            i,omega=np.deg2rad([inc,node0])
            zhat=np.tan(i)*(helio[:,1]*np.cos(omega)-helio[:,0]*np.sin(omega))
            projected=helio.copy(); projected[:,2]=zhat; geo_hat=projected-earth
            geo_lat=np.rad2deg(np.arctan2(geo[:,2],np.hypot(geo[:,0],geo[:,1])))*60
            hat_lat=np.rad2deg(np.arctan2(geo_hat[:,2],np.hypot(geo_hat[:,0],geo_hat[:,1])))*60
            M=np.deg2rad((M0+n*dt)%360); E=M.copy()
            for _ in range(12): E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
            nu=np.arctan2(np.sqrt(1-e*e)*np.sin(E),np.cos(E)-e)
            q=(np.rad2deg(nu-M)+180)%360-180
            g=np.array([swe.calc_ut(j,planet,flags)[0][:2] for j in grid])
            neg=np.sign(np.sin(np.deg2rad(g[:,0]-node0)))
            out[lo,p]=dict(n=len(grid),matches=matches,mae=np.abs(models-truth[:,None]).mean(0),q=q,q3=e3/60,
                geom=[int(sum(np.sign(zhat)==np.sign(helio[:,2]))),int(sum(np.sign(zhat)==np.sign(geo[:,2]))),int(sum(np.sign(geo_hat[:,2])==np.sign(geo[:,2]))),int(sum(np.sign(geo[:,2])==np.sign(truth)))],
                geom_mae=np.mean(np.abs(hat_lat-geo_lat)),closure=np.max(np.abs(geo-(helio-earth))),neg=int(sum(neg==np.sign(g[:,1]))))
    for p in params:
        rs=[out[lo,p] for lo,hi in wins]; n=sum(x["n"] for x in rs)
        q=np.concatenate([x["q"] for x in rs]);q3=np.concatenate([x["q3"] for x in rs])
        print(p,n,"matches",np.sum([x["matches"] for x in rs],0),"mae",sum(x["mae"]*x["n"] for x in rs)/n,
            "geom",np.sum([x["geom"] for x in rs],0),"geom_mae",sum(x["geom_mae"]*x["n"] for x in rs)/n,
            "closure",max(x["closure"] for x in rs),"neg",sum(x["neg"] for x in rs),
            "q3range",q3.min(),q3.max(),"qrange",q.min(),q.max(),"corr",np.corrcoef(q,q3)[0,1],"qMAE",np.mean(np.abs(q-q3)))
        print([(lo,x["matches"].tolist(),x["geom"][2],x["neg"]) for (lo,hi),x in zip(wins,rs)])
    return out
if __name__=="__main__":
    print(swe.version,jdK,epoch)
    print({p:[v[2],v[3]] for p,v in elements.items()})
    run431()
