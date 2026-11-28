# GZ176 independent external scan reproducer, reading exact archived JS predictions.
# Actual kernel run used an independently ported historical model with all 90 window fingerprints matching.
# This archival reader has not been run as a standalone CLI in this turn.
import numpy as np, math, json, swisseph as swe
from pathlib import Path
from scipy.optimize import brentq
from functools import lru_cache
BASE=2188925.56-116.5/360
Y=365.2425; C=365.2575;k=360/C
Ns=[0,19,313,166,319,95,241,47,287,62,222,77,128,203,351]
def wrap(x):return (x+180)%360-180
def mid(N):return N*(3652425-N//100)/1e4
def pos(t,body=swe.MOON,flags=swe.FLG_MOSEPH):return swe.calc_ut(BASE+t,body,flags)[0]
def ra0(t):
    l=np.deg2rad(pos(t)[0]);e=np.deg2rad(pos(t,swe.ECL_NUT)[0])
    return np.rad2deg(np.arctan2(np.sin(l)*np.cos(e),np.cos(l)))%360
funcs={'ancient_ecliptic':lambda t:pos(t)[0],'modern_ra_beta0':ra0,'modern_ra_truebeta':lambda t:pos(t,flags=swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0]}
@lru_cache(None)
def grid(N):
    m=mid(N);ts=np.r_[np.arange(m-1,m+Y+1,.25),m+Y+1]
    lon=np.array([funcs['ancient_ecliptic'](t) for t in ts])
    eps=np.array([pos(t,swe.ECL_NUT)[0] for t in ts])
    zero=np.rad2deg(np.arctan2(np.sin(np.deg2rad(lon))*np.cos(np.deg2rad(eps)),np.cos(np.deg2rad(lon))))%360
    ra=np.array([funcs['modern_ra_truebeta'](t) for t in ts])
    phase=lambda t:wrap(pos(t)[0]-pos(t,swe.SUN)[0])
    ph=[phase(t) for t in ts]
    new=[brentq(phase,a,b,xtol=1e-9) for a,b,x,y in zip(ts[:-1],ts[1:],ph[:-1],ph[1:]) if x<=0<y]
    return ts,dict(zip(funcs,[lon,zero,ra])),new
def roots(N,bs):
    ts,gs,new=grid(N);out={}
    for kind,g in gs.items():
        x=np.array([270+u[2 if kind=='ancient_ecliptic' else 1]*k for u in bs])
        val=np.rad2deg(np.unwrap(np.deg2rad(g)))
        val+=360*round((x[0]-val[0])/360)
        assert abs(x[0]-val[0])<90 and np.all(np.diff(val)>0)
        rr={}
        for u,threshold in zip(bs,x):
            j=np.searchsorted(val,threshold,side='right')-1
            if 0<=j<len(ts)-1:
                z=u[0];assert z not in rr
                rr[z]=brentq(lambda t:wrap(funcs[kind](t)-threshold),ts[j],ts[j+1],xtol=1e-9)
        out[kind]=rr
    return out,new
def stats(a):
    x=np.array(a);return dict(n=len(x),rmse=float(np.sqrt(np.mean(x*x))) if len(x) else None,bias=float(np.mean(x)) if len(x) else None,max=float(np.max(abs(x))) if len(x) else None)
fields=['truth','pred','miss','extra','padmiss','full_months','month_n','month_pred_cross','month_boundary_cross','month_total_cross','month_missing','day_mismatch']
def run():
    path=Path(__file__).parent
    allm={m:json.loads((path/f'GZ176_{m}_全年原JS预测与端点审计_chatgpt.json').read_text(encoding='utf-8'))['annual'] for m in 'EGH'}
    # Fingerprints independently checked against kernel historical port; quantization 1e-5 day.
    for m,expected in zip('EGH',[2906897674,1482179729,1525377849]):
        h=2166136261
        for a in allm[m]:
            for z,t in a['events']:
                for v in [z,math.floor((t-a['mid'])*1e5+.5)]:h=((h^int(v))*16777619)&0xffffffff
        assert h==expected
    rows=[]
    for a0,g,h in zip(*[allm[m] for m in 'EGH']):
        N,Rp,md=a0['N'],a0['Rp'],a0['mid']
        assert a0['bounds']==g['bounds']==h['bounds'] and a0['anchors']==g['anchors']==h['anchors']
        truth,new=roots(N,a0['bounds'])
        for m,a in zip('EGH',[a0,g,h]):
            pm=dict(a['events']);pc={z:t for z,t in pm.items() if md<=t<md+Y};assert len(pm)==len(a['events'])
            am=[t for i,t in a['anchors'] if i%4==0]
            for kind,alltr in truth.items():
                tr={z:t for z,t in alltr.items() if md<=t<md+Y}
                ids=sorted(set(tr)&set(pc))
                e=[(pc[z]-tr[z])*1440 for z in ids]
                inter=[(pc[b]-pc[a]-tr[b]+tr[a])*1440 for a,b in zip(ids,ids[1:]) if b==a+1]
                nm=ne=cp=cb=ct=miss=0
                for lo,hi in zip(new,new[1:]):
                    if lo<md or hi>md+Y:continue
                    alo=min(am,key=lambda t:abs(t-lo));ahi=min(am,key=lambda t:abs(t-hi))
                    assert abs(alo-lo)<1.5 and abs(ahi-hi)<1.5 and alo<ahi
                    nm+=1
                    for z,t in tr.items():
                        if not lo<=t<hi:continue
                        ne+=1
                        if z not in pm:miss+=1;continue
                        u=pm[z];cp+=not(lo<=u<hi);cb+=not(alo<=t<ahi);ct+=not(alo<=u<ahi)
                day=sum(math.floor(pc[z]+.06)!=math.floor(tr[z]+.06) for z in ids)
                vals=[len(tr),len(pc),len(set(tr)-set(pc)),len(set(pc)-set(tr)),len(set(tr)-set(pm)),nm,ne,cp,cb,ct,miss,day]
                rows.append(dict(N=N,Rp=Rp,mode=m,kind=kind,**dict(zip(fields,vals)),err=e,interval=inter))
    def agg(rs):
        return dict(**{f:sum(r[f] for r in rs) for f in fields},abs=stats([x for r in rs for x in r['err']]),interval=stats([x for r in rs for x in r['interval']]))
    out={g:{kind:{m:agg([r for r in rows if r['N'] in ns and r['kind']==kind and r['mode']==m]) for m in 'EGH'} for kind in funcs} for g,ns in [('old',Ns[:11]),('holdout',Ns[11:])]}
    print(json.dumps(dict(swiss=swe.version,summary=out,by_year={N:{m:agg([r for r in rows if r['N']==N and r['kind']=='ancient_ecliptic' and r['mode']==m]) for m in 'EGH'} for N in Ns}),indent=2))
if __name__=='__main__':run()
