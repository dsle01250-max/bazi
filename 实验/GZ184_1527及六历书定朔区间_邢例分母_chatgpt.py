# GZ184: standalone reproduction of the actually executed Python cell calculations.
# No modern ephemeris inputs, no fitting. Exact historical Chen-ke intervals.
from fractions import Fraction as F
import math
import numpy as np
Y,L,T=map(F,['365.2425','29.530593','27.5546'])
old=list(map(F,['55.06','20.205','13.0205','26.0388']))
def lin(fn,x):
    i=math.floor(x)
    return fn(i)+(x-i)*(fn(i+1)-fn(i))
def solar(t):
    t%=float(Y);h=float(Y)/2;sgn=1 if t<h else -1;x=t%h
    f1=lambda x:x*(5133200-(31*x+24600)*x)/1e8
    f2=lambda x:x*(4870600-(27*x+22100)*x)/1e8
    lim=88.909225 if sgn==1 else 93.712025
    f=(f1 if sgn==1 else f2) if x<=lim else (f2 if sgn==1 else f1)
    return sgn*lin(f,x if x<=lim else h-x)
def P(x):return x*(11110000-(325*x+28100)*x)/1e8
def lp(q):
    h=float(T)*12.2/2;sg=1 if q<h else -1;x=q%h
    fold=lambda x:P(min(x,h-x))
    return sg*lin(fold,x),sg*(fold(math.floor(x)+1)-fold(math.floor(x)))
def pred(year,n,sub=0,consume=False,init=False):
    N=year-1281;mid=N*(Y-F(N//100,10000)) if consume else N*Y
    ee=F('20.185') if init else old[1];aa=F('13.1904') if init else old[2]
    r=(mid+ee)%L;a=(mid+aa)%T;rel=-r+n*L
    la,delta=lp(float((a+rel)%T)*12.2)
    m=float((mid+old[0]+rel)%60)
    return (m+.082*(solar(float(rel))-la)/(1.0962375+delta-sub))%60
p1527=np.array([[15.4120,15.4046,15.4191],[44.8611,44.8471,44.8733],[14.3357,14.3166,14.3556],[43.8430,43.8211,43.8693],[13.3947,13.3738,13.4283],[42.9880,42.9722,43.0271],[12.6479,12.6438,12.6875],[42.3140,42.3218,42.3482],[11.9540,11.9707,11.9808],[41.5514,41.5728,41.5715],[11.1116,11.1345,11.1237],[40.6295,40.6507,40.6364]])
a=np.array([[pred(1527,n),pred(1527,n,.082),pred(1527,n,consume=True,init=True)] for n in range(2,14)])
e=((a-p1527+30)%60-30)*1440
print('1527 RMSE',np.sqrt(np.mean(e**2,axis=0)),'MAE',np.mean(abs(e),axis=0))
print('1527 date labels',np.floor(a).astype(int))
# Sources: Li 2011 table 1 and https://ytliu0.github.io/ChineseCalendar/MingCalendar_simp.html table 1.
data={
1531:([22,52,22,51,20,50,19,48,18,47,17,47,16],[22.931,52.605,22.154,51.590,20.937,50.220,19.491,48.814,18.211,47.714,17.330,47.076,16.902],[22.968,52.653,22.201,51.628,20.960,50.224,19.476,48.783,18.169,47.668,17.289,47.052,16.904]),
1532:([46,16,46,15,44,14,43,12,42,11,41,10],[46.716,16.435,46.034,15.517,44.899,14.213,43.519,12.839,42.218,11.681,41.253,10.931],[46.743,16.478,46.081,15.559,44.927,14.225,43.513,12.818,42.186,11.642,41.216,10.904]),
1604:([48,18,47,17,47,16],[48.447,18.190,47.939,17.622,47.204,16.677],[48.431,18.192,47.961,17.656,47.242,16.709]),
1616:([8,38,7,36,6,36,5,35,5,34,4,33],[8.699,38.111,7.533,36.988,6.481,36.035,5.680,35.384,5.078,34.740,4.354,33.911],[8.700,38.102,7.516,36.964,6.452,36.007,5.662,35.381,5.090,34.762,4.382,33.940]),
1629:([53,23,53,22,52,21,50],[53.801,23.567,53.217,22.741,52.163,21.494,50.785],[53.820,23.606,53.265,22.786,52.198,21.513,50.786]),
1639:([55,25,54,24,53,23],[55.310,25.089,54.823,24.4572,53.979,23.400],[55.303,25.105,54.857,24.4988,54.019,23.429])}
windows={
1531:[(22,1),(14,2),(3,2),(14,0),(22,2),(5,1),(11,3),(19,2),(5,0),(17,0),(7,3),(1,3),(21,2)],
1532:[(17,0),(10,1),(0,3),(12,1),(21,2),(5,0),(12,1),(20,0),(5,1),(16,1),(6,0),(22,1)],
1604:[(10,3),(4,2),(22,2),(14,3),(4,None),(16,None)],
1616:[(16,3),(2,2),(12,3),(23,3),(11,2),(0,3),(16,1),(9,0),(1,3),(17,3),(8,2),(21,3)],
1629:[(19,0),(13,2),(5,0),(17,3),(3,3),(11,3),(18,3)],
1639:[(7,1),(2,0),(19,3),(10,4),(23,2),(9,2)]}
rows=[]
for yr,(obs,d1,d2) in data.items():
    for i,(day,p1,p2,(h,k)) in enumerate(zip(obs,d1,d2,windows[yr])):
        lo=day+h/24+(k or 0)/100
        hi=day+h/24+min((k+1)/100 if k is not None else 1/24,1/24)
        rows.append((yr,i+1,lo,hi,p1,p2,pred(yr,i+2),pred(yr,i+2,.082)))
for yr in [*data,None]:
    r=np.array([x[2:] for x in rows if yr is None or x[0]==yr])
    print(yr,len(r),[(int(np.sum((r[:,i]>=r[:,0])&(r[:,i]<r[:,1]))),np.sqrt(np.mean(((r[:,i]-r[:,j])*1440)**2))) for i,j in [(2,2),(3,3),(4,2),(5,3)]])
print('minimum D1 margin',min((min(x1-lo,hi-x1)*1440,yr,i) for yr,i,lo,hi,p1,p2,x1,x2 in rows))
assert sum(lo<=x1<hi for yr,i,lo,hi,p1,p2,x1,x2 in rows)==56
assert sum(lo<=x2<hi for yr,i,lo,hi,p1,p2,x1,x2 in rows)==8
# Xing 1596 historical printed operands; exact arithmetic.
s,l,v,m=map(F,['2.400413','4.546285','1.1526','1.351258'])
for d in [v,v-F('.082')]:
    c=F('.082')*(l-s)/d
    print('Xing',float(c),float(m+c),float(c)*1440)
