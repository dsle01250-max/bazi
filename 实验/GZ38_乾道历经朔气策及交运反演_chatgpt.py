from fractions import Fraction as F
import math
import swisseph as s
N=91645823+3
Y=F(10957308,30000)
P=F(88591776,3000000)
g=N*Y
g60=g%60
base=math.floor(s.julday(1169,12,14,0,s.JUL_CAL)+.5)
candidates=[d for d in range(base-20,base+21) if (d+49)%60==int(g60)]
assert len(candidates)==1
C=F(candidates[0])+g60%1
ld=C+21*Y/24
m=C-g%P
b=2148701+F(8,24)
def rev(x):return s.revjul(float(x)-.5,s.JUL_CAL)
target=[(1170,1,19),(1170,2,18),(1170,3,20),(1170,4,18),(1170,5,18),(1170,6,16),(1170,7,16),(1170,8,14),(1170,9,12),(1170,10,12),(1170,11,10),(1170,12,10),(1171,1,8)]
pred=[rev(m+k*P)[:3] for k in range(2,15)]
assert sum(a==b for a,b in zip(target,pred))==9
assert rev(m+11*P)[:3]==(1170,10,12)
assert (int(m+11*P)+49)%60==14
assert 2148701-int(m+11*P)+1==17
print("winter",C,rev(C),"lidong",ld,rev(ld),"mean9",m+11*P,rev(m+11*P))
for i,(p,t) in enumerate(zip(pred,target)):
    x=m+(i+2)*P
    q=[k for k in range(0,28,2) if x<=C+k*Y/24<x+P]
    qday=[k for k in range(0,28,2) if int(x)<=int(C+k*Y/24)<int(x+P)]
    print(i,p,t,p==t,q,qday)
for h in (7,8,9):
    dt=ld-(2148701+F(h,24))
    print(h,float(dt),float(dt*120),float(dt*F('365.2422')/3))
for scale in [F(120),F('365.2422')/3]:
    t=b+275/scale
    inv=ld-275/scale
    print(float(scale),rev(t),rev(inv),float((ld-t)*24))
assert (ld-b)*120==F('296.21')
