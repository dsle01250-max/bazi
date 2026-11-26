# P481L8F2bh: Python notebook independently reconstructed and executed; assembled CLI not independently run.
from pathlib import Path
p=Path(__file__).with_name("历推P481L8F2bc_宣明定用刻与日级地平门禁_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
preB=F(J,2*S)-(12*8400+4554+F(1512,10000))
def hbase(t):return float(np.interp(t%Y,K,Hday))
def eval_w(data,season='corrected',coord='wrap',outside='linear',gate='both',winterphase=None):
    es,ut,cats,ids=data; mapping=dict(zip(ids,cats));rows=[]
    for i,(dt,z,di,after,t) in enumerate(es):
        h0=hbase(dt);r=dt%DAY/S-4200;sh=147/h0*(r if r<=0 else 2*r)/84
        tt=dt+int(round(sh*S))
        times={'corrected':tt,'original':dt,'original_day':dt//DAY*DAY,'corrected_day':tt//DAY*DAY,'original_noon':dt//DAY*DAY+DAY//2}
        sx=times[season];ss=sx%Y
        x=(tt%DAY)/DAY*100-50
        if coord=='unwrapped':x=(tt-dt//DAY*DAY)/DAY*100-50
        h=hbase(tt);hg=hbase(sx)
        g0=np.interp(ss,[K[j] for j in [0,6,12,18,24]],[-2350,0,2350,0,-2350])
        fac=1-abs(x)/hg
        if outside=='clamp':fac=max(0,fac)
        g=g0*fac;c=np.interp(ss,[K[j] for j in [0,3,9,12,15,21,24]],[0,94.5,94.5,0,-94.5,-94.5,0])*x
        ws=times[winterphase]%Y if winterphase else ss
        a=-winter(ws)*max(x,0)
        sign=1 if z>=J//2 else -1;v=sign*float(di)+g+c+a
        passed=di<=preA
        if gate=='korea':passed=di<=(preA if after else preB)
        if gate=='reentry':passed=di<=preA and abs(v)<=float(preA if (after if sign*v>=0 else not after) else preB)
        if gate=='none':passed=True
        m=float(np.clip(v/2640 if v<=2640 else (8700-v)/6060,0,1)) if passed else 0
        B=9*m*(1+rate(t)/U);dist=max(abs(x)-h,0);pred=m*max(0,1-dist/B) if B else 0
        cat=mapping.get(i)
        rows.append(dict(date="%04d-%02d-%02d"%swe.revjul(ut[i]+sh/8400,swe.JUL_CAL)[:3],p=pred,m=m,truth=cat is not None,obs=float(np.clip(cat[2][0],0,1)) if cat else 0,v=float(v),x=x,g=float(g),c=float(c),a=a,daydiff=tt//DAY-dt//DAY,seasonchange=bisect_right(K,tt%Y)!=bisect_right(K,dt%Y),after=after,sign=sign,d=float(di)))
    return rows
def stats(rr):
    p=np.array([r['p'] for r in rr]);y=np.array([r['truth'] for r in rr]);o=np.array([r['obs'] for r in rr])
    return [int(sum((p>0)&y)),int(sum((p>0)&~y)),int(sum((p==0)&y)),round(float(np.mean(abs(p[y]-o[y]))),8)]
branches={'base':{},'original':{'season':'original'},'original_day':{'season':'original_day'},'corrected_day':{'season':'corrected_day'},'original_noon':{'season':'original_noon'},'W_original':{'winterphase':'original'},'W_original_day':{'winterphase':'original_day'},'unwrapped':{'coord':'unwrapped'},'original_unwrapped':{'season':'original','coord':'unwrapped'},'original_clamp':{'season':'original','outside':'clamp'},'korea':{'gate':'korea'},'reentry':{'gate':'reentry'},'none':{'gate':'none'}}
data=[catalog(w) for w in [-1,0,1]]
assert [(len(e),len(c),sum(bool(f&swe.ECL_MAX_VISIBLE) for f,t,a in c)) for e,u,c,i in data]==[(878,27,21),(878,26,21),(878,31,21)]
out={k:[eval_w(d,**v) for d in data] for k,v in branches.items()}
flat=sum(out['base'],[]);cross=[r for r in flat if r['daydiff']]
res={k:[stats(r) for r in v] for k,v in out.items()}
assert res['base']==[[26,7,1,.15366271],[24,11,2,.15520439],[28,9,3,.23342487]]
focus={r['date'] for r in flat if r['truth'] and not r['p']}|{'0862-08-28','0902-07-08','0913-06-07','0927-03-06','0940-12-31'}
print(json.dumps(dict(branches=res,cross_counts=[[sum(r['daydiff']==j for r in rr) for j in (-1,1)] for rr in out['base']],cross_summary=[len(cross),sum(r['truth'] for r in cross),min(abs(r['x']) for r in cross),sum(r['d']<=float(preA) for r in cross),sum(r['m']>0 for r in cross)],season_cross=[r for r in flat if r['seasonchange']],max_v_diff={k:max(abs(a['v']-b['v']) for a,b in zip(flat,sum(v,[]))) for k,v in out.items()},changes={k:[(a['date'],a['truth'],a['p'],b['p']) for a,b in zip(flat,sum(v,[])) if bool(a['p'])!=bool(b['p'])] for k,v in out.items()},phase_conversion_counts=[[int(sum(r['sign']==-1 and r['v']>0 and r['d']<=float(preA) for r in rr)),int(sum(r['sign']==1 and r['v']<0 and r['d']<=float(preA) for r in rr))] for rr in out['base']],focus={k:[r for r in sum(v,[]) if r['date'] in focus] for k,v in out.items()}),indent=2))
