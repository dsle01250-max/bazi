# P327 modern pressure test, not reconstructed original Qintian tables
import swisseph as swe
import numpy as np
F=13500; Y=4930801/F; M=398663/F; S=4930961.24/F; H=181.8682
d=np.array([7740,6069,4572,3250,1977,660,-660,-1977,-3250,-4572,-6069,-7740])
p=np.r_[0,np.cumsum(d)]
assert p.tolist()==[0,7740,13809,18381,21631,23608,24268,23608,21631,18381,13809,7740,0]
nodes=np.r_[p[:-1],-p[:-1],0]/F
Yq=262976040/720000; J0=2072048; A=72698457*262976040
frac=(A%720000)/720000
t0=J0-.5+frac-114.3/360
def lon(t): return swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
def wrap(a): return (a+180)%360-180
def corr(u,kind):
    if kind=="plain": return 0.
    if kind=="table": return np.interp(u*24,np.arange(25),nodes)
    if kind=="half-jiao":
        z=u*Y; a=z if z<=H else z-H
        return (1 if z<=H else -1)*a*(H-a)/3435
    if kind=="normalized":
        a=(u%0.5)*2*H
        return (1 if u<.5 else -1)*a*(H-a)/3435
    raise ValueError(kind)
print(swe.version,Y,M,S,Y/2,p[6]/F,H**2/(4*3435))
for kind in ['plain','table','half-jiao','normalized']:
    errs=[]
    for yr in [-1,0,1]:
        a0=t0+yr*Yq; l0=lon(a0)
        for v in range(366):
            errs.append(corr((v/Yq)%1,kind)*360/Yq-wrap(lon(a0+v)-l0-360*v/Yq))
    print(kind,len(errs),np.mean(np.abs(errs)),np.max(np.abs(errs)))
N=72698452; Y100=262976040; HP=287197606; LP=262976178
q,r=divmod(N*Y100,HP)
assert (q,r)==(66567236,203853064)
for delta in [23221566,24221566]:
    rem=((q+1)*delta)%LP
    print(q,r,delta,rem,rem/720000)
assert ((q+1)*24221566)%LP==26165406
assert ((q+1)*23221566)%LP==212078724
a=26165406/720000; width=17.0833
print((HP-r)/720000,a,3.70+1.50*(a-2*width)/width)
x=119.647
print("table at x",corr(x/Yq,"table"),"raw formula",x*(H-x)/3435,"wrong half year",x*(Y/2-x)/3435)
print("seam",Y-2*H,corr(0.999999999,"half-jiao"))
