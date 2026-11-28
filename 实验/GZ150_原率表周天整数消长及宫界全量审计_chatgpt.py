# GZ150: source-rate audit, exact integer century corrections, and all old palace classifications.
# Reuse the saved GZ146 historical lunar functions; no modern ephemeris input to model.
from pathlib import Path
import runpy
g=runpy.run_path(str(Path(__file__).with_name("GZ146_逐朔朔望锚点独立弦根与原表出差_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
R=np.array([12.10,9.20,16.30,5.60,6.50,19.10,10.40,25.20,7.20,11.35,8.9575,15.40,17.10,8.60,16.60,11.80,15.60,11.30,17.40,.05,11.10,33.30,2.20,13.30,6.30,17.25,18.75,17.30])
W=np.array([12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75])
rr=np.array([0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.5970,8.6793,9.7605,10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.4230,20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.8740,28.9196,29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,48.3059,49.3010,50.2935,51.2836,52.2712,53.2563,54.2390,55.2193,56.1973,57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,65.8485,66.8014,67.7523,68.7010,69.6480,70.5930,71.5357,72.4769,73.4161,74.3546,75.2899,76.2242,77.1571,78.0886,79.0190,79.9476,80.8751,81.8016,82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.2630,89.1840,90.1044,91.0248])
D=121.75;rad=D/2;G=56.0268
def red(b):
    x=brentq(lambda x:D*D*b*b-(D**3-D*D*x+(2*D*b-x*x)*x)*x,0,rad) if b else 0
    leg=(rad-x)*G/rad;hc=b-x*x/D;chord=math.hypot(hc,leg)
    return hc*rad/chord+(rad-leg*rad/chord)**2/D
gen=np.array([red(i) for i in range(92)])
def stats(x):
    x=np.array(x);return dict(rmse=float(np.sqrt(np.mean(x*x))),max=float(np.max(abs(x))))
rb=np.r_[0,np.cumsum(R)[:-1]];wb=np.r_[0,np.cumsum(W)[:-1]]
r0=(R[:10].sum()+6+315.1075)%C
yy=np.r_[np.arange(92),Q]
def four(x,xp,fp):
    xx=np.asarray(x)%C;k=np.floor(xx/Q);u=xx-k*Q
    return k*Q+np.where(k%2==0,np.interp(u,xp,fp),Q-np.interp(Q-u,xp,fp))
def h(x,table=rr):return four(x,np.r_[table,Q],yy)
def ri(x,table=rr):return four(x,yy,np.r_[table,Q])
idx=[11,14,16,18,21,23,25,27,2,5,7,9]
off=np.array([12.6491,1.7363,3.7456,6.8805,8.3494,3.8680,15.2606,10.0797,1.1452,3.0115,3.7685,2.0638])
p=wb[idx]+off
def basecheck(table):
    yb=h(rb-r0,table);width=(np.roll(yb,-1)-yb)%C;winter_y=(-yb[0])%C
    pr=(r0+ri((p[0]-winter_y)%C,table)+np.arange(12)*C/12)%C
    yp=(h(pr-r0,table)+winter_y)%C
    return dict(winter_y=float(winter_y),width=stats(width-W),palace=stats(wrap((yp[1:]-p[1:])*scale)))
def winter(n,variable=True):
    k=abs(n)//100;sg=(n>0)-(n<0)
    y=3652425-sg*k;c=3652575+sg*k if variable else 3652575;mid=n*y
    q,rem=divmod(mid+3151075,c)
    return q,rem,c,mid
def sample(N,Rp,U):
    mid=N*(Y-math.floor(N/100)*.0001);start=mid-(mid+Rp)%S
    ss=lambda x:(x-mid+solar(x-mid))*scale
    ts0=lambda i:start+i*S/4
    def d1(i):
        t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)
    ia=np.arange(-8,65);aa=np.array([d1(i) for i in ia]);xref=[]
    for i,t,tb in zip(ia[:-1],aa[:-1],aa[1:]):
        if not mid<=t<mid+Y:continue
        d,db=day(t),day(tb);n=round(db-d)
        xref.extend(d+l+frac(d+l,mid,i%4<2) for l in range(1,n))
    xref=np.array(xref);actual=np.array([swe.calc_ut(base+x,swe.MOON,swe.FLG_MOSEPH)[0][:2] for x in xref])
    eps=np.array([swe.calc_ut(base+x,swe.ECL_NUT,0)[0][0] for x in xref]);out={}
    for model in ["none","india","modern","ptolemy"]:
        def newroot(i):
            t=ts0(i);tt=d1(i)
            FF=lambda x:(x-t)*360/S-(solar(x-mid)+lunar(x+U))*scale
            return brentq(lambda x:FF(x)-FF(tt)+correction(x,start,U,model),t-.9,t+.9)
        ca=np.array([newroot(i) for i in ia])
        shape=lambda x:(M*x-lunar(x+U))*scale+correction(x,start,U,model)
        for mode,step in [("syzygy",2),("newmoon",4),("all",1),("corrected_all",1),("corrected_syzygy",2),("corrected_newmoon",4)]:
            sel=ia%step==0;inds=ia[sel];times=(ca if mode.startswith("corrected") else aa)[sel]
            offsets=np.array([ss(x)+90*i-shape(x) for i,x in zip(inds,times)])
            out[mode+'/'+model]=np.array([270+shape(x)+np.interp(x,times,offsets) for x in xref])%360
    return N,xref,actual,eps,out,U
z0=270-(wb[6]+9.221738727895513)*scale
PB=(z0+p*scale)%360
badp=p.copy();badp[10]-=1;badPB=(z0+badp*scale)%360
def cls(x,b):
    b=np.asarray(b)
    if b.ndim==1:b=np.broadcast_to(b,(len(x),len(b)))
    a=(x-b[:,0])%360;bb=np.sort((b-b[:,0,None])%360,axis=1)
    return np.sum(bb<=a[:,None],axis=1)-1
def ra(lon,lat,eps):
    l,b,e=np.radians(lon),np.radians(lat),np.radians(eps)
    return np.degrees(np.arctan2(np.sin(l)*np.cos(e)-np.tan(b)*np.sin(e),np.cos(l)))%360
def audit(res):
    n=sum(len(r[1]) for r in res)
    lon=np.concatenate([r[2][:,0] for r in res]);ts=np.concatenate([r[1] for r in res])
    preds={k:np.concatenate([r[4][k] for r in res]) for k in res[0][4]}
    eps=np.concatenate([r[3] for r in res]);lat=np.concatenate([r[2][:,1] for r in res])
    shifts={'fixed':np.zeros(n),'modern':ts/Y*50.29/3600,'historical':ts/Y*.015*scale};out={}
    for name,pred in preds.items():
        out[name]={mode:[int(sum(cls(pred,badPB[None,:]+sh[:,None])==cls(lon,badPB[None,:]+sh[:,None]))),int(sum(cls(pred,PB[None,:]+sh[:,None])==cls(lon,PB[None,:]+sh[:,None])))] for mode,sh in shifts.items()}
    E=np.concatenate([np.full(len(r[1]),26.018786 if r[5]==13.1904 else 26.0388) for r in res]);U=np.concatenate([np.full(len(r[1]),r[5]) for r in res])
    ph=2*np.pi*(ts+E)/27.212224;bt=-np.degrees(np.arcsin(np.sin(np.radians(5.145))*np.sin(ph-np.radians([lunar(t+u)*scale for t,u in zip(ts,U)]))))
    betas={'zero':np.zeros(n),'mean_node':-5.145*np.sin(ph),'node_lunar':bt,'true':lat};rp0=ra(lon,lat,eps);rapal={}
    for k,beta in betas.items():
        rp=ra(preds['corrected_all/india'],beta,eps)
        rapal[k]=[int(sum(cls(rp,ra(P[None,:]+shifts['modern'][:,None],0,eps[:,None]))==cls(rp0,ra(P[None,:]+shifts['modern'][:,None],0,eps[:,None])))) for P in [badPB,PB]]
    return dict(n=n,rmse={k:stats(wrap(pred-lon)) for k,pred in preds.items()},audit=out,ra=rapal,truth_changed=int(sum(cls(lon,badPB)!=cls(lon,PB))),prediction_changed=int(sum(cls(preds['corrected_all/india'],badPB)!=cls(preds['corrected_all/india'],PB))))
def dynamic(rs):
    nv=np.concatenate([np.full(len(r[1]),r[0]) for r in rs]);lv=np.concatenate([r[2][:,0] for r in rs]);hp=np.concatenate([r[4]['corrected_all/india'] for r in rs])
    dr=np.array([(winter(int(N))[1]-3151075)/10000 for N in nv]);dr0=np.array([(winter(int(N),False)[1]-3151075)/10000 for N in nv]);CN=np.array([winter(int(N))[2]/10000 for N in nv])
    winter_y=(-h(-r0,rr))%C;pr=(r0+ri((p[0]-winter_y)%C,rr)+np.arange(12)*C/12)%C;dyn={}
    for name,b in [('mansion',rb),('palace',pr)]:
        native=(270+h(b[None,:]-r0-dr[:,None],rr)*scale)%360
        fixed=(270+h(b[None,:]-r0-dr0[:,None],rr)*scale)%360
        generated=(270+h(b[None,:]-r0-dr[:,None],gen)*scale)%360
        scaled=(270+h(b[None,:]-r0-dr[:,None]*C/CN[:,None],rr)*scale)%360
        dyn[name]={k:dict(boundary_deg=stats(wrap(a-native)),truth_label_changes=int(sum(cls(lv,a)!=cls(lv,native))),model_match=int(sum(cls(hp,a)==cls(lv,a)))) for k,a in [('fixed_C',fixed),('generated_rate',generated),('rescale_drift_only',scaled)]}
        dyn[name]['native']=dict(model_match=int(sum(cls(hp,native)==cls(lv,native))))
    return dict(n=len(nv),results=dyn)
if __name__=='__main__':
    Ns=[0,19,313,166,319,95,241,47,287,62,222]
    res=[sample(N,r,u) for N in Ns for r,u in [(20.185,13.1904),(20.205,13.0205)]]
    print(json.dumps(dict(rate=stats(gen-rr),source=basecheck(rr),generated=basecheck(gen),century=[(n,winter(n),winter(n,False)) for n in [-500,-319,-222,-100,-99,0,99,100,222,319,500]],audit=audit(res[:18]),dynamic=dynamic(res)),indent=2))
