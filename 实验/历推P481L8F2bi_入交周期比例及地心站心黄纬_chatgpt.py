# F2bi: actual independent notebook reconstruction; this assembled CLI not independently executed.
from pathlib import Path
from scipy.optimize import brentq
p=Path(__file__).with_name("历推P481L8F2bc_宣明定用刻与日级地平门禁_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
ratio=F(202,2573); rex=1-F(J,P); scale=360*S/J
kbeta=math.sin(math.radians(5.145))*scale
assert rex.limit_denominator(2573)==ratio
def pos(t,topo=False):
    fl=swe.FLG_MOSEPH|(swe.FLG_TOPOCTR if topo else 0)
    m=swe.calc_ut(t,swe.MOON,fl)[0];s=swe.calc_ut(t,swe.SUN,fl)[0]
    return (m[0]-s[0]+180)%360-180,m[1]-s[1]
def m2u(beta):
    return math.degrees(math.asin(np.clip(math.sin(math.radians(beta))/math.sin(math.radians(5.145)),-1,1)))/scale
def getrows(d):
    es,ut,cats,ids=d;mapping=dict(zip(ids,cats));rows=[]
    for i,((dt,z,di,after,t),u) in enumerate(zip(es,ut)):
        sm=lerp(solar,t%Y);lm=lerp(mt,t%A)
        _,h0,_,_=qf(dt);r=dt%DAY/S-4200;sh=147/h0*(r if r<=0 else 2*r)/84
        tt=dt+int(round(sh*S));x,h,g,c=qf(tt);w=-winter(tt%Y)*max(x,0);cor=g+c+w
        def coords(z):
            z%=J;p=z%(J//2);a=p<=J//4;di=float(F(p if a else J//2-p,S))
            return (1 if z>=J//2 else -1)*di,di
        def outcome(v,gate):
            m=float(np.clip(v/2640 if v<=2640 else (8700-v)/6060,0,1)) if gate else 0
            B=9*m*(1+rate(t)/U);dist=max(abs(x)-h,0)
            return m*max(0,1-dist/B) if B else 0
        vals={}
        for name,zz in [('base',t+sm+trunc(lm*202,2573)),('exact',t+sm+trunc(lm*rex.numerator,rex.denominator)),('no_lm',t+sm),('reverse',t+sm-trunc(lm*202,2573)),('full_lm',t+sm+lm),('no_solar',t+trunc(lm*202,2573)),('corrected_phase',t+sm+trunc(lm*202,2573)+int(round(sh*S)))]:
            ud,di=coords(zz);vals[name]=(ud,outcome(ud+cor,di<=preA))
        anc=vals['base'][0]
        beta=math.degrees(math.asin(math.sin(math.radians(5.145))*math.sin(math.radians(anc*scale))))
        root=brentq(lambda j:pos(j)[0],u-2,u+2,xtol=1e-9)
        geo=pos(root)[1];geoa=pos(u)[1];geoc=pos(u+sh/8400)[1];top=pos(u+sh/8400,True)[1]
        ug=m2u(geo);ugs=m2u(geoc);cc=2640+(top-geoc)/kbeta
        for name,v,gate in [('geo_root',ug+cor,abs(ug)<=preA),('geo_same',ugs+cor,abs(ugs)<=preA),('topo_shift',anc+cc,abs(anc)<=preA),('both_modern',ugs+cc,abs(ugs)<=preA)]:
            vals[name]=(v,outcome(v,gate))
        ca=mapping.get(i);obs=float(np.clip(ca[2][0],0,1)) if ca else 0
        rows.append(dict(date="%04d-%02d-%02d"%swe.revjul(u+sh/8400,swe.JUL_CAL)[:3],truth=ca is not None,obs=obs,anc=anc,beta=beta,geo=geo,geoa=geoa,geoc=geoc,top=top,v=anc+cor,cor=cor,vals=vals,local_max=pos(ca[1][0],True) if ca else None))
    return rows
def stats(rs,k):
    p=np.array([r['vals'][k][1] for r in rs]);y=np.array([r['truth'] for r in rs]);o=np.array([r['obs'] for r in rs])
    return [int(sum((p>0)&y)),int(sum((p>0)&~y)),int(sum((p==0)&y)),float(np.mean(abs(p[y]-o[y])))]
def geo_stats(rs):
    a=np.array([r['beta'] for r in rs]);b=np.array([r['geo'] for r in rs])
    return [len(rs),float(np.corrcoef(a,b)[0,1]),float(np.mean(abs(a-b))),float(np.mean(abs(a+b)))]
data=[catalog(w) for w in [-1,0,1]]
rows=[getrows(d) for d in data]
assert [(len(r),sum(x['truth'] for x in r)) for r in rows]==[(878,27),(878,26),(878,31)]
focus={'0779-02-21','0873-02-01','0891-08-08','0895-05-28','0920-01-23','0950-12-11','0862-08-28','0902-07-08','0913-06-07','0927-03-06'}
out=dict(ratio=str(ratio),exact=str(rex),branches={k:[stats(rs,k) for rs in rows] for k in rows[0][0]['vals']},geo=[[geo_stats(rs),geo_stats([r for r in rs if r['truth']]),geo_stats([r for r in rs if abs(r['anc'])<=float(preA)])] for rs in rows],focus=[r for r in sum(rows,[]) if r['date'] in focus],max_exact_delta=max(abs(r['vals']['base'][0]-r['vals']['exact'][0]) for r in sum(rows,[])))
print(json.dumps(out,ensure_ascii=False,indent=2,default=float))
