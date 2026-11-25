"""P424: output-layer diagnostic on frozen P423 corrected inner-planet stages.
Outer planets: threshold boundary tests only. Modern Moshier used solely to score.
Latitude phase assignment is a conditional candidate, not the historical algorithm."""
from pathlib import Path
from collections import Counter,defaultdict
from bisect import bisect_right
import runpy
g=runpy.run_path(str(Path(__file__).with_name("历推P423_跨段夜半配余尾差与六虚_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
thresholds={"Jupiter":14,"Venus":11,"Mars":17,"Saturn":17,"Mercury":17}
def checks():
    ww=width.copy();ww[3]+=C-sum(ww)
    bf=[F(0)]
    for a in ww:bf.append(bf[-1]+a)
    for i in range(28):
        for eps in [F(-1,12160),F(0),F(1,12160)]:
            z=(bf[i]+eps)%C;k=bisect_right(bf,z)-1;loc=z-bf[k]
            assert k==((i-1)%28 if eps<0 else i)
            assert 0<=loc<ww[k]
            for scale in (1,10):
                disp=F(math.floor(loc*scale),scale)
                assert 0<=loc-disp<F(1,scale)
    for p,th in thresholds.items():
        for sign in [-1,1]:
            for e,expect in [(F(th-1),"hidden"),(F(th)-F(1,760),"band"),(F(th),"visible")]:
                u=abs(sign*e)
                assert ("hidden" if u<=th-1 else "visible" if u>=th else "band")==expect
    return ww,np.r_[0,np.cumsum([float(a) for a in ww])]
def main():
    ww,bb=checks();result=defaultdict(Counter)
    for lo,hi in [(724,762),(763,779),(780,799),(800,819)]:
        start=swe.julday(lo,1,1,0,swe.JUL_CAL);end=swe.julday(hi+1,1,1,0,swe.JUL_CAL)
        last=start+5*math.floor((end-start-1e-8)/5)
        for p,half,ds,tag in TABLES:
            ev=extended(p,"ind");T=float((S+F(PARS[p][1],100))/U);th=thresholds[p]
            for (t,typ,xx),(nt,_,_) in zip(ev,ev[1:]):
                if nt<=start or t>last:continue
                D,V,_=segments(p,half,typ,xx,"leave" if p=="Venus" else "special")
                d=ds if typ==0 else [-a for a in ds[::-1]]
                raw=base if p=="Venus" else water
                raw=raw if typ==0 else raw[::-1]
                L=np.array([float(v[0]) for v in raw]);l0=np.r_[0,np.cumsum(L)]
                B=np.r_[0,np.cumsum([float(a) for a in D])]
                h=1-F(t-jd0)%1
                zs=np.arange(float(h),min(float(sum(D)),nt-t),1)
                zs=zs[(t+zs>=start)&(t+zs<end)]
                if not len(zs):continue
                k=np.searchsorted(B,zs,side="right")-1
                pred=(sun(t)+calc_at(cum(D,V,d),zs)*360/float(C))%360
                days=t+zs;solar=np.array([sun(x) for x in days])
                now=np.array([swe.calc_ut(x,PARS[p][-1],swe.FLG_MOSEPH)[0][:2] for x in days])
                true_sun=np.array([swe.calc_ut(x,swe.SUN,swe.FLG_MOSEPH)[0][0] for x in days])
                elong=((pred-solar+180)%360-180)*float(C)/360
                realelong=((now[:,0]-true_sun+180)%360-180)*float(C)/360
                hidden=np.abs(elong)<=th-1;visible=np.abs(elong)>=th;band=~(hidden|visible)
                fustage=(k==0)|(k==len(D)-1)
                clear=~band&((np.abs(realelong)<=th-1)|(np.abs(realelong)>=th))
                expected=1 if typ==0 else -1
                xstage=(float(xx)+l0[k])%T
                initial=xstage<T/2
                remaining=T/2-xstage%(T/2)
                cutoff=remaining*np.array(D,dtype=float)[k]/L[k]
                flip=(zs-B[k])>cutoff
                sgn=np.where(initial,1,-1)*expected
                lat=np.where(flip,-sgn,sgn);true_lat=np.sign(now[:,1])
                c=result[lo,p,tag]
                c.update(n=len(zs),hidden=int(hidden.sum()),band=int(band.sum()),visible=int(visible.sum()),stage_fu=int(fustage.sum()),stage_visible=int((fustage&visible).sum()),stage_hidden=int((~fustage&hidden).sum()),clear=int(clear.sum()),agree=int((clear&(visible==(np.abs(realelong)>=th))).sum()),side_bad=int((visible&(elong*expected<0)).sum()),flip=int(flip.sum()),lat_ok=int((lat==true_lat).sum()),lat_base=int((sgn==true_lat).sum()))
                z=((pred-270)*float(C)/360+8.573381990)%float(C)
                idx=np.searchsorted(bb,z,side="right")-1;local=z-bb[idx]
                assert np.all((local>=0)&(local<np.array(ww,dtype=float)[idx]))
                c["display_loss_max"]=max(c["display_loss_max"],float(np.max(local-np.floor(local))))
    for key,c in result.items():print(key,dict(c))
    print("total samples",sum(c["n"] for c in result.values()))
if __name__=="__main__":main()
