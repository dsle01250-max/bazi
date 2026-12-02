# GZ518 actual Python experiments (merged blocks). No original manuscript substitutions.
import swisseph as s, numpy as np, math
from scipy.optimize import brentq
from fractions import Fraction as F
U=10100; S=3688970; Y=S/U; C=F("3689088.99")
T={
"木":((205,160.2563),([17.0825,34.165,51.25,68.3325,85.415,102.5,119.5825,136.665,153.75,170.8325,187.905,205],[111,106,88,82,41,26,-26,-84,-50,-128,-81,-81],[0,1.895,3.175,5.205,6.605,7.305,7.75,7.305,5.87,5.005,1.38,1.38]),([13.355,26.71,40.0625,53.4175,66.775,80.1275,93.485,106.835,120.19,133.545,146.90,160.3563],[68,127,138,120,60,30,11,7,-7,-199,-195,-179],[0,.91,2.60,4.12,6.31,7.11,7.51,7.655,7.145,7.65,4.995,2.59])),
"土":((182.6381,182.6381),([15.22,30.2275,45.6575,60.875,76.90,91.315,106.5325,121.5525,136.97,152.19,167.41,182.6281],[67,85,111,144,79,23,-23,-79,-144,-111,-85,-67],[0,1.02,2.31,4,6.19,7.39,7.74,7.39,6.19,4,2.31,1.02]),([15.22,30.2275,45.6575,60.875,76.90,91.315,106.5325,121.5525,136.97,152.19,167.41,182.6281],[198,148,130,33,-23,-13,-10,-4,-105,-111,-118,-125],[0,3.01,5.26,7.24,7.74,7.39,7.19,7.04,6.98,5.38,3.69,1.]))}
star={"木":(F("4028587.756"),F("98.95"),s.JUPITER),"土":(F("3818608.35"),F("100.11"),s.SATURN)}
patch={"木":{0:{2:3.70},1:{8:7.75,11:2.39}},"土":{0:{},1:{11:1.90}}}
def grid(n,side,mode):
    lim=T[n][0][side]
    e,r,b=map(lambda a:np.array(a,dtype=float),T[n][side+1])
    if mode=="equal":e=np.linspace(lim/12,lim,12)
    return e,r,b
def corr(n,x,mode):
    gr,variant=mode.split("/")
    side=int(x>=T[n][0][0]);u=x-(T[n][0][0] if side else 0)
    e,r,b=grid(n,side,gr)
    if variant in ("patch","patch5"):
        for i,v in patch[n][side].items():b[i]=v
        if variant=="patch5" and n=="木" and side==0:b[10]=2.79
    if variant=="interp":
        val=np.interp(u,np.r_[0,e],np.r_[b,0])
    else:
        j=min(np.searchsorted(e,u,side='right'),11)
        st=0 if j==0 else e[j-1]
        val=b[j]+(u-st)*r[j]/1000
    return (-1 if side else 1)*val
modes=[g+"/"+m for g in ["equal","literal"] for m in ["raw","patch","patch5","interp"]]
def solar(d,tail=946785.15):
    a=897699.5/U;b=tail/U;k=24543/U;x=d%(2*(a+b))
    if x<a:return k*(2*x/a-(x/a)**2)
    if x<a+b:return k*(1-((x-a)/b)**2)
    if x<a+2*b:
        u=(x-a-b)/b;return -k*(2*u-u*u)
    u=(x-a-2*b)/a;return -k*(1-u*u)
off=114.35/360
def W(y):
    a=716497+y-1001;w=F(a*S,U)%60
    ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==math.floor(w)]
    if len(ds)!=1:return None
    return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(w%1)
def conj(t,pl):return (s.calc_ut(t,pl,s.FLG_MOSEPH)[0][0]-s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]+180)%360-180
def nearroot(t,pl):
    for j in range(-45,45):
        a,b=t+j,t+j+1;f,g=conj(a,pl),conj(b,pl)
        if f*g<=0 and abs(f-g)<180:return brentq(lambda z:conj(z,pl),a,b)
    return None
rows=[]
for y in range(985,1041):
    a=716497+y-1001;w=W(y)
    if w is None: print("skip",y);continue
    for n,(p,r,pl) in star.items():
        d=float((-a*S%p)/U)
        if not 0<=d<Y:continue
        truth=nearroot(w+d,pl)
        assert truth is not None
        x=(d-float((a*r%C)/U))%float(C/U)
        row=dict(y=y,n=n,d=d,x=x,delta=truth-w-d,base=d)
        for m in modes:
            f=corr(n,x,m);row[m]=f-solar(d+f)-row["delta"]
        rows.append(row)
assert len(rows)==105
for n in star:
    for name,filter_ in [('prior',lambda y:1001<=y<=1023),('early',lambda y:y<1001),('late',lambda y:y>1023),('hold',lambda y:y<1001 or y>1023)]:
        rr=[r for r in rows if r['n']==n and filter_(r['y'])]
        print(n,name,len(rr), 'meanonly', np.mean([abs(r['delta']) for r in rr]), [(m, round(np.mean([abs(r[m]) for r in rr]),9),round(np.mean([r[m] for r in rr]),9)) for m in modes])
for n in star:
    for side in (0,1):
        for gr in ("equal","literal"):
            e,r,b=grid(n,side,gr);w=np.diff(np.r_[0,e]);vals=[]
            for m in ("raw","patch","patch5"):
                bb=b.copy()
                if m!="raw":
                    for i,v in patch[n][side].items():bb[i]=v
                    if m=="patch5" and n=="木" and side==0:bb[10]=2.79
                err=bb+w*r/1000-np.r_[bb[1:],0]
                vals.append((m,float(np.mean(abs(err))),int(sum(abs(err)<=.02))))
            print(n,side,gr,vals)
for n in star:
    rr=[r for r in rows if r['n']==n and not 1001<=r['y']<=1023]
    for m in modes[1:4]:
        dr=np.array([abs(r[m])-abs(r['equal/raw']) for r in rr])
        changed=np.array([abs(r[m]-r['equal/raw'])>1e-10 for r in rr])
        print(n,m,'changed',sum(changed),'improve',sum(dr<-1e-10),'worse',sum(dr>1e-10),'changedMeanDiff',dr[changed].mean() if any(changed) else 0)
    for side,patches in patch[n].items():
        for j in patches:
            rr2=[r for r in rr if int(r['x']>=T[n][0][0])==side and min(int((r['x']-(T[n][0][0] if side else 0))/(T[n][0][side]/12)),11)==j]
            print('node',n,side,j+1,[(r['y'],round(r['equal/raw'],6),round(r['equal/patch'],6)) for r in rr2])
Dtab={"木":([17.5,81,33.5,27,41,40.5,27,23.5,80.5,17.3701],[3.5,15,4,0,-5.75,-5.75,0,3.5,15.63,2.4956],[2.5,15,3,0,1.5,1.46,0,2.63,11,2.5258]),"土":([19,65.5,19,37,49.045,49.04,37,19,64.5,19],[2.055,6.56,.88,0,-3.07,-3.07,0,.88,6.56,1.0405],[1.10,3.65,.58,0,1.14,1.14,0,.48,3.65,1.1059])}
def point(n,d,l,x,j,m):
    f=corr(n,x,m); b=d+f; q=solar(b,946785.5)
    gate=j in [0,1,9,10]
    if n=="木":k=.2 if j==0 else (.2 if q>=0 else .25) if j==1 else (.25 if q>=0 else .2) if j==9 else .25
    else:k=(.1 if q>=0 else .13) if j==1 else (.13 if q>=0 else .1) if j==9 else .13
    return b-(q if gate else 0),l+f-(k*q if gate else 0)
def phaseanchor(n,y):
    p,r,pl=star[n];a=716497+y-1001;d=float((-a*S%p)/U)
    return None if d>=Y else (y,d,(d-float((a*r%C)/U))%float(C/U))
for n in star:
    aa=[phaseanchor(n,y) for y in range(1001,1027)];aa=[a for a in aa if a]
    for variant in ("raw","closure"):
        for m in ("equal/raw","equal/patch","equal/patch5","equal/interp"):
            for sign in ([False,True] if n=="木" else [False]):
                out=[]; wrong=0;leave=0;nonpositive=0
                for a,b in zip(aa,aa[1:]):
                    if a[0]>1023:continue
                    y,d,x=a;l=d;pts=[point(n,d,l,x,0,m)]
                    dd,dl,dx=map(list,Dtab[n])
                    if variant=="closure":
                        if n=="木":dd[7]+=10
                        dl[9]+=1
                    if sign:dx[4]*=-1;dx[5]*=-1
                    for i in range(10):
                        d+=dd[i];l+=dl[i];x=(x+dx[i])%float(C/U)
                        pts.append(point(n,d,l,x,i+1,m))
                    nt,nl=point(n,b[1],b[1],b[2],0,m)
                    out.append([pts[-1][0]-nt-(b[0]-y)*Y,(pts[-1][1]-nl+float(C/U)/2)%float(C/U)-float(C/U)/2])
                    for i in range(10):
                        dt=pts[i+1][0]-pts[i][0];g=pts[i+1][1]-pts[i][1]
                        nonpositive+=dt<=0
                        if dl[i]==0:leave+=abs(g)>1e-8
                        else:wrong+=np.sign(g)!=np.sign(dl[i])
                print(n,variant,m,sign,len(out),np.mean(abs(np.array(out)),axis=0),nonpositive,leave,wrong)
# Original values not changed. GZ505 uses .15 solar limit; GZ514 conditional assembly .50.
# Literal-grid interpolation uses np.interp edge clamping; slope model extrapolates last row within chosen half.
# No original fixed-point implementation, no absolute historical planetary longitude validation.
