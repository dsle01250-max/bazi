# F2bj: independently executed Python notebook core; assembled CLI not separately run.
from pathlib import Path
from scipy.optimize import brentq
p=Path(__file__).with_name("历推P481L8F2bc_宣明定用刻与日级地平门禁_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
R=[187,171,147,115,75,27];acc=[0]
for a in R:acc.append(acc[-1]+a)
b=[None]+[F(R[i]+R[i+1]+4,30) for i in range(5)]+[None]
b[0]=F(2*R[0],15)-b[1];b[6]=F(2*R[5],15)-b[5]
assert all(15*(b[i]+b[i+1])/2==R[i] for i in range(6))
assert all(sum(b[i]+(b[i+1]-b[i])*F(2*j+1,30) for j in range(15))==R[i] for i in range(6))
def integral(theta,linear=False):
    theta=max(0,min(90,theta));i=min(5,int(theta//15));t=theta-15*i
    return acc[i]+(R[i]*t/15 if linear else float(b[i])*t+float(b[i+1]-b[i])*t*t/30)
fac=360/(3068055/8400);cross=363+66/84;small=90+(cross-360)/2
def vals(z,d,after):
    sg=1 if z>=J//2 else -1;d=float(d);u=360*S/J*d
    ph=(z%(J//2))*cross/J
    th=ph*90/small if ph<=small else cross/2-ph
    table=sg*integral(u)*fac/120
    return dict(sine=sg*math.degrees(math.asin(math.sin(math.radians(5.145))*math.sin(math.radians(u)))),table=table,table_linear=sg*integral(u,True)*fac/120,unequal=sg*integral(th)*fac/120,raw11=sg*integral(d*11/7303)*fac/120,shape_only=table*5.145/(722/120*fac))
def pos(t,topo=False):
    fl=swe.FLG_MOSEPH|(swe.FLG_TOPOCTR if topo else 0)
    m=swe.calc_ut(t,swe.MOON,fl)[0];s=swe.calc_ut(t,swe.SUN,fl)[0]
    return (m[0]-s[0]+180)%360-180,m[1]-s[1]
data=[catalog(w) for w in [-1,0,1]]
assert [(len(d[0]),len(d[2]),sum(bool(f&swe.ECL_MAX_VISIBLE) for f,t,a in d[2])) for d in data]==[(878,27,21),(878,26,21),(878,31,21)]
rows=[];baseline=[]
for es,ut,cats,ids in data:
    mapping=dict(zip(ids,cats));rr=[];pred=[];truth=np.zeros(len(es),bool);truth[ids]=True;obs=np.zeros(len(es))
    for i,c0 in zip(ids,cats):obs[i]=np.clip(c0[2][0],0,1)
    for i,((dt,z,d,after,t),u) in enumerate(zip(es,ut)):
        root=brentq(lambda j:pos(j)[0],u-2,u+2,xtol=1e-9)
        geo=pos(root)[1];_,h0,_,_=qf(dt);r=dt%DAY/S-4200;sh=147/h0*(r if r<=0 else 2*r)/84
        tt=dt+int(round(sh*S));x,h,g,c=qf(tt);cat=mapping.get(i);u1=u+sh/8400
        v=float(d)*(1 if z>=J//2 else -1)+g+c-winter(tt%Y)*max(x,0)
        m=float(np.clip(v/2640 if v<=2640 else (8700-v)/6060,0,1)) if d<=preA else 0
        B=9*m*(1+rate(t)/U);dist=max(abs(x)-h,0);pred.append(m*max(0,1-dist/B) if B else 0)
        rr.append(dict(date="%04d-%02d-%02d"%swe.revjul(u1,swe.JUL_CAL)[:3],d=float(d),geo=geo,vals=vals(z,d,after),truth=cat is not None,root=root,u0=u,u1=u1,local=cat[1][0] if cat else None,top=pos(u1,True),topmax=pos(cat[1][0],True) if cat else None))
    rows.append(rr);p0=np.array(pred);baseline.append([int(sum((p0>0)&truth)),int(sum((p0>0)&~truth)),int(sum((p0==0)&truth)),float(np.mean(abs(p0[truth]-obs[truth])))])
assert [a[:3] for a in baseline]==[[26,7,1],[24,11,2],[28,9,3]]
def met(rr,k,mode):
    xx=[r for r in rr if mode=='all' or (r['truth'] if mode=='true' else r['d']<=float(preA))]
    a=np.array([r['vals'][k] for r in xx]);g=np.array([r['geo'] for r in xx]);e=a-g
    return [len(xx),float(np.mean(abs(e))),float(np.mean(e)),float(np.max(abs(e))),float(np.corrcoef(a,g)[0,1])]
metrics={k:{m:[met(rr,k,m) for rr in rows] for m in ['all','true','gate']} for k in rows[0][0]['vals']}
focus=[dict(date=r['date'],diff_t0_root=(r['u0']-r['root'])*1440,diff_t1_local=(r['u1']-r['local'])*1440,top=r['top'],topmax=r['topmax'],geo=r['geo'],vals=r['vals']) for r in sum(rows,[]) if r['date'] in ['0779-02-21','0873-02-01','0891-08-08']]
print(json.dumps(dict(rates=R,b=[str(x) for x in b],acc=acc,denominator_scaled=str(F(2643*8400,3040)),denominator_delta=str(F(2643*8400,3040)-7303),baseline=baseline,metrics=metrics,focus=focus),ensure_ascii=False,indent=2,default=float))
