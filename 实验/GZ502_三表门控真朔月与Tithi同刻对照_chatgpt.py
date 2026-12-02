# GZ502 actual Python calculations; Moshier 2.10.03, not historical promulgated calendars.
import swisseph as s, numpy as np, math,itertools,collections
from scipy.optimize import brentq
from functools import lru_cache
off=116.4/360
def wr(a): return (a+180)%360-180
@lru_cache(None)
def sun(t): return s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
@lru_cache(None)
def moon(t): return s.calc_ut(t,s.MOON,s.FLG_MOSEPH)[0][0]
def day(t): return math.floor(t+off+.5)
def roots(a,b,fn):
    out=[]
    for j in range(math.floor(a), math.ceil(b)):
        if fn(j)<0<=fn(j+1):
            out.append(brentq(fn,j,j+1,xtol=1e-8))
    return out
def records(y0,y1):
    a=s.julday(y0-2,10,1,0,s.JUL_CAL); b=s.julday(y1+2,2,1,0,s.JUL_CAL)
    ns=roots(a,b,lambda t:wr(moon(t)-sun(t)))
    terms=sorted((t,k) for k in range(0,360,30) for t in roots(a,b,lambda t:wr(sun(t)-k)))
    starts=np.array([day(t) for t in ns])
    ws=[np.searchsorted(starts,day(t),side='right')-1 for t,k in terms if k==270 and starts[0]<=day(t)<starts[-1]]
    result=[]
    for i,j in zip(ws,ws[1:]):
        assert j-i in [12,13]
        counts=[sum(starts[k]<=day(t)<starts[k+1] for t,_ in terms) for k in range(i,j)]
        leap=next((k for k in range(i+1,j) if counts[k-i]==0),None) if j-i==13 else None
        assert j-i==12 or leap is not None
        n=11
        for k in range(i,j):
            if k!=i and k!=leap: n=n%12+1
            result.append(dict(n=n,leap=k==leap,st=starts[k],end=starts[k+1],t=ns[k],nx=ns[k+1],terms=counts[k-i]))
    yy=-1
    for r in result:
        if r['n']==1 and not r['leap']: yy+=1
        r['yy']=yy
    groups=collections.defaultdict(list)
    for r in result: groups[r['yy']].append(r)
    for g in groups.values():
        li=next((i for i,r in enumerate(g) if r['leap']),None)
        for i,r in enumerate(g):
            r['group']='normal' if li is None else ('leap' if i==li else 'before' if i<li else 'after')
    a=s.julday(y0,1,1,0,s.JUL_CAL); b=s.julday(y1+1,1,1,0,s.JUL_CAL)
    return [r for r in result if a<=r['st']-.5<b],result
train,_=records(1564,1573)
extra=[]
for y in [1450,1500,1600,1650]: extra+=records(y,y)[0]
print(len(train),len(extra),collections.Counter(r['group'] for r in train),collections.Counter(r['group'] for r in extra))
print([(s.revjul(r['st']-.5,s.JUL_CAL)[:3],r['n']) for r in train if r['leap']])
order=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
widths=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.005,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
start=dict(zip(order,np.r_[0,np.cumsum(widths)[:-1]]))
tabs=np.array([[start[x]*360/sum(widths) for x in a] for a in ["室奎胃觜鬼星翼亢房尾斗虚","危壁娄毕井柳张角亢心斗女","虚危奎胃参鬼星翼轸房箕斗"]])
def residual(rs,gate):
    return np.array([wr(sun(r['st']-off)-tabs[gate[r['group']],r['n']-1]) for r in rs])
def center(x):return np.degrees(np.angle(np.mean(np.exp(1j*np.radians(x)))))%360
def scores(gate):
    a=residual(train,gate); b=residual(extra,gate); z=center(a)
    return np.mean(abs(wr(a-z))),np.mean(abs(wr(b-z))),z
gs=[]
for a in itertools.permutations(range(3)):
    for norm in range(3):
        gate=dict(zip(["before","leap","after","normal"],[*a,norm]))
        gs.append((scores(gate),gate))
gs.sort(key=lambda x:x[0][0])
print('all gates',[(tuple(g[k] for k in ['before','leap','after','normal']),tuple(round(x,5) for x in a)) for a,g in gs])
print('constants',[(i,scores(dict.fromkeys(["normal","before","leap","after"],i))) for i in range(3)])
def tithi_eval(rs):
    rows=[]
    for r in rs:
        for j in range(r["st"],r["end"]):
            t=j-off; D=(moon(t)-sun(t))%360; d=j-r["st"]+1
            rise=s.rise_trans(j-.5-off,s.SUN,s.CALC_RISE,(116.4,39.9,0),0,15,s.FLG_MOSEPH)[1][0]
            Dr=(moon(rise)-sun(rise))%360
            ti=int(D//12); tr=int(Dr//12)
            phases=[360*(d-1)/(r["end"]-r["st"]),12*ti+6,12*tr+6,12*tr+6+360*(t-rise)/29.530594]
            errs=[wr(p-D) for p in phases]
            matches=[int(((sun(t)+p)%360)//30==moon(t)//30) for p in phases]
            rows.append([j,d,ti,tr,*errs,*matches])
    q=np.array(rows)
    jumps=(np.diff(q[:,3])%30)[np.diff(q[:,0])==1]
    return len(q),np.mean(abs(q[:,4:8]),axis=0),np.max(abs(q[:,4:8]),axis=0),q[:,8:12].sum(0),collections.Counter(jumps),np.sum(q[:,1]==q[:,2]+1),np.sum(q[:,1]==q[:,3]+1)
print(s.version,tithi_eval(train),tithi_eval(extra))
# Actual: 124+50 complete lunar months; group main normal/before/leap/after72/20/4/28, extra37/3/1/9.
# best C/A/B/B MAE 8.48197982/8.87505400; B/C/A/B 8.88385983/8.67500214; fixed B8.62718120/8.74589912.
# N3662 MAE 5.43436251,3.00164465,3.84807802,3.00760915; matches3018,3285,3171,3278.
# N1476 MAE5.22023326,2.98732328,3.81884672,2.99732067; matches1216,1321,1275,1322.
# sunrise jumps 0/1/2: 110/3383/168 main;45/1359/68 extra. Same civil day vs noon tithi1993/3662,825/1476.
