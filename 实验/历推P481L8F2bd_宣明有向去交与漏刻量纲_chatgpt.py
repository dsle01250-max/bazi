# P481L8F2bd — notebook core actually executed; this assembled CLI not independently run.
from pathlib import Path
p=Path(__file__).with_name("历推P481L8F2bc_宣明定用刻与日级地平门禁_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
preB=F(J,2*S)-(12*8400+4554+F(1512,10000))
def rows_for(data):
    es,ut,cats,ids=data; mapping=dict(zip(ids,cats));rows=[]
    for i,(dt,z,di,after,t) in enumerate(es):
        x,h,g,c=qf(dt);r=dt%DAY/S-4200;sh=147/h*(r if r<=0 else 2*r)/84
        tt=dt+int(round(sh*S));x,h,g,c=qf(tt);a=-winter(tt%Y)*max(x,0)
        d=float(di);sign=1 if z>=J//2 else -1;v=sign*d+g+c+a;cat=mapping.get(i)
        rows.append(dict(i=i,t=t,tt=tt,ut=ut[i]+sh/8400,x=x,h=h,g=g,c=c,a=a,d=d,sgn=sign,v=v,after=after,rate=rate(t),truth=cat is not None,obs=float(np.clip(cat[2][0],0,1)) if cat else 0,visible=bool(cat and cat[0]&swe.ECL_MAX_VISIBLE)))
    return rows
def calc(r,mode="base",h=None):
    d,sign,v=r['d'],r['sgn'],r['v'];lim=float(preA)
    if mode=="korea":lim=float(preA if r['after'] else preB)
    gate=sign==1 and d<=lim
    if mode in ["both","korea_both"]:gate=d<=float(preA if mode=="both" or r['after'] else preB)
    if mode=="no_pre":gate=sign==1
    if mode=="all":gate=True
    if mode=="directed_only":gate=sign==1 and d<=lim or sign==-1 and v>0 and d<=lim
    m=float(np.clip(v/2640 if v<=2640 else (8700-v)/6060,0,1)) if gate else 0
    H=r['h'] if h is None else h
    B=9*m*(1+r['rate']/U);dist=max(abs(r['x'])-H,0)
    p=m*max(0,1-dist/B) if B else 0
    return m,p
def stats(rows,mode="base",hfunc=None):
    pred=np.array([calc(r,mode,hfunc(r) if hfunc else None)[1] for r in rows]);y=np.array([r['truth'] for r in rows]);o=np.array([r['obs'] for r in rows])
    return [int(sum((pred>0)&y)),int(sum((pred>0)&~y)),int(sum((pred==0)&y)),round(float(np.mean(abs(pred[y]-o[y]))),8)]
def date(r):return "%04d-%02d-%02d"%swe.revjul(r['ut'],swe.JUL_CAL)[:3]
data=[catalog(w) for w in [-1,0,1]]
assert [(len(es),len(c),sum(bool(f&swe.ECL_MAX_VISIBLE) for f,t,a in c)) for es,ut,c,i in data]==[(878,27,21),(878,26,21),(878,31,21)]
rs=[rows_for(d) for d in data]
modes=["base","korea","both","korea_both","no_pre","all","directed_only"]
result={m:[stats(r,m) for r in rs] for m in modes}
assert [a[:3] for a in result["base"]]==[[23,7,4],[24,10,2],[27,6,4]]
Q=[65,225,365,485,585,665,665,585,485,365,225,65]*2
ticks=[84*a+b for a,b in L];ticks.append(ticks[0])
delta=[ticks[i+1]-ticks[i] for i in range(24)]
p=[F(q*7,40)*(-1 if i<12 else 1) for i,q in enumerate(Q)]
res=[F(d)-v for d,v in zip(delta,p)]
a=[F(ticks[0])]
for v in p:a.append(a[-1]+v)
hnew=np.array([47.5-float(z)/84 for z in a])
def hfun(r):return np.interp(r['tt']%Y,K,hnew)
result["leak"]={"delta":delta,"residual":[str(x) for x in res],"cumulative":[str(F(t)-z) for t,z in zip(ticks,a)],"classification":[stats(r,'both',hfun) for r in rs],"max_horizon_shift_minutes":max(abs(hfun(r)-r['h'])*14.4 for r in sum(rs,[]))}
result["base_misses"]=[dict(date=date(r),d=r['d'],g=r['g'],c=r['c'],a=r['a'],v=r['v'],x=r['x'],h=r['h'],sgn=r['sgn'],after=r['after'],both=calc(r,'both')) for r in sum(rs,[]) if r['truth'] and not calc(r)[1]]
result["added"]=[dict(date=date(r),truth=r['truth'],d=r['d'],v=r['v'],p=calc(r,'both')[1]) for r in sum(rs,[]) if calc(r,'both')[1]>0 and calc(r,'base')[1]==0]
print(json.dumps(result,indent=2))
