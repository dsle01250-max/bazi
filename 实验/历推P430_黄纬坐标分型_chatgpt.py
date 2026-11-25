"""P430: reconstruct P429 and transform modern reference only."""
import runpy
from pathlib import Path
import numpy as np
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P429_印度五星黄纬四窗_chatgpt.py"))).items() if not k.startswith("__")})
def coord(l,b,e):
    l,b,e=np.deg2rad([l,b,e])
    x=np.cos(b)*np.cos(l); y=np.cos(e)*np.cos(b)*np.sin(l)-np.sin(e)*np.sin(b)
    z=np.sin(e)*np.cos(b)*np.sin(l)+np.cos(e)*np.sin(b)
    a=np.arctan2(y,x); delta=np.arcsin(z)
    return np.rad2deg(delta-np.arcsin(np.sin(e)*np.sin(l)))*60,np.rad2deg(delta-np.arctan(np.tan(e)*np.sin(a)))*60
def diagnostic():
    out={}
    for lo,hi in wins:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        d=[F(j-jdK)+offset for j in grid]; sun=angle(d,R["Sun"])
        eps=np.array([swe.calc_ut(j,swe.ECL_NUT,swe.FLG_MOSEPH)[0][0] for j in grid])
        for planet,(mp,sp,I,inner,spid) in params.items():
            body=angle(d,R[planet]); node=angle(d,nodes[planet],1000*B); ap=angle(d,aps[planet],1000*B)
            m,u=(sun,body) if inner else (body,sun)
            e3,e4,H,L=four(m,u,ap,mp,sp)
            phase=body+e3-node
            M=np.stack([I*sinT(body-node)/rad,I*sinT(phase)/rad,I*sinT(body-node)/H,I*sinT(phase)/H],axis=1)
            pos=np.array([swe.calc_ut(j,spid,swe.FLG_MOSEPH)[0][:2] for j in grid])
            truth=pos[:,1]*60; D,P=coord(pos[:,0],pos[:,1],eps)
            assert np.all(np.sign(truth)==np.sign(D)) and np.all(np.sign(truth)==np.sign(P))
            before=np.sign(M[:,0])==np.sign(truth); after=np.sign(M[:,3])==np.sign(truth)
            out[lo,planet]=dict(n=len(grid),mae=np.stack([np.abs(M-t[:,None]).mean(0) for t in (truth,D,P)]),gain=int(sum(~before&after)),loss=int(sum(before&~after)),flip=int(sum(np.sign(M[:,0])!=np.sign(M[:,3]))),max_delta=[float(max(abs(D-truth))),float(max(abs(P-truth)))],maxq=float(max(abs(e3))))
    return out
if __name__=="__main__":
    base,tot=run(); print("P429 replay",swe.version,jdK,tot)
    rs=diagnostic()
    for planet in params:
        rows=[rs[lo,planet] for lo,hi in wins]; n=sum(x["n"] for x in rows)
        print(planet,n,sum(x["mae"]*x["n"] for x in rows)/n,np.max([x["max_delta"] for x in rows],0))
        print([(lo,x["gain"],x["loss"],x["flip"]) for (lo,hi),x in zip(wins,rows)])
