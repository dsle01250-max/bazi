# Actual Python GZ505; continuous solar approximation, NOT full original fixed-point algorithm.
import swisseph as s, numpy as np, math
from scipy.optimize import brentq
from fractions import Fraction as F
U=10100;S=3688970;Y=S/U;A=716503
C70=F("3689808.99");C68=F("3689088.99")
K=F(24543,U);l1=F("897699.50")/U;l2=F("946785.15")/U
T={
"木":((205,160.2563),
 ([17.0825,34.165,51.25,68.3325,85.415,102.5,119.5825,136.665,153.75,170.8325,187.905,205],
 [111,106,88,82,41,26,-26,-84,-50,-128,-81,-81],
 [0,1.895,3.175,5.205,6.605,7.305,7.75,7.305,5.87,5.005,1.38,1.38]),
 ([13.355,26.71,40.0625,53.4175,66.775,80.1275,93.485,106.835,120.19,133.545,146.90,160.3563],
 [68,127,138,120,60,30,11,7,-7,-199,-195,-179],
 [0,.91,2.60,4.12,6.31,7.11,7.51,7.655,7.145,7.65,4.995,2.59])),
"土":((182.6381,182.6381),
 ([15.22,30.2275,45.6575,60.875,76.90,91.315,106.5325,121.5525,136.97,152.19,167.41,182.6281],
 [67,85,111,144,79,23,-23,-79,-144,-111,-85,-67],
 [0,1.02,2.31,4,6.19,7.39,7.74,7.39,6.19,4,2.31,1.02]),
 ([15.22,30.2275,45.6575,60.875,76.90,91.315,106.5325,121.5525,136.97,152.19,167.41,182.6281],
 [198,148,130,33,-23,-13,-10,-4,-105,-111,-118,-125],
 [0,3.01,5.26,7.24,7.74,7.39,7.19,7.04,6.98,5.38,3.69,1.])),
}
star={"木":(F("4028587.756"),F("98.95"),s.JUPITER),"土":(F("3818608.35"),F("100.11"),s.SATURN)}
def correction(n,x,grid="equal"):
    limits,up,dn=T[n];side=0 if x<limits[0] else 1
    q=x-(limits[0] if side else 0);end,r,b=(up,dn)[side]
    if grid=="equal": end=np.linspace(limits[side]/12,limits[side],12)
    j=min(np.searchsorted(end,q,side='right'),11);start=0 if j==0 else end[j-1]
    return (-1 if side else 1)*(b[j]+(q-start)*r[j]/1000)
for n in T:
    for grid in ["literal","equal"]:
        for side in [0,1]:
            lim,up,dn=T[n];e,r,b=(up,dn)[side]
            if grid=="equal":e=np.linspace(lim[side]/12,lim[side],12)
            lens=np.diff([0,*e]);pred=np.array(b)+lens*np.array(r)/1000
            err=pred-np.r_[b[1:],0]
            print(n,grid,side,np.round(err,4),np.mean(abs(err)),max(abs(err)))
lim,up,dn=T["土"];e=np.linspace(lim[0]/12,lim[0],12)
rates=np.array(up[1]);base=np.array(up[2]);steps=np.diff([0,*e])
for f in [100,1000,10000]:
    v=base+steps*rates/f-np.r_[base[1:],0]
    print(f,np.mean(abs(v)),np.max(abs(v)))
for C in [C70,C68]:
    print("C",float(C/U), "endpoints", [float(C/U)-x for x in [365.2563,2*182.6281,2*182.6381]])
print("solar closure", 2*(F("897699.50")+F("946785.50"))-S, 2*(F("897699.50")+F("946785.15"))-S)
def solar(d):
    a=float(l1);b=float(l2);k=float(K);x=d%(2*(a+b))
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
def mean(a,p):return float((-a*S%p)/U)
def ph(a,d,C):return float((a*d%C)/U)
def wmod(x):return (x+180)%360-180
def conj(t,pl):return wmod(s.calc_ut(t,pl,s.FLG_MOSEPH)[0][0]-s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0])
def nearroot(t,pl):
    for j in range(-45,45):
        a,b=t+j,t+j+1;f,g=conj(a,pl),conj(b,pl)
        if f*g<=0 and abs(f-g)<180:return brentq(lambda z:conj(z,pl),a,b)
    return None
def getrows(years):
    out=[]
    for y in years:
        a=716497+y-1001;w=W(y)
        if w is None:print("skip",y);continue
        for n,(p,r,pl) in star.items():
            d=mean(a,p)
            if not 0<=d<Y:continue
            truth=nearroot(w+d,pl);assert truth is not None
            row={"y":y,"n":n,"d":d,"delta":truth-w-d}
            for label,C in [("70",C70),("68",C68)]:
                for mode in ["raw","minus","reverse"]:
                    f=ph(a,r,C);x={"raw":f,"minus":d-f,"reverse":f-d}[mode]%float(C/U)
                    if x>sum(T[n][0]):
                        row[label+mode]=np.nan;row[label+mode+"s"]=np.nan;continue
                    cor=correction(n,x);row[label+mode]=cor;row[label+mode+"s"]=cor-solar(d+cor)
                    if y==1007:print(n,label,mode,x,cor,solar(d+cor),row["delta"],cor-solar(d+cor)-row["delta"])
            out.append(row)
    return out
rows=getrows(range(1001,1024))
for n in star:
    r=[x for x in rows if x["n"]==n]
    print(n,len(r),"years",[x["y"] for x in r],"baseline",np.mean([abs(x["delta"]) for x in r]))
    for label in ["70","68"]:
        for mode in ["raw","minus","reverse"]:
            k=label+mode
            print(k,np.nanmean([abs(x[k]-x["delta"]) for x in r]),np.nanmean([abs(x[k+"s"]-x["delta"]) for x in r]),"n",sum(np.isfinite(x[k]) for x in r))
for row in rows:
    if row['y']==1007:
        w=W(1007);d=row['d']
        print(row['n'],s.revjul(w+d+off,s.JUL_CAL),s.revjul(w+d+row['delta']+off,s.JUL_CAL))
        for label in ['70minuss','68minuss','70raws','68raws']:
            print(label,s.revjul(w+d+row[label]+off,s.JUL_CAL))
# Actual N21 Jupiter/22 Saturn; 70 corrected minus+solar MAE .9593672/1.1567717d;
# 68 .9492815/1.1153954d; mean only 4.0375388/5.3428785d.
# Table anomalies retained, equal segment grid from text upper/lower limits, 1001–1023 not a historical promulgated ephemeris.
