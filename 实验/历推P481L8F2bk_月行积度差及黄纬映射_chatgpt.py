# F2bk — Python notebook core actually executed; assembled CLI not separately run.
from pathlib import Path
from scipy.optimize import brentq
p=Path(__file__).with_name("历推P481L8F2bc_宣明定用刻与日级地平门禁_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
V1=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234]
V2=[1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012]
T1=[(0,0),(12,4),(24,22),(36,56),(49,24),(62,10),(75,14),(88,37),(101,79),(115,56),(129,52),(143,67),(158,16),(172,63)]
T2=[(187,37),(202,11),(216,55),(230,82),(245,7),(258,82),(272,55),(286,10),(299,30),(312,31),(325,13),(337,61),(350,8),(362,24)]
def residual(t,v):return [84*(b[0]-a[0])+b[1]-a[1]-r for a,b,r in zip(t,t[1:],v)]
assert residual(T1,V1)==residual(T2,V2)==[0]*13
AD=F(A,DAY);tail=AD/2-13;half=sum(V1[:13])+V1[-1]*tail;full=half+sum(V2[:13])+V2[-1]*tail
L0=float(AD);halfL=L0/2;jday=J/DAY
def cumulative(t,mode='physical'):
    n=math.floor(t/L0);p=t-n*L0;side=int(p>=halfL);q=p-side*halfL
    if mode=='virtual':
        q=q*14/halfL;halfs=[sum(V1),sum(V2)]
    else:halfs=[sum(V1[:13])+V1[13]*(halfL-13),sum(V2[:13])+V2[13]*(halfL-13)]
    ar=[V1,V2][side];i=min(13,int(q))
    return (n*sum(halfs)+(halfs[0] if side else 0)+sum(ar[:i])+ar[i]*(q-i))/84
phases=np.linspace(0,L0,10001)
disp=np.array([cumulative(t+jday)-cumulative(t) for t in phases])
R=[187,171,147,115,75,27];ac=[0]
for v in R:ac.append(ac[-1]+v)
b=np.array([193,181,161,133,97,53,1])/15
def integral(theta):
    theta=max(0,min(90,theta));i=min(5,int(theta//15));t=theta-15*i
    return ac[i]+b[i]*t+(b[i+1]-b[i])*t*t/30
fac=360/(3068055/8400);peak=722/120*fac
def pos(t):
    m=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0];s=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0]
    return (m[0]-s[0]+180)%360-180,m[1]-s[1]
def map_angles(t,z,mode):
    p=z%(J//2)/DAY;a=t-p;c=t+(jday/2-p)
    a0=cumulative(a,mode);c0=cumulative(c,mode);t0=cumulative(t,mode)
    length=c0-a0;q=t0-a0;th=180*q/length
    return min(th,180-th),min(q,length-q),length
data=[catalog(w) for w in [-1,0,1]]
assert [(len(e),len(c),sum(bool(f&swe.ECL_MAX_VISIBLE) for f,t,a in c)) for e,u,c,i in data]==[(878,27,21),(878,26,21),(878,31,21)]
rows=[]
for es,ut,cats,ids in data:
    mp=dict(zip(ids,cats));rr=[]
    for i,((dt,z,di,after,t),u) in enumerate(zip(es,ut)):
        di=float(di);sg=1 if z>=J//2 else -1;th=di*360*S/J
        root=brentq(lambda j:pos(j)[0],u-2,u+2,xtol=1e-9)
        geo=pos(root)[1];x,h0,_,_=qf(dt);r=dt%DAY/S-4200;sh=147/h0*(r if r<=0 else 2*r)/84
        tt=dt+int(round(sh*S));x,h,g,c=qf(tt);cor=g+c-winter(tt%Y)*max(x,0)
        v=sg*di+cor;m=float(np.clip(v/2640 if v<=2640 else (8700-v)/6060,0,1)) if di<=preA else 0
        B=9*m*(1+rate(t)/U);pred=m*max(0,1-max(abs(x)-h,0)/B) if B else 0
        a,raw,hl=map_angles((dt%A)/DAY,z,'physical')
        at,_,_=map_angles((t%A)/DAY,z,'physical')
        av,_,_=map_angles((dt%A)/DAY,z,'virtual')
        tab=lambda a:sg*integral(a)*fac/120
        vals={'sine':sg*math.degrees(math.asin(math.sin(math.radians(5.145))*math.sin(math.radians(th)))),
              'equal_table':tab(th),'physical_table':tab(a),'raw_angle_table':tab(raw*fac),'mean_t_table':tab(at),'virtual_table':tab(av),
              'equal_shape':tab(th)*5.145/peak,'physical_shape':tab(a)*5.145/peak,
              'physical_sine':sg*math.degrees(math.asin(math.sin(math.radians(5.145))*math.sin(math.radians(a))))}
        rr.append(dict(date="%04d-%02d-%02d"%swe.revjul(u+sh/8400,swe.JUL_CAL)[:3],d=di,geo=geo,truth=i in mp,obs=float(np.clip(mp[i][2][0],0,1)) if i in mp else 0,pred=pred,th=th,a=a,raw=raw,half=hl,vals=vals))
    rows.append(rr)
def met(rs,k,mode):
    r=[x for x in rs if mode=='all' or (x['truth'] if mode=='true' else x['d']<=float(preA))]
    return len(r),float(np.mean([abs(x['vals'][k]-x['geo']) for x in r]))
def stat(rs):
    p=np.array([x['pred'] for x in rs]);y=np.array([x['truth'] for x in rs]);o=np.array([x['obs'] for x in rs]);return [int(sum((p>0)&y)),int(sum((p>0)&~y)),int(sum((p==0)&y)),float(np.mean(abs(p[y]-o[y])))]
metrics={k:{m:[met(rs,k,m) for rs in rows] for m in ['all','true','gate']} for k in rows[0][0]['vals']}
flat=sum(rows,[])
assert [stat(rs)[:3] for rs in rows]==[[26,7,1],[24,11,2],[28,9,3]]
print(json.dumps(dict(half=str(half),full=str(full),half_residual=str(84*187+37-half),J_stats=[float(disp.min()),float(disp.max()),float(disp[:-1].mean())],baseline=[stat(rs) for rs in rows],metrics=metrics,max_angle_shift=max(abs(r['th']-r['a']) for r in flat),half_range=[min(r['half'] for r in flat),max(r['half'] for r in flat)],focus=[r for r in flat if r['date'] in ['0779-02-21','0873-02-01','0891-08-08']]),ensure_ascii=False,indent=2,default=float))
