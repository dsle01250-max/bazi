"""P432: frozen P429 sidereal longitudes and ancient signed trepidation.
Modern ayanamsha modes are diagnostic references, not a recovered ancient rule.
All coordinates scored against mean-equinox-of-date Moshier (NONUT).
"""
import runpy
from pathlib import Path
import numpy as np
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P429_印度五星黄纬四窗_chatgpt.py"))).items() if not k.startswith("__")})
def ayana(day,cycles=600):
    phase=(360*F(day)*cycles/B)%360
    return -F(3,10)*(phase if phase<=90 else 180-phase if phase<=270 else phase-360)
def wrap(x): return (x+180)%360-180
def get_aya(j,mode):
    swe.set_sid_mode(mode)
    return swe.get_ayanamsa_ut(j)
def run432():
    newwins=wins+[(820,839)]
    res={}; audit={}; shiftstats={}
    assert F(offset*600,B)%1==0
    assert abs(float(ayana(A))*3600-(20*3600+24*60+38.67))<.001
    for lo,hi in newwins:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        d=[F(j-jdK)+offset for j in grid]; sun=angle(d,R["Sun"])
        ay=np.array([float(ayana(x-offset)) for x in d])
        ss=np.array([get_aya(j,swe.SIDM_SURYASIDDHANTA) for j in grid])
        cit=np.array([get_aya(j,swe.SIDM_TRUE_CITRA) for j in grid])
        rev=np.array([get_aya(j,swe.SIDM_TRUE_REVATI) for j in grid])
        shift=np.stack([np.zeros(len(grid)),ay,-ay,ss,cit,rev],1)
        shiftstats[lo]=[len(grid),shift[0].tolist(),shift[-1].tolist()]
        for p,(mp,sp,I,inner,planet) in params.items():
            body=angle(d,R[p]);node=angle(d,nodes[p],1000*B);ap=angle(d,aps[p],1000*B)
            m,u=(sun,body) if inner else (body,sun)
            e3,e4,H,L=four(m,u,ap,mp,sp)
            truth=np.array([swe.calc_ut(j,planet,swe.FLG_MOSEPH|swe.FLG_NONUT)[0][0] for j in grid])
            err=wrap(L[:,None]/60+shift-truth[:,None])
            meanerr=wrap(m[:,None]/60+shift-truth[:,None])
            res[lo,p]=dict(n=len(grid),mae=np.abs(err).mean(0),rmse=np.sqrt((err**2).mean(0)),mean_mae=np.abs(meanerr).mean(0),bias=err.mean(0))
            if lo in [x[0] for x in wins]:
                beta=np.array([swe.calc_ut(j,planet,swe.FLG_MOSEPH)[0][1]*60 for j in grid])
                models=np.stack([I*sinT(body-node)/H,I*sinT(body+e3-node)/H,I*sinT(body-e3-node)/H],axis=1)
                audit[lo,p]=dict(n=len(grid),matches=(np.sign(models)==np.sign(beta[:,None])).sum(0),mae=np.abs(models-beta[:,None]).mean(0),H=[H.min(),H.max()])
    print("Swiss",swe.version,"Kali",jdK,"1860_arcsec",float(ayana(A))*3600)
    print("Kali3600",swe.revjul(jdK+float(F(B,1200)),swe.JUL_CAL))
    print("shifts",shiftstats)
    for p in params:
        aa=[audit[lo,p] for lo,hi in wins]; n=sum(x["n"] for x in aa)
        print("audit",p,np.sum([x["matches"] for x in aa],0),sum(x["mae"]*x["n"] for x in aa)/n,min(x["H"][0] for x in aa),max(x["H"][1] for x in aa))
        for lo,hi in newwins:
            print(lo,p,res[lo,p]["n"],np.round(res[lo,p]["mae"],6))
        for ww in [wins,[(820,839)]]:
            rr=[res[lo,p] for lo,hi in ww];n=sum(x["n"] for x in rr)
            print(p,n,"MAE",np.round(sum(x["mae"]*x["n"] for x in rr)/n,9),"bias",np.round(sum(x["bias"]*x["n"] for x in rr)/n,9))
    for ww in [wins,[(820,839)]]:
        rr=[res[lo,p] for lo,hi in ww for p in params];n=sum(x["n"] for x in rr)
        print("ALL",n,np.round(sum(x["mae"]*x["n"] for x in rr)/n,9))
    return res,audit,shiftstats
if __name__=="__main__":
    run432()
