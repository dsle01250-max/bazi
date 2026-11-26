# F2by — independently executed Python core, Swiss 2.10.03 Moshier.
# Saved assembly not separately run. No fit, no solar-eclipse local corrections.
from pathlib import Path
import statistics as st
p=Path(__file__).with_name("历推P481L8F2bc_宣明定用刻与日级地平门禁_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
H=F("9737.1744")
assert F(P-J,S)==2*U+F("2674.3488")
assert F(P,2*S)==14*U+F("6428.5")
assert H-(2147+15*506)==F(109,625)
def fullrows(w):
    rows=[]
    for k in range((N+71*w)*Y//P,(N+71*(w+1))*Y//P):
        t=k*P+P//2
        sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm
        z=(t+sm+trunc(lm*202,2573))%J
        p=z%(J//2);di=F(min(p,J//2-p),S)
        u=dt/DAY+off-.5-lon/360
        rows.append(dict(k=k,t=t,dt=dt,z=z,di=di,u=u))
    return rows
def catalogue(rows):
    ut=np.array([r['u'] for r in rows]);t=ut[0]-3;end=ut[-1]+3;cats={}
    while True:
        flag,ts=swe.lun_eclipse_when(float(t),swe.FLG_MOSEPH)
        if ts[0]>end:break
        i=int(np.argmin(abs(ut-ts[0])))
        assert abs(ut[i]-ts[0])<2 and i not in cats
        _,attr=swe.lun_eclipse_how(ts[0],(lon,lat,0),swe.FLG_MOSEPH)
        cats[i]=(flag,ts,attr)
        t=ts[0]+2
    return cats
def umbral(c):return bool(c[0]&(swe.ECL_TOTAL|swe.ECL_PARTIAL))
def prediction(r,kind):
    if kind=='corrected':return r['di']
    z=({'mean':r['t'],'full_time':r['dt'],'solar_only':r['t']+lerp(solar,r['t']%Y),'reverse_lunar':r['t']+lerp(solar,r['t']%Y)-trunc(lerp(mt,r['t']%A)*202,2573)}[kind])%J
    p=z%(J//2);return F(min(p,J//2-p),S)
def magnitude(d):return float(min(F(15),max(F(0),(H-d)/506)))/15
def duration(d):return 14.4*(20*magnitude(d)+(.5 if d<=1435 else 0)+(.5 if d<=712 else 0))
def calcstats(rs,cs,kind):
    truth={i for i,c in cs.items() if umbral(c)}
    ds=[prediction(r,kind) for r in rs];pred={i for i,d in enumerate(ds) if d<H}
    tp=sorted(pred&truth);true=sorted(truth);fp=sorted(pred-truth);fn=sorted(truth-pred)
    pn={i for i,c in cs.items() if c[0]&swe.ECL_PENUMBRAL}
    acttotal={i for i in truth if cs[i][0]&swe.ECL_TOTAL};prtotal={i for i,d in enumerate(ds) if d<=2147}
    obs=lambda i:float(np.clip(cs[i][2][0],0,1))
    dur=np.array([(cs[i][1][3]-cs[i][1][2])*1440 for i in tp])
    raw=np.array([duration(ds[i]) for i in tp]);rr=np.array([rate(rs[i]['t'])/U for i in tp])
    return dict(n=len(rs),actual=[len(true),len(acttotal),len(pn)],counts=[len(tp),len(fp),len(fn)],fp_penumbra=len(set(fp)&pn),
        total_counts=[len(acttotal&prtotal),len(prtotal-acttotal),len(acttotal-prtotal)],
        mag_mae=st.mean(abs(magnitude(ds[i])-obs(i)) for i in true),mag_bias=st.mean(magnitude(ds[i])-obs(i) for i in true),
        time_mae=st.mean(abs(rs[i]['u']-cs[i][1][0])*1440 for i in true),
        dur_mae=[float(np.mean(abs(raw*m-dur))) for m in [1,1+rr,1-rr]],dur_bias=float(np.mean(raw-dur)))
if __name__=='__main__':
    rows=[fullrows(w) for w in [-1,0,1,2]];cats=[catalogue(r) for r in rows]
    assert [len(r) for r in rows]==[878,878,878,879]
    assert [len(c) for c in cats]==[167,161,161,169]
    result={k:[calcstats(r,c,k) for r,c in zip(rows,cats)] for k in ['corrected','mean','solar_only','full_time','reverse_lunar']}
    front=[F(J,2*S)-(12*U+F("4554.1512")),F(J,2*S)-(12*U+F("3754.1744")),H]
    asym=[]
    for f in front:
        out=[]
        for rs,cs in zip(rows,cats):
            pred={i for i,r in enumerate(rs) if r['di']<(H if r['z']%(J//2)<=J//4 else f)}
            truth={i for i,c in cs.items() if umbral(c)}
            out.append([len(pred&truth),len(pred-truth),len(truth-pred)])
        asym.append(dict(front=str(f),counts=out))
    print(json.dumps(dict(results=result,asymmetric=asym),indent=2))
