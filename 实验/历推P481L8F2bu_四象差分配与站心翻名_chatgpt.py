# F2bu: independent Python Fraction/Swiss core executed in analysis; this assembled CLI not independently run.
from pathlib import Path
import runpy,math,numpy as np,statistics as st
from scipy.optimize import brentq
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P481L8F2bs_历定分定交积度与黄纬外验_chatgpt.py"))).items() if not k.startswith("__")})
D=1+F(106,120)+F(13,1800)+F(14,27000)
d=F(113,120)+F(7,1800)+F(5,4*27000)
widths={'equal':[F(90)]*4,'all_extra':[90+d]*4,'small_double':[90+2*d,F(90),90+2*d,F(90)],'small_single':[90+d,F(90),90+d,F(90)],'dayan_small':[90+D,F(90),90+D,F(90)]}
def part(x,ws,mode):
    if not 0<=x<sum(ws):return None
    for i,w in enumerate(ws):
        if x<w:
            if mode=='stretch':q=x*90/w
            elif mode=='plateau':q=min(x,90) if i%2==0 else max(F(0),x-(w-90))
            elif mode=='strict':
                if x>=90:return None
                q=x
            else:raise ValueError
            th=q if i%2==0 else 90-q
            return (1 if i>=2 else -1)*integral(float(th))*5.145/722,i
        x-=w
    raise AssertionError
def pos2(t,topo=False):
    flags=swe.FLG_MOSEPH|(swe.FLG_TOPOCTR if topo else 0)
    m=swe.calc_ut(t,swe.MOON,flags)[0];s=swe.calc_ut(t,swe.SUN,flags)[0]
    return (m[0]-s[0]+180)%360-180,m[1]-s[1]
def go(w):
    lo=(N+71*w)*Y//P;hi=(N+71*(w+1))*Y//P;C,_,_,_=build(lo,hi,False,'midnight')
    rows=[]
    for k in range(lo,hi):
        t=k*P;sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm
        z=(t+sm+trunc(lm*202,2573))%J;p=z%(J//2);di=F(min(p,J//2-p),S)
        a=dt-z;raw=(C(dt)-C(a))/84;length=(C(a+J)-C(a))/84
        u=dt/DAY+off-.5-lon/360
        root=brentq(lambda j:pos2(j)[0],u-2,u+2,xtol=1e-9);geo=pos2(root)[1]
        vals={};ids={}
        for nm,ws in widths.items():
            for inputmode,x in [('time',F(z,J)*sum(ws)),('integral_norm',raw/length*sum(ws)),('integral_raw',raw)]:
                for mode in ['stretch','plateau','strict']:
                    key=(nm,inputmode,mode);res=part(x,ws,mode)
                    vals[key]=None if res is None else res[0];ids[key]=None if res is None else res[1]
        rows.append(dict(geo=geo,gate=di<=preA,vals=vals,ids=ids,dt=dt,z=z,di=di,raw=raw,length=length,u=u))
    return rows
Hday=np.array([47.5-a-b/84 for a,b in L]+[47.5-L[0][0]-L[0][1]/84])
def qf(dt):
    ss=dt%Y;x=100*(dt%DAY)/DAY-50
    h=np.interp(ss,K,Hday);g=np.interp(ss,[K[i] for i in [0,6,12,18,24]],[-2350,0,2350,0,-2350])
    c=np.interp(ss,[K[i] for i in [0,3,9,12,15,21,24]],[0,94.5,94.5,0,-94.5,-94.5,0])
    return x,h,g*(1-abs(x)/h),c*x
def winter(ss):return ([51,34,17]+[0]*19+[17,34,51])[bisect_right(K,ss)-1]
def beta(q):
    a=abs(q)*11/7303
    if a>90:return None
    return math.copysign(integral(a)*5.145/722,q)
def local(r):
    dt,z,di,u=r['dt'],r['z'],float(r['di']),r['u']
    p=z%(J//2);near=p if p<=J//4 else p-J//2
    sg=1 if z>=J//2 else -1;q=sg*di
    x,h,_,_=qf(dt);rday=dt%DAY/S-4200;sh=147/h*(rday if rday<=0 else 2*rday)/84
    tt=dt+int(round(sh*S));x,h,g,c=qf(tt);cor=g+c-winter(tt%Y)*max(x,0)
    qp=q+cor;stamp=u+sh/8400
    tr=brentq(lambda j:pos2(j,True)[0],u-2,u+2,xtol=1e-9)
    return dict(flip=q*qp<0,daylight=abs(x)<=h,gt=pos2(stamp)[1],tp=pos2(stamp,True)[1],tr=pos2(tr,True)[1],
                no=beta(q),yes=beta(qp),clip=beta(math.copysign(max(0,abs(q)+sg*cor),q)),keep=beta(math.copysign(abs(qp),q)),cor=cor)
if __name__=='__main__':
    rows=[go(w) for w in [-1,0,1]];flat=sum(rows,[]);gate=[r for r in flat if r['gate']]
    assert [len(r) for r in rows]==[878]*3
    assert [sum(x['gate'] for x in r) for r in rows]==[151,151,152]
    result={}
    for inp in ['time','integral_norm','integral_raw']:
        for name in widths:
            for mode in ['stretch','plateau','strict']:
                k=(name,inp,mode)
                def metric(rs):
                    v=[abs(r['vals'][k]-r['geo']) for r in rs if r['vals'][k] is not None]
                    return [len(v),float(st.mean(v))]
                good=[r for r in flat if r['vals'][k] is not None]
                result['/'.join(k)]=dict(all=metric(flat),gate=metric(gate),label_mismatch=sum((r['ids'][k]>=2)!=(r['z']>=J//2) for r in good))
    lc=[local(r) for r in gate];loc={}
    for name,ss in [('all',lc),('proxy_daylight',[r for r in lc if r['daylight']]),('flip',[r for r in lc if r['flip']])]:
        loc[name]=dict(n=len(ss),mae={t:{k:float(st.mean(abs(r[k]-r[t]) for r in ss)) for k in ['no','yes','clip','keep']} for t in ['gt','tp','tr']})
    print(json.dumps(dict(D=str(D),d=str(d),delta=str(D-2*d),width_sums={k:str(sum(v)) for k,v in widths.items()},partition=result,local=loc,flips_by_window=[sum(local(r)['flip'] for r in rs if r['gate']) for rs in rows]),indent=2))
