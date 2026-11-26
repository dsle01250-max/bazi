# P481L8F2be — Python notebook core executed; assembled CLI not independently run.
from pathlib import Path
p=Path(__file__).with_name("历推P481L8F2bd_宣明有向去交与漏刻量纲_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
# recover original pre-147 date from frozen event generator; do not reconstruct from rounded UT
def getrows(d):
    rr=rows_for(d)
    for r,e in zip(rr,d[0]):r["dt"]=e[0]
    return rr
kd=np.array(K)/DAY
def pred(r,g,c):
    rr=dict(r,v=r["sgn"]*r["d"]+g+c+r["a"])
    m,p=calc(rr,"both")
    return m,p,rr["v"]
def daily(r,gmode="solstice",cmode="literal",count="cont",phase="corrected",outside="linear"):
    tt=r["tt"] if phase=="corrected" else r["dt"];s=(tt%Y)/DAY
    q=min(3,np.searchsorted(kd[[0,6,12,18,24]],s,side="right")-1)
    sol=kd[0 if q==0 else 12 if q in (1,2) else 24]
    eq=kd[6 if q in (0,1) else 18]
    def quant(d,anchor):
        if count=="floor":return math.floor(d)
        if count=="ceil":return math.ceil(d)
        if count=="calendar":return abs(math.floor(tt/DAY)-math.floor((tt-tt%Y)/DAY+anchor))
        return d
    d=quant(abs(s-sol),sol);e=quant(abs(s-eq),eq)
    if gmode=="base":g=np.interp(s,kd[[0,6,12,18,24]],[-2350,0,2350,0,-2350])
    else:g=(max(0,2350-26*d) if gmode=="solstice" else min(2350,26*e))*(1 if q in (1,2) else -1)
    if cmode=="base":c=np.interp(s,kd[[0,3,9,12,15,21,24]],[0,94.5,94.5,0,-94.5,-94.5,0])
    else:
        plat=kd[3]<=s<kd[9] or kd[15]<=s<kd[21]
        cv=2.1*d if cmode=="reset_unclipped" else min(94.5,2.1*d)
        c=(94.5 if plat and cmode!="cap" else cv)*(1 if q in (0,1) else -1)
    f=1-abs(r["x"])/r["h"]
    return g*(max(0,f) if outside=="clamp" else f),c*r["x"]
def forward_text(r,phase="corrected",outside="linear",count="cont"):
    tt=r["tt"] if phase=="corrected" else r["dt"];s=tt%Y/DAY
    q=min(3,np.searchsorted(kd[[0,6,12,18,24]],s,side="right")-1)
    def D(start):
        v=s-kd[start]
        return math.floor(v) if count=="floor" else v
    g=(max(0,2350-26*D([0,6,12,18][q])) if q%2==0 else min(2350,26*D([0,6,12,18][q])))*(1 if q in (1,2) else -1)
    o=0 if s<kd[12] else 12
    c=(2.1*D(o) if s<kd[o+3] else 94.5 if s<kd[o+9] else max(0,94.5-2.1*D(o+9)))*(1 if o==0 else -1)
    f=1-abs(r["x"])/r["h"]
    return g*(max(0,f) if outside=="clamp" else f),c*r["x"]
branches={
"base":lambda r:(r["g"],r["c"]),
"G_sol":lambda r:daily(r,cmode="base"),
"G_eq":lambda r:daily(r,gmode="equinox",cmode="base"),
"C_literal":lambda r:daily(r,gmode="base"),
"C_cap":lambda r:daily(r,gmode="base",cmode="cap"),
"sol_literal":lambda r:daily(r),
"eq_literal":lambda r:daily(r,gmode="equinox"),
"sol_floor":lambda r:daily(r,count="floor"),
"sol_ceil":lambda r:daily(r,count="ceil"),
"sol_calendar":lambda r:daily(r,count="calendar"),
"sol_朔日":lambda r:daily(r,phase="original"),
"base_clamp":lambda r:(r["g"] if abs(r["x"])<=r["h"] else 0,r["c"]),
"sol_clamp":lambda r:daily(r,outside="clamp"),
"sol_reset_unclipped_C":lambda r:daily(r,cmode="reset_unclipped"),
"sol_reset_unclipped_C_朔日":lambda r:daily(r,cmode="reset_unclipped",phase="original"),
"forward_text":forward_text,
"forward_floor":lambda r:forward_text(r,count="floor"),
"forward_朔日":lambda r:forward_text(r,phase="original"),
"forward_clamp":lambda r:forward_text(r,outside="clamp")}
def stat(rows,fn):
    p=np.array([pred(r,*fn(r))[1] for r in rows]);y=np.array([r["truth"] for r in rows]);o=np.array([r["obs"] for r in rows])
    return [int(sum((p>0)&y)),int(sum((p>0)&~y)),int(sum((p==0)&y)),round(float(np.mean(abs(p[y]-o[y]))),8)]
data=[catalog(w) for w in [-1,0,1]]
assert [(len(d[0]),len(d[2]),sum(bool(f&swe.ECL_MAX_VISIBLE) for f,t,a in d[2])) for d in data]==[(878,27,21),(878,26,21),(878,31,21)]
rs=[getrows(d) for d in data];flat=sum(rs,[])
out={k:[stat(r,fn) for r in rs] for k,fn in branches.items()}
assert out["base"]==[[26,7,1,.15366271],[24,11,2,.15520439],[28,9,3,.23342487]]
Q=[65,225,365,485,585,665,665,585,485,365,225,65]*2
pole=[(115,17),(114,36),(112,25),(108,55),(103,67),(97,80),(91,25),(84,55),(78,67),(73,80),(70,25),(68,4),(67,34)]
mid=[(82,22),(82,64),(84,40),(87,21),(90,79),(95,33),(100,38),(105,43),(109,81),(113,55),(116,36),(118,12),(118,54)]
def table_metrics(tab,rate,sign):
    t=[84*a+b for a,b in tab+tab[-2::-1]]
    inc=[F(sign if i<12 else -sign)*Q[i]*rate for i in range(24)]
    res=[F(t[i+1]-t[i])-inc[i] for i in range(24)]
    cum=[sum(res[:i]) for i in range(25)]
    return dict(residual=[str(x) for x in res],max=float(max(map(abs,res))),within_one=sum(abs(r)<=1 for r in res),half_pred=float(sum(inc[:12])),half_obs=t[12]-t[0],max_cumulative=float(max(map(abs,cum))))
pc=pole.copy();pc[1]=(114,46)
out["angle_tables"]={"pole_sym_Tang":table_metrics(pole,F(21,25),-1),"pole_sym_Korea_small_cold":table_metrics(pc,F(21,25),-1),"mid_sym_Tang":table_metrics(mid,F(21,25)*F(12386,16277),1)}
out["changed"]={k:[(date(r),r["truth"],round(float(pred(r,r["g"],r["c"])[1]),6),round(float(pred(r,*fn(r))[1]),6)) for r in flat if bool(pred(r,r["g"],r["c"])[1])!=bool(pred(r,*fn(r))[1])] for k,fn in branches.items()}
out["misses"]=[dict(date=date(r),branches={k:[round(float(pred(r,*fn(r))[2]),3),round(float(pred(r,*fn(r))[1]),5)] for k,fn in branches.items()}) for r in flat if r["truth"] and not pred(r,r["g"],r["c"])[1]]
print(json.dumps(out,ensure_ascii=False,indent=2))
