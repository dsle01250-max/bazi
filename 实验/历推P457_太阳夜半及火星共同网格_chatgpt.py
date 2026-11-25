"""P457: actual Python core (Swiss 2.10.03 Moshier), packaged from executed notebook.
No fitting. Term-anchor resets in every branch; raw integral residual scored separately.
Save standalone output via stdout; packaging not independently run."""
import numpy as np, math, json
import swisseph as swe
from bisect import bisect_right
from scipy.optimize import brentq
U,S,N0=3040,1110343,96961740
Y=S/U; C=4441519/12160; fac=360/C; D0=N0*S//U
jd0=swe.julday(723,12,18,0,swe.JUL_CAL)-108.95/360
A=np.array([0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0],float)
kn=np.arange(25)*Y/24+A/U; H=np.diff(kn); E=-np.diff(A); R=E/H
M=(E+np.roll(E,-1))/(H+np.roll(H,-1)); d=R-np.roll(R,-1); k=-2*d/(H+np.roll(H,-1)); v=M+d
special=np.arange(5,24,6)
for i in special:v[i]=M[i-1];k[i]=-d[i-1]/H[i]
va=R-k*H/2
modes=['linear','new_raw','old_half','area','night0','night1','nightmid','nightmid_balanced','term_mid100']
def phase(t):
    n=N0+int((t-jd0)/Y)
    winter=lambda n:jd0+(n*S//U-D0)+(n*S%U)/U
    while t<winter(n):n-=1
    while t>=winter(n+1):n+=1
    return t-winter(n),winter(n)
def rnd(x):return np.sign(x)*np.floor(abs(x)*100+.5)/100
def integral(i,h,w,mode):
    if mode=='linear':return R[i]*h
    if mode=='new_raw':return v[i]*h+k[i]*h*h/2
    if mode=='old_half':return v[i]*h+k[i]*h*h/4
    if mode=='area':return va[i]*h+k[i]*h*h/2
    if mode=='term_mid100':
        n=int(h);tail=h-n
        return sum(rnd(va[i]+k[i]*(j+.5)) for j in range(n))+tail*rnd(va[i]+k[i]*(n+.5))
    offset=(w+kn[i]-jd0)%1
    cuts=[0]+[1-offset+j for j in range(17) if 1-offset+j<h]+[h]
    total=0.
    for j,(l,r) in enumerate(zip(cuts,cuts[1:])):
        x=j+.5 if mode=='night0' else j-.5 if mode=='night1' else j+.5-offset
        total+=(r-l)*rnd(va[i]+k[i]*x)
    return total
def sol(t,mode):
    p,w=phase(t);i=min(23,bisect_right(kn,p)-1);h=p-kn[i]
    if mode=='nightmid_balanced':
        integ=integral(i,h,w,'nightmid');total=integral(i,H[i],w,'nightmid')
        val=integ+(E[i]-total)*h/H[i]
    else:val=integral(i,h,w,mode)
    return (A[i]-val)/U
def sun(t,mode):return (270+360*(phase(t)[0]-sol(t,mode))/Y)%360
rs=np.array([1237,1143,991,781,513,187]);T=(S+32.02)/U;Q=T/4;L=T/24
c=2*rs[1]-rs[0]-rs[2]; B=np.r_[0,(rs[:4]+rs[1:5])/2+c/4,0,0];B[0]=2*rs[0]-B[1];B[5]=2*rs[4]-B[4];B[6]=2*rs[5]-B[5]
def prog(x):
    x=np.asarray(x)%T;i=np.floor(x/Q).astype(int);zz=x-i*Q;zz=np.where(i%2,Q-zz,zz);j=np.minimum(5,np.floor(zz/L).astype(int));u=(zz-j*L)/L
    return (np.r_[0,np.cumsum(rs)][j]+B[j]*u+(B[j+1]-B[j])*u*u/2)*np.where(i<2,1,-1)
def g(a,b=0):return a+b/760
D=np.array([g(71,735),214,60,13,31,31,13,60,214,g(71,736)])
V=np.array([g(54,735),136,25,0,-g(8,473),-g(8,473),0,25,136,g(54,736)])
Ls=np.array([g(38,201),g(113,596),g(31,685),g(6,693),g(16,367),g(16,367),g(6,693),g(31,685),g(113,596),g(38,201)])
K=np.array([127/30,127/30,203/54,203/54,203/48,203/48,203/48,203/54,203/54,127/30,127/30])/760
cum=lambda a:np.r_[0,np.cumsum(a)]
def events(mode):
    ev=[]
    for n in range(N0-3,N0+102):
        dn=n*S//U;P=(237100386-(dn*304000)%237100386)/304000;O=(n*3202%111037975)/304000
        if P>=(n+1)*S//U-dn:continue
        x=P-O;cc=prog(x)*K[0];tc=jd0+dn-D0+P+cc;s=sol(tc,mode);t=tc+s
        ev.append((n,t,x+cc+s,x))
    return ev
def stages(x):
    delta=np.diff(prog(x+cum(Ls))*K);dd=D+delta;aa=V+np.where(V!=0,delta,0);aa[2]+=delta[3];aa[7]+=delta[6]
    return dd,aa
ev={m:events(m) for m in modes}
sel=[i for i,(a,b) in enumerate(zip(ev['linear'],ev['linear'][1:])) if a[1]>=swe.julday(724,1,1,0,swe.JUL_CAL) and b[1]<swe.julday(820,1,1,0,swe.JUL_CAL)]
assert len(sel)==44
flags=swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED
def pos(t,p):return swe.calc_ut(float(t),p,flags)[0]
def wrap(x):return (x+180)%360-180
def roots(f,a,b,angular=False):
    x=np.r_[np.arange(a,b,2.),b];y=[f(t) for t in x]
    return [brentq(f,l,r,xtol=1e-8) for l,r,fl,fr in zip(x[:-1],x[1:],y[:-1],y[1:]) if fl*fr<0 and (not angular or abs(fl-fr)<180)]
modern=[]
for i in sel:
    a,b=ev['linear'][i][1],ev['linear'][i+1][1]
    l,r=roots(lambda t:pos(t,swe.MARS)[3],a,b)
    modern.append([l,r,-wrap(pos(r,swe.MARS)[0]-pos(l,swe.MARS)[0])])
modern=np.array(modern)
grid=[];allrows=[]
for j,i in enumerate(sel):
    models={m:stages(ev[m][i][2]) for m in modes}
    starts={m:ev[m][i][1] for m in modes}
    ends={m:min(ev[m][i+1][1],starts[m]+sum(models[m][0])) for m in modes}
    z=np.arange(starts['linear'],ev['linear'][i+1][1],5.)
    z=z[(z>=max(starts.values()))&(z<min(ends.values()))]
    grid.extend(z)
    true=np.array([pos(t,swe.MARS)[0] for t in z]);truesun=np.array([pos(t,swe.SUN)[0] for t in z])
    for m in modes:
        t=starts[m];dd,aa=models[m];B1=cum(dd);A1=cum(aa);u=z-t;ix=np.searchsorted(B1,u,side='right')-1
        mp=sun(t,m)+fac*(A1[ix]+aa[ix]*(u-B1[ix])/dd[ix])
        sp=np.array([sun(ti,m) for ti in z])
        allrows.append(dict(id=j+1,mode=m,n=len(z),start=float(t),startdiff=float(t-starts['linear']),timeclose=float(sum(dd)-(ev[m][i+1][1]-t)),arcclose=float(wrap(sun(t,m)+sum(aa)*fac-sun(ev[m][i+1][1],m))),strict=float(dd[4]+dd[5]),arc=float(-sum(aa[4:6])*fac),modernD=float(modern[j,1]-modern[j,0]),modernA=float(modern[j,2]),marsSum=float(sum(abs(wrap(mp-true)))),sunSum=float(sum(abs(wrap(sp-truesun)))),marsSq=float(sum(wrap(mp-true)**2)),invalid=bool(np.any(dd<=0) or np.any(aa*V<0))))
def agg(m):
    r=[a for a in allrows if a['mode']==m];v=lambda k:np.array([a[k] for a in r]);n=sum(v('n'))
    return dict(n=int(n),invalid=int(sum(v('invalid'))),sunMAE=float(sum(v('sunSum'))/n),marsMAE=float(sum(v('marsSum'))/n),marsRMSE=float(np.sqrt(sum(v('marsSq'))/n)),timeclose=float(np.mean(abs(v('timeclose')))),arcclose=float(np.mean(abs(v('arcclose')))),startdiffMAE=float(np.mean(abs(v('startdiff')))),startdiffMax=float(max(abs(v('startdiff')))),strictMAE=float(np.mean(abs(v('strict')-v('modernD')))),arcMAE=float(np.mean(abs(v('arc')-v('modernA')))),corr=float(np.corrcoef(v('strict'),v('arc'))[0,1]))
summary={m:agg(m) for m in modes}
resid={}
for m in modes:
    rr=[]
    for n in range(N0+1,N0+97):
        w=jd0+(n*S//U-D0)+(n*S%U)/U
        for i in range(24):
            a=integral(i,H[i],w,m) if m!='nightmid_balanced' else E[i]
            rr.append(a-E[i])
    a=np.array(rr).reshape(-1,24)
    resid[m]={'n':int(a.size),'max':float(np.max(abs(a))),'meanAbs':float(np.mean(abs(a))),'annualMax':float(np.max(abs(a.sum(1)))),'annualMean':float(np.mean(a.sum(1)))}
errs=[];bounds=[];phase_err=[]
for n in range(N0+1,N0+97):
    w=jd0+(n*S//U-D0)+(n*S%U)/U
    for i in range(24):
        f=(w+kn[i]-jd0)%1;h=H[i];b=(f+h)%1
        cuts=[0]+[1-f+j for j in range(17) if 1-f+j<h]+[h]
        unrounded=sum((r-l)*(va[i]+k[i]*(j+.5-f)) for j,(l,r) in enumerate(zip(cuts,cuts[1:])))
        predicted=k[i]*(b*(1-b)-f*(1-f))/2
        errs.append(unrounded-E[i]-predicted);bounds.append(abs(unrounded-E[i]));phase_err.append(abs(integral(i,h,w,'nightmid')-unrounded))
print(json.dumps({'summary':summary,'resid':resid,'identity':{'max_residual':float(max(abs(np.array(errs)))),'max_partial_error':float(max(bounds)),'max_rounding_effect':float(max(phase_err)),'bound':float(max(abs(k))/8),'combined_bound':float(max(abs(k)/8+.005*H))},'rows':allrows},indent=2))
