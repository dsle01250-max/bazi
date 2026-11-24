# P311 reproducer, Python 3, pyswisseph 2.10.03, numpy, scipy.
from fractions import Fraction as F
from collections import Counter
import numpy as np
import swisseph as sw
from scipy.optimize import brentq
lords="火金水月日水金火木土土木"; ch="火日金水月土木"
a=[lords[(s+4*r)%12] for s in range(12) for r in range(3)]
b=[ch[q%7] for q in range(36)]
assert sum(x==y for x,y in zip(a,b))==9
assert sum((s+4*r)%12==(3*s+r)%12 for s in range(12) for r in range(3))==4
assert [sum(a[i]==ch[(i+k)%7] for i in range(36)) for k in range(7)]==[9,1,7,6,5,4,4]
cuts=sorted(set([F(30*r,12) for r in range(13)]+[F(30*r,13) for r in range(14)]))
assert len(cuts)-1==24
assert sum(v-u for u,v in zip(cuts,cuts[1:]) if int(12*(u+v)/60)%12==int(13*(u+v)/60)%12)==15
assert sum(int(13*F(5*(2*r+1),4)/30)%12==r for r in range(12))==6
rows=[("Venus",6,29,18,6),("Mercury",8,13,53,1),("ascending node",7,9,40,10),("descending node",1,9,40,4),("prenatal full moon",1,20,30,9)]
def calc(s,d,m,k,trunc): return (s+k*(d*60+(0 if trunc else m))//1800)%12
results=[[n,z,*[calc(s,d,m,k,trunc) for k,trunc in [(12,False),(13,False),(12,True),(13,True)]]] for n,s,d,m,z in rows]
assert [sum(r[1]==r[j] for r in results) for j in range(2,6)]==[4,2,4,5]
print("papyrus",results)
Y=F(1461,4); M=F(27759,940)
assert 235*M==19*Y
assert 235*(30-M)==F(441,4) and 19*(Y-360)==F(399,4)
print("rates",float(360/Y),float(360/M),float(360/Y+360/M))
def el(t):
    m,mf=sw.calc_ut(t,sw.MOON,sw.FLG_MOSEPH)
    s,sf=sw.calc_ut(t,sw.SUN,sw.FLG_MOSEPH)
    assert mf&sw.FLG_MOSEPH and sf&sw.FLG_MOSEPH
    return (m[0]-s[0])%360
def signed(x):return (x+180)%360-180
a=brentq(lambda t:signed(el(t)),sw.julday(1987,1,28),sw.julday(1987,1,31),xtol=1e-9)
t=np.arange(366); truth=np.unwrap(np.deg2rad([el(a+j) for j in t]))*180/np.pi
truth-=truth[0]
print("anchor",sw.revjul(a),sw.version)
for name,e in [("30",12*t-truth),("quarter",float(360/M)*t-truth)]:
    print(name,"mean abs",np.mean(abs(e)),"max abs",np.max(abs(e)),"end",e[-1],"rmse",np.sqrt(np.mean(e**2)))
print("truth end",truth[-1])
