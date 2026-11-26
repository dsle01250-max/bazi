# P481L8F2bg: exact Fraction and Swiss notebook core actually executed; assembled CLI not independently run.
from pathlib import Path
p=Path(__file__).with_name("历推P481L8F2bd_宣明有向去交与漏刻量纲_chatgpt.py")
# execute predecessor definitions with its path so nested relative import resolves
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
E=[60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]
H=[F(3068055,8400*24)-F(100*e,8400) for e in E]
Q=[-q for q in [65,225,365,485,585,665,665,585,485,365,225,65]]+[65,225,365,485,585,665,665,585,485,365,225,65]
r=[F(q)/h for q,h in zip(Q,H)]
w=[F(0)]
for a in r:w.append(2*a-w[-1])
d=[H[i]*(r[i]-r[(i+1)%24])/(H[i]+H[(i+1)%24]) for i in range(24)]
s=[-2*d[i]/H[i] for i in range(24)]
v=[r[i]+d[i] for i in range(24)]
for i in [5,11,17,23]:
    v[i]=v[i-1]+s[i-1]*H[i-1];s[i]=s[i-1]
def old_segments(i):return [(H[i],v[i],v[i]+s[i]*H[i])]
def clipped(i):
    h=H[i];a=v[i];b=a+s[i]*h;sg=1 if Q[i]>0 else -1
    a*=sg;b*=sg
    if min(a,b)>=0:return old_segments(i)
    if a<0:
        cut=h*(-a)/(b-a);segs=[(cut,F(0),F(0)),(h-cut,F(0),b)]
    else:
        cut=h*a/(a-b);segs=[(cut,a,F(0)),(h-cut,F(0),F(0))]
    k=abs(Q[i])/sum(t*(x+y)/2 for t,x,y in segs)
    return [(t,sg*k*x,sg*k*y) for t,x,y in segs]
def zero(i):
    if i in [0,12]:return [(H[i],F(0),2*r[i])]
    if i in [11,23]:return [(H[i],2*r[i],F(0))]
    return old_segments(i)
b=[(v[i]+v[(i-1)%24]+s[(i-1)%24]*H[(i-1)%24])/2 for i in range(24)]
b[0]=b[12]=F(0)
def common(i):
    a,z=b[i],b[(i+1)%24];m=2*r[i]-(a+z)/2
    return [(H[i]/2,a,m),(H[i]/2,m,z)]
def integ(seg,t):
    val=F(0)
    for h,a,z in seg:
        u=min(t,h);val+=a*u+(z-a)*u*u/(2*h);t-=u
        if t<=0:break
    return val
def check(fn):
    seg=[fn(i) for i in range(24)]
    exact=sum(integ(seg[i],H[i])==Q[i] for i in range(24))
    monotone=sum(all(a*Q[i]>=0 and z*Q[i]>=0 for _,a,z in seg[i]) for i in range(24))
    jumps=[seg[(i+1)%24][0][1]-seg[i][-1][2] for i in range(24)]
    dev=[];dayexact=0;dayreverse=0
    for i,g in enumerate(seg):
        x=F(0);y=F(0)
        for h,a,z in g:
            test=[F(0),h]
            if a!=z:
                u=h*(r[i]-a)/(z-a)
                if 0<u<h:test.append(u)
            dev.extend(abs(y+a*u+(z-a)*u*u/(2*h)-r[i]*(x+u)) for u in test)
            x+=h;y+=h*(a+z)/2
        ts=[F(j) for j in range(int(H[i])+1)]+[H[i]]
        vs=[integ(g,t) for t in ts];dd=[y-x for x,y in zip(vs,vs[1:])]
        dayexact+=sum(dd)==Q[i];dayreverse+=sum(x*Q[i]<0 for x in dd)
    return dict(exact=exact,monotone=monotone,continuous=sum(j==0 for j in jumps),max_jump=float(max(map(abs,jumps))),max_dev=float(max(dev)),dayexact=dayexact,dayreverse=dayreverse,solstice=[float(seg[0][0][1]),float(seg[12][0][1])])
segs={fn:[fn(i) for i in range(24)] for fn in [common,clipped,zero]}
def hbase(dt):return float(np.interp(dt%Y,K,Hday))
def hnew(dt,fn=common,full=False):
    ss=dt%Y;i=bisect_right(K,ss)-1;u=F(ss-K[i],DAY)
    val=integ(segs[fn][i],u)
    if full:return float(F(95,2)-F(27)-F(40,84)-F(7,40)*(sum(Q[:i])+val)/84)
    return hbase(dt)-float(F(7,40)*(val-r[i]*u)/84)
def eval_window(data,mode,fn=common,full=False):
    es,ut,cats,ids=data;mapping=dict(zip(ids,cats));rows=[]
    for i,(dt,z,di,after,t) in enumerate(es):
        h0=hnew(dt,fn,full) if 'T' in mode else hbase(dt)
        rr=dt%DAY/S-4200;sh=147/h0*(rr if rr<=0 else 2*rr)/84
        tt=dt+int(round(sh*S));ss=tt%Y;x=100*(tt%DAY)/DAY-50
        h=hnew(tt,fn,full) if 'G' in mode else hbase(tt)
        g=np.interp(ss,[K[j] for j in [0,6,12,18,24]],[-2350,0,2350,0,-2350])*(1-abs(x)/h)
        c=np.interp(ss,[K[j] for j in [0,3,9,12,15,21,24]],[0,94.5,94.5,0,-94.5,-94.5,0])*x
        vv=float(di)*(1 if z>=J//2 else -1)+g+c-winter(ss)*max(x,0)
        m=float(np.clip(vv/2640 if vv<=2640 else (8700-vv)/6060,0,1)) if di<=preA else 0
        hh=hnew(tt,fn,full) if 'L' in mode else hbase(tt)
        B=9*m*(1+rate(t)/U);dist=max(abs(x)-hh,0)
        pred=m*max(0,1-dist/B) if B else 0
        cat=mapping.get(i)
        rows.append((pred,cat is not None,float(np.clip(cat[2][0],0,1)) if cat else 0,ut[i]+sh/8400,float(cat[1][0]) if cat else 0,vv))
    a=np.array(rows);p,y,o,tt,obs,vv=a.T;y=y.astype(bool)
    return [int(sum((p>0)&y)),int(sum((p>0)&~y)),int(sum((p==0)&y)),round(float(np.mean(abs(p[y]-o[y]))),8),round(float(np.mean(abs(tt[y]-obs[y])*1440)),6)],a
branches={"base":("",common,False),"L":("L",common,False),"T":("T",common,False),"G":("G",common,False),"all":("LTG",common,False),"full":("LTG",common,True),"clip_all":("LTG",clipped,False),"zero_all":("LTG",zero,False)}
data=[catalog(w) for w in [-1,0,1]]
assert [(len(e),len(c),sum(bool(f&swe.ECL_MAX_VISIBLE) for f,t,a in c)) for e,u,c,i in data]==[(878,27,21),(878,26,21),(878,31,21)]
results={key:[eval_window(d,*args) for d in data] for key,args in branches.items()}
assert [x[0][:3] for x in results["base"]]==[[26,7,1],[24,11,2],[28,9,3]]
tt=[e[0] for d in data for e in d[0]]
out=dict(recurrence=[str(w[12]),str(w[24])],checks={f.__name__:check(f) for f in [old_segments,clipped,zero,common]},branches={key:[a for a,_ in res] for key,res in results.items()},max_horizon_min=[max(abs(hnew(t)-hbase(t))*14.4 for t in tt),max(abs(hnew(t,common,True)-hbase(t))*14.4 for t in tt)],changes={key:[(list(swe.revjul(bb[i,3],swe.JUL_CAL)[:3]),bool(aa[i,1]),float(aa[i,0]),float(bb[i,0])) for (_,aa),(_,bb) in zip(results["base"],res) for i in np.where((aa[:,0]>0)!=(bb[:,0]>0))[0]] for key,res in results.items()},max_time_shift_min=[float(max(abs(aa[:,3]-bb[:,3]))*1440) for (_,aa),(_,bb) in zip(results["base"],results["all"])],max_v_diff=[float(max(abs(aa[:,5]-bb[:,5]))) for (_,aa),(_,bb) in zip(results["base"],results["all"])])
print(json.dumps(out,indent=2))
