# P310 reproduction. Python 3, pyswisseph 2.10.03, scipy.
from fractions import Fraction as F
from collections import Counter
from math import gcd
import swisseph as s
from scipy.optimize import brentq
for q in range(144):
    z,r=divmod(q,12); x=F(5*(2*r+1),4)
    D=(z+r)%12
    assert int(((30*z+12*x)%360)//30)==D
    assert (D-r)%12==z
assert sum(q%12==(q//12+q%12)%12 for q in range(144))==12
assert 12*F(305,60)==61
joint={k:Counter() for k in ['D9_D12','D9_A','A_D12','D1_D9_D12']}
for j in range(432):
    lam=F(5*(2*j+1),12)
    z=int(lam//30); r=int((lam%30)//F(5,2)); h=int(lam//F(10,3))%12; d=(z+r)%12
    for k,v in [('D9_D12',(h,d)),('D9_A',(h,r)),('A_D12',(r,d)),('D1_D9_D12',(z,h,d))]:
        joint[k][v]+=1
assert [len(v) for v in joint.values()]==[144,72,144,216]
print('joint', {k:(len(v),dict(Counter(v.values()))) for k,v in joint.items()})
t1=[(1,13),(1,26),(2,9),(2,22),(3,5),(3,18),(4,1),(4,14),(4,27),(5,10),(5,23),(6,6),(6,19),(7,2),(7,15),(1,30)]
t6=[(6,13),(6,26),(7,9),(7,22),(8,5),(8,18),(9,1),(9,14),(9,27),(10,10),(10,23),(11,6),(11,19),(12,2),(12,15),(3,3),(6,30)]
for m,tab,days in [(1,t1,[*range(1,16),30]),(6,t6,[*range(1,16),21,30])]:
    for d,(z,x) in zip(days,tab):
        y=(30*(m-1)+13*d-1)%360+1
        assert ((y-1)//30+1,(y-1)%30+1)==(z,x)
assert gcd(13,360)==1 and all((277*(13*n%360))%360==n for n in range(360))
assert sum(12*n%360==13*n%360 for n in range(360))==1
s.set_sid_mode(s.SIDM_LAHIRI)
flags=s.FLG_MOSEPH|s.FLG_SIDEREAL|s.FLG_SPEED
def moon(t):
    x,fl=s.calc_ut(t,s.MOON,flags)
    assert fl&s.FLG_MOSEPH
    return x[0]
start=s.julday(1987,1,1,12)
rows=[]
for d in range(365):
    t=start+d; lon=moon(t); i=int(lon/(40/3)); p=lon-i*(40/3)
    def delta(u):return (moon(u)-lon+180)%360-180
    a=brentq(lambda u:delta(u)+p,t-2,t,xtol=1e-9)
    b=brentq(lambda u:delta(u)-(40/3-p),t-2,t+2,xtol=1e-9)
    fl=p/(40/3); ft=(t-a)/(b-a)
    A=int((60*i+60*fl)*4/45)%12
    T=int((60*i+60*ft)*4/45)%12
    R=int((60*i+60*(t-a))*4/45)%12
    D=(int(lon//30)+int((lon%30)//2.5))%12
    rows.append((d,i,lon,A,T,R,D,ft,fl,b-a,t-a))
counts=[sum(x[a]==x[b] for x in rows) for a,b in [(3,4),(3,5),(4,5),(3,6)]]
print(s.version,len(rows),counts)
assert counts==[362,286,285,32]
print('examples',next(x for x in rows if x[3]!=x[4]),next(x for x in rows if x[3]!=x[5]))
