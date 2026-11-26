# F2ca: exact core actually executed in Python; assembled CLI not separately run.
# Frozen F2by/F2bc inputs; modern physical constants are external diagnostic priors, not ancient parameters.
from pathlib import Path
from scipy.optimize import brentq
p=Path(__file__).with_name("历推P481L8F2by_定望入交与全球月食外验_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("if __name__=='__main__':")[0],str(p),"exec"))
V1=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234]
V2=[1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012]
Z=F(920446199,2520000);fac=360/float(Z);Jf=J/S
RE=6378.137;RM=1737.4;RS=695700;AU=149597870.7;r0=384400;i0=math.radians(5.145)
def vtable(t):
    p=t%A;side=int(p>=A//2);i=min(13,(p-side*A//2)//DAY)
    return [V1,V2][side][i]/84*fac
weights=np.array(([1]*13+[A/2/DAY-13])*2);vv=np.array(V1+V2)/84*fac
vmean=np.average(vv,weights=weights)
norm=np.average(np.sqrt(vmean/vv),weights=weights)
revnorm=np.average(np.sqrt(vv/vmean),weights=weights)
def opp(u):
    m=swe.calc_ut(u,swe.MOON,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
    s=swe.calc_ut(u,swe.SUN,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
    return (m[0]-s[0])%360-180,m,s
def tbl(theta):
    theta=max(0,min(90,theta));i=min(5,int(theta//15));t=theta-15*i
    ac=[0,187,358,505,620,695,722];b=np.array([193,181,161,133,97,53,1])/15
    return ac[i]+b[i]*t+(b[i+1]-b[i])*t*t/30
def collect():
    rows=[]
    for w in [-1,0,1,2]:
        rr=fullrows(w);cs=catalogue(rr)
        for i,r in enumerate(rr):
            d=float(r["di"]);r.update(w=w,d=d,cat=cs.get(i))
            g=brentq(lambda j:opp(j)[0],r['u']-2,r['u']+2,xtol=1e-9)
            _,m,s=opp(g)
            r.update(g=g,beta=m[1]+s[1],r=m[2]*AU,v=m[3])
            theta=d*360/Jf;sg=1 if r['z']>=J//2 else -1;q=d*11/7303
            r['betas']={'sine':sg*math.degrees(math.asin(math.sin(i0)*math.sin(math.radians(theta)))),
                        'equal_raw':sg*tbl(theta)*fac/120,'ratio_raw':sg*tbl(q)*fac/120,
                        'equal_shape':sg*tbl(theta)*5.145/722,'ratio_shape':sg*tbl(q)*5.145/722}
            r['vtab']=vtable(r['t']);r['vtab_dt']=vtable(r['dt'])
            r['rkepler']=r0*math.sqrt(vmean/r['vtab'])/norm
            r['rreverse']=r0*math.sqrt(r['vtab']/vmean)/revnorm
            c=r['cat'];r['U']=bool(c and c[0]&(swe.ECL_TOTAL|swe.ECL_PARTIAL));r['T']=bool(c and c[0]&swe.ECL_TOTAL);r['P']=bool(c)
        rows+=rr
    return rows
def geom(r,latkey,distmode,velmode,project=False):
    rad={'fixed':r0,'kepler':r['rkepler'],'reverse':r['rreverse']}[distmode]
    theta=math.radians(r['d']*360/Jf)
    b=rad*abs(math.sin(math.radians(r['betas'][latkey])))
    us=math.radians(360/(Y/DAY));omega0=2*math.pi/(P/DAY)
    lonv=omega0 if velmode=='mean' else math.radians(r['vtab'])-us
    latv=math.sin(i0)*2*math.pi/(J/DAY)*math.cos(theta)
    speed=rad*math.hypot(lonv,latv)
    if project:b*=abs(lonv)/math.hypot(lonv,latv)
    ru=RE-rad*(RS-RE)/AU;rp=RE+rad*(RS+RE)/AU
    pred=[b<ru+RM,b<ru-RM,b<rp+RM]
    mag=min(1,max(0,(ru+RM-b)/(2*RM)))
    dur=2*math.sqrt(max(0,(ru+RM)**2-b*b))/speed*1440
    return pred,mag,dur
def metrics(rs,key):
    pred=[geom(r,*key) for r in rs];counts=[]
    for j,t in enumerate(['U','T','P']):
        counts.append([int(sum(p[0][j] and r[t] for p,r in zip(pred,rs))),int(sum(p[0][j] and not r[t] for p,r in zip(pred,rs))),int(sum(not p[0][j] and r[t] for p,r in zip(pred,rs)))])
    m=[];dd=[];bias=[]
    for p,r in zip(pred,rs):
        if r['U']:
            c=r['cat'];o=float(np.clip(c[2][0],0,1));dur=(c[1][3]-c[1][2])*1440
            m.append(abs(p[1]-o));dd.append(abs(p[2]-dur));bias.append(p[2]-dur)
    return dict(counts=counts,mag=float(np.mean(m)),dur=float(np.mean(dd)),bias=float(np.mean(bias)))
def report(rs):
    avg=lambda x:float(np.mean(x));corr=lambda a,b:float(np.corrcoef(a,b)[0,1])
    return {'n':len(rs),'lat':{k:[avg([abs(r['betas'][k]-r['beta']) for r in rs]),avg([abs(-r['betas'][k]-r['beta']) for r in rs])] for k in rs[0]['betas']},
            'v':[(avg([abs(r[k]-r['v']) for r in rs]),corr([r[k] for r in rs],[r['v'] for r in rs])) for k in ['vtab','vtab_dt']],
            'distance':[(avg([abs((r[k] if k else r0)-r['r']) for r in rs]),corr([r[k] for r in rs],[r['r'] for r in rs]) if k else None) for k in [None,'rkepler','rreverse']]}
if __name__=='__main__':
    rows=collect()
    assert [sum(r['w']==w for r in rows) for w in [-1,0,1,2]]==[878,878,878,879]
    assert [sum(r[k] for r in rows) for k in ['U','T','P']]==[432,225,658]
    keys=[('sine','fixed','mean',False),('sine','fixed','table',False),('sine','kepler','mean',False),('sine','kepler','table',False),('sine','kepler','table',True),('sine','reverse','table',False),('equal_raw','kepler','table',False),('ratio_raw','kepler','table',False),('equal_shape','kepler','table',False),('ratio_shape','kepler','table',False)]
    print(json.dumps(dict(vmean=float(vmean),norm=float(norm),all=report(rows),gate=report([r for r in rows if r['d']<9737.1744]),umbral=report([r for r in rows if r['U']]),geometry={str(k):metrics(rows,k) for k in keys},windows=[{str(k):metrics([r for r in rows if r['w']==w],k) for k in [keys[0],keys[3],keys[-1]]} for w in [-1,0,1,2]]),indent=2))
