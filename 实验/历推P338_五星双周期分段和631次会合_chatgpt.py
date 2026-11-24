# P338 core algorithms; saved version not separately executed
from decimal import Decimal as D
import numpy as np
import swisseph as swe
from scipy.optimize import brentq
N=D(376199775); C=D('365.2575'); Y=D('365.2425')
rows=[
('木',3988800,'43312964.865',118582,1179726,18999481,2432301,'5382572.215'),
('火',7799290,'6869580.43','18807.5',567545,5472938,2401400,'3845789.35'),
('土',3780916,'107478845.66',294255,175643,52240561,2064734,'106003799.02'),
('金',5839026,3652575,10000,5716330,119639,2379415,104189),
('水',1158760,3652575,10000,700437,2055161,303212,2039711)]
segments={
'木':[(16.86,3.86,2.93),(28,6.11,4.64),(28,5.51,4.19),(28,4.31,3.28),(28,1.91,1.45),(24,0,0),(46.58,-4.88125,.32875)],
'火':[(69,50,46.50),(59,41.80,38.87),(57,39.08,36.34),(53,34.16,31.77),(47,27.04,25.15),(39,17.72,16.48),(29,6.20,5.77),(8,0,0),(28.9645,-8.65675,6.46325)],
'土':[(20.40,2.40,1.49),(31,3.40,2.11),(29,2.75,1.71),(26,1.50,.83),(30,0,0),(52.6458,-3.62545,.28455)],
'金':[(39,49.50,47.64),(52,65.50,63.04),(49,61,58.71),(42,50.25,48.36),(39,42.50,40.90),(33,27,25.99),(16,4.25,4.09),(5,0,0),(10.9531,-3.6987,1.5913),(6,-4.35,1.63)],
'水':[(17.75,34.25,29.08),(15,21.38,18.16),(12,10.12,8.59),(2,0,0),(11.188,-7.812,2.108)]}
for name,*r in rows:
    S,L,R,A,B,a,b=map(lambda x:D(str(x)),r)
    assert (N+A)%S==a and (N+B)%L==b
    t,p,l=[2*sum(D(str(z[i])) for z in segments[name]) for i in range(3)]
    h=S-a
    print(name,h/10000,((N+B+h)%L)/R,t,p,l,t-S/10000,L/R-C,l-S/R)
j0=2188925.56-116.4/360
end=j0+103*365.2425
ts=np.arange(j0,end+4,4)
flag=swe.FLG_MOSEPH
sun=np.array([swe.calc_ut(float(t),swe.SUN,flag)[0][0] for t in ts])
for name,planet,S in zip('木火土金水',[swe.JUPITER,swe.MARS,swe.SATURN,swe.VENUS,swe.MERCURY],[398.88,779.929,378.0916,583.9026,115.876]):
    pos=np.array([swe.calc_ut(float(t),planet,flag)[0][0] for t in ts])
    diff=np.sin(np.deg2rad(pos-sun))
    roots=[]
    def fun(t):
        return np.sin(np.deg2rad(swe.calc_ut(t,planet,flag)[0][0]-swe.calc_ut(t,swe.SUN,flag)[0][0]))
    for i in np.where(diff[1:]*diff[:-1]<0)[0]:
        r=brentq(fun,ts[i],ts[i+1],xtol=1e-8)
        if r>end: continue
        a=swe.calc_ut(r,planet,flag)[0]; b=swe.calc_ut(r,swe.SUN,flag)[0]
        if np.cos(np.deg2rad(a[0]-b[0]))>0 and (name not in '金水' or a[2]>b[2]):
            roots.append(r)
    d=np.diff(roots)
    err=np.array(roots)-roots[0]-np.arange(len(roots))*S
    print(name,len(roots),d.mean(),d.min(),d.max(),np.mean(abs(err)),max(abs(err)),err[-1])
