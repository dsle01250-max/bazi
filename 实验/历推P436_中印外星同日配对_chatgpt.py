"""P436 paired outer planets; frozen P425/P412 and P435."""
import runpy,json
from pathlib import Path
from bisect import bisect_right
from fractions import Fraction as F
import numpy as np,swisseph as swe
base=Path(__file__).parent
CN=runpy.run_path(str(base/"历推P425_外星见伏宿度与爻象纬符号_chatgpt.py"))
IN=runpy.run_path(str(base/"历推P435_太阳慢差与日星相对黄经_chatgpt.py"))
def wrap(x):return (x+180)%360-180
def china(k,grid):
    ev=CN["EV"][k];ts=[x[0] for x in ev];out=np.full(len(grid),np.nan)
    for i,t in enumerate(grid):
        z=bisect_right(ts,t)-1
        if z<0:continue
        st,D,V,*_=ev[z];B=np.r_[0,np.cumsum(D)];ar=np.r_[0,np.cumsum(V)]
        u=t-st
        if u>=B[-1]:continue
        j=np.searchsorted(B,u,side="right")-1
        out[i]=(CN["sun"](st)+(ar[j]+(u-B[j])*V[j]/D[j])*360/float(CN["C"]))%360
    return out
def main():
    wins=[(724,762),(763,779),(780,799),(800,819)]
    out=[];solar=[];arrays={};flags=swe.FLG_MOSEPH|swe.FLG_NONUT
    for lo,hi in wins:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        d=[F(j-IN["jdK"])+IN["offset"] for j in grid]
        s=IN["angle"](d,IN["R"]["Sun"]);a=IN["angle"](d,IN["aps"]["Sun"],1000*IN["B"])
        Strue=(s+IN["eq"](s,a,(14,13+2/3),"m"))/60
        ay=np.array([float(IN["ayana"](x-IN["offset"])) for x in d])
        st=np.array([swe.calc_ut(j,swe.SUN,flags)[0][0] for j in grid]);cs=np.array([CN["sun"](t) for t in grid])
        solar.append([lo,len(grid),float(np.mean(abs(wrap(cs-st)))),float(np.mean(abs(wrap(Strue+ay-st))))])
        assert np.array_equal(np.isfinite(china("J raw",grid)),np.isfinite(china("J candidate",grid)))
        for k in CN["params"]:
            p="Jupiter" if k.startswith("J ") else k
            mp,sp,inner,spid=IN["params"][p];assert not inner
            body=IN["angle"](d,IN["R"][p]);ap=IN["angle"](d,IN["aps"][p],1000*IN["B"])
            L=IN["four"](body,s,ap,mp,sp)/60
            pt=np.array([swe.calc_ut(t,spid,flags)[0][0] for t in grid]);cl=china(k,grid);mask=np.isfinite(cl)
            e=np.stack([wrap(cl-pt),wrap(L+ay-pt),wrap((cl-cs)-(pt-st)),wrap((L-Strue)-(pt-st))],axis=1)[mask]
            arrays[lo,k]=e
            out.append([lo,k,len(grid),int(mask.sum()),int((~mask).sum()),*np.mean(abs(e),axis=0).tolist(),int(sum(abs(e[:,0])<abs(e[:,1]))),int(sum(abs(e[:,2])<abs(e[:,3])))])
    totals={}
    for k in CN["params"]:
        e=np.concatenate([arrays[lo,k] for lo,hi in wins])
        totals[k]=[len(e),*np.mean(abs(e),axis=0).tolist(),*np.sum(abs(e[:,[0,2]])<abs(e[:,[1,3]]),axis=0).tolist()]
    e=np.concatenate([arrays[lo,k] for lo,hi in wins for k in ["J raw","Mars","Saturn"]])
    totals["all_raw"]=[len(e),*np.mean(abs(e),axis=0).tolist(),*np.sum(abs(e[:,[0,2]])<abs(e[:,[1,3]]),axis=0).tolist()]
    print(json.dumps(dict(swiss=swe.version,jd0=CN["jd0"],jdK=IN["jdK"],C=float(CN["C"]),rows=out,totals=totals,solar=solar),indent=2))
if __name__=="__main__":main()
