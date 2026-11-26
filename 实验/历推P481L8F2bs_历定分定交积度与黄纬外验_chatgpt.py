# F2bs — independently reconstructed Python Fraction/Swiss core actually run.
# This assembled CLI has not been separately run. Frozen upstream data, not an original historical ephemeris.
from pathlib import Path
import runpy, math, numpy as np, swisseph as swe
from scipy.optimize import brentq
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P481L8F2bq_民日进退与晨昏双锚_chatgpt.py"))).items() if not k.startswith("__")})
Y=Ytick;P=Ptick;A=Atick;J=2285826512*4
E=[60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]
H=[F(K[i+1]-K[i],DAY) for i in range(24)]
R=[F(e,84)/h for e,h in zip(E,H)]
slope=[2*(R[(i+1)%24]-R[i])/(H[i]+H[(i+1)%24]) for i in range(24)]
for i in [5,11,17,23]:slope[i]=slope[i-1]
def sun(t,quad=False):
    n,p=divmod(t,Y);i=min(23,bisect_right(K,p)-1);x=F(p-K[i],DAY)
    return Z*(n+F(i,24))+Z*x/(24*H[i])+(slope[i]*x*(x-H[i])/2 if quad else 0)
half=A//2
halfs=[sum(ar[:13])+ar[13]*F(half-13*DAY,DAY) for ar in [V1,V2]]
def M(t):
    n,p=divmod(t,A);s=int(p>=half);q=p-s*half;i=min(13,q//DAY);ar=(V1,V2)[s]
    return n*sum(halfs)+(halfs[0] if s else 0)+sum(ar[:i])+ar[i]*F(q-i*DAY,DAY)
def build(lo,hi,quad,basekind):
    ns=list(range(4*lo-4,4*hi+5));ts=[phase_time(n) for n in ns]
    ms=[(sun(t,quad)+F(n,4)*Z)*84 for t,n in zip(ts,ns)]
    if basekind=='midnight':
        d0=ts[0]//DAY-1;dend=ts[-1]//DAY+2;rates=[arate(d) for d in range(d0,dend)]
        prefix=[0]
        for r in rates:prefix.append(prefix[-1]+r)
        def base(t):
            d,u=divmod(t,DAY);i=d-d0
            return prefix[i]+rates[i]*F(u,DAY)
    else:base=M
    bs=[base(t) for t in ts]
    c=[(ms[i+1]-ms[i]-bs[i+1]+bs[i])*DAY/(ts[i+1]-ts[i]) for i in range(len(ts)-1)]
    def corrected(t):
        i=bisect_right(ts,t)-1
        if i==len(ts)-1:return ms[-1]
        assert 0<=i<len(c)
        return ms[i]+base(t)-bs[i]+c[i]*F(t-ts[i],DAY)
    assert all(corrected(t)==m for t,m in zip(ts,ms))
    return corrected,c,ts,base
rr=[187,171,147,115,75,27];ac=[0]
for v in rr:ac.append(ac[-1]+v)
b=np.array([193,181,161,133,97,53,1])/15
def integral(theta):
    theta=max(0,min(90,theta));i=min(5,int(theta//15));t=theta-15*i
    return ac[i]+b[i]*t+(b[i+1]-b[i])*t*t/30
fac=360/float(Z);oldfac=360/(3068055/8400)
lon=113+8/60+44/3600;lat=34+23/60+52/3600
off=2021279-N*Y//DAY
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
swe.set_topo(lon,lat,0)
def pos(t):
    m=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0];s=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0]
    return (m[0]-s[0]+180)%360-180,m[1]-s[1]
preA=F(J,2*S)-(12*8400+3754+F(1512,10000));Jdeg=F(5093,14)
def run(w):
    lo=(N+71*w)*Y//P;hi=(N+71*(w+1))*Y//P;models={};stats={}
    for quad in [False,True]:
        for base in ['midnight','continuous']:
            k=f'{base}_{int(quad)}';fn,cc,ts,raw=build(lo,hi,quad,base);models[k]=fn
            stats[k]=[len(cc)-8,float(np.mean([abs(float(x)) for x in cc[4:-4]])),float(min(cc)),float(max(cc))]
    models['fixed']=M
    rows=[];ut=[];halfdiff=[];fulldiff=[]
    for k in range(lo,hi):
        t=k*P;sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm
        z=(t+sm+trunc(lm*202,2573))%J;p=z%(J//2);di=F(min(p,J//2-p),S)
        sg=1 if z>=J//2 else -1;theta=float(di*360*S/J);a=dt-p;c=a+J//2
        u=dt/DAY+off-.5-lon/360;ut.append(u)
        root=brentq(lambda j:pos(j)[0],u-2,u+2,xtol=1e-9);geo=pos(root)[1]
        vals={'sine':sg*math.degrees(math.asin(math.sin(math.radians(5.145))*math.sin(math.radians(theta)))),
              'equal_table':sg*integral(theta)*fac/120,'equal_shape':sg*integral(theta)*5.145/722}
        for name,fn in models.items():
            q=(fn(dt)-fn(a))/84;l=(fn(c)-fn(a))/84;near=min(q,l-q);ang=float(180*near/l)
            vals[name]=sg*integral(ang)*fac/120
            vals[name+'_shape']=sg*integral(ang)*5.145/722
            if name=='fixed':vals['fixed_oldfac']=sg*integral(ang)*oldfac/120
            if name in ['fixed','midnight_0','continuous_0']:
                for mk,x in [('raw_ancient',float(near)),('raw_modern',float(near)*fac),('fixed_J_half',float(min(q,Jdeg/2-q))*360/float(Jdeg))]:
                    vals[name+'_'+mk]=sg*integral(x)*fac/120
                    vals[name+'_'+mk+'_shape']=sg*integral(x)*5.145/722
            if name=='midnight_0':
                fulldiff.append(float((fn(a+J)-fn(a))/84-Jdeg));halfdiff.append(float(l-Jdeg/2))
        rows.append((geo,di<=preA,vals))
    ut=np.array(ut);t=ut[0]-3;end=ut[-1]+3;cats=[]
    while True:
        flag,ts,attr=swe.sol_eclipse_when_loc(float(t),(lon,lat,0),swe.FLG_MOSEPH);t=ts[0]
        if t>end:break
        cats.append((flag,ts,attr));t+=2
    ids=[int(np.argmin(abs(ut-e[1][0]))) for e in cats];assert len(set(ids))==len(ids)
    masks=[list(range(len(rows))),[i for i,r in enumerate(rows) if r[1]],ids]
    mae={key:[float(np.mean([abs(rows[i][2][key]-rows[i][0]) for i in mask])) for mask in masks] for key in rows[0][2]}
    return dict(n=[len(m) for m in masks],max_visible=sum(bool(f&swe.ECL_MAX_VISIBLE) for f,t,a in cats),MAE=mae,correction=stats,half_range=[min(halfdiff),max(halfdiff)],full_range=[min(fulldiff),max(fulldiff)],full_mae=float(np.mean(np.abs(fulldiff))))
if __name__=='__main__':
    out=[run(w) for w in [-1,0,1]]
    assert [r['n'] for r in out]==[[878,151,27],[878,151,26],[878,152,31]]
    assert [r['max_visible'] for r in out]==[21,21,21]
    print(json.dumps(out,indent=2))
