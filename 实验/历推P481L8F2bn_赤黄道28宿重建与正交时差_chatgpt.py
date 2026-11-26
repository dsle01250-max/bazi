# F2bn: exact Fraction and frozen integer phase diagnostics actually executed in Python notebook.
# Standalone combined file not independently run; no Swiss ephemeris required.
from fractions import Fraction as F
from bisect import bisect_right
from itertools import accumulate
import statistics,json
Z=F(920446199,2520000); epoch=7070138
names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split()
red=list(map(F,[26,8,12,10,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17,12,9,15,5,5,18,11]))
red[3]+=Z-365
yellow=[F(x,4) for x in [94,30,45,40,71,69,39,70,51,59,44,65,4,37,120,11,57,27,75,77,75,52,38,63,20,19,68,41]]
extra=Z-F(1461,4);yellow[3]+=extra
assert extra==F(53,8400)+F(299,2520000)
assert sum(red)==sum(yellow)==Z
def hump(q):
    l=Z/4;q=q%l;q=min(q,l-q,F(45))
    i=min(9,q//5);c=F(5*sum(range(12,12-i,-1)),120)
    if i<9:c+=(q-5*i)*F(12-i,120)
    return c
def correction(x,sol):
    a=(x-sol)%Z;i=a//(Z/4)
    return (-1 if i in (0,2) else 1)*hump(a)
ends=[F(0)]+list(accumulate(red))
def predicted(sol,sign=1):
    z=[x+sign*correction(x,sol) for x in ends]
    return [b-a for a,b in zip(z,z[1:])]
phases={"斗八":F(8)}
for y in [epoch-71,epoch,epoch+71,epoch+142]:
    phases[str(y)]=(55-F((29699*y)%920446199,2520000))%Z
def met(phase,sign=1):
    err=[a-b for a,b in zip(predicted(phase,sign),yellow)]
    return [float(phase),float(sum(map(abs,err))/28),float(max(map(abs,err))),sum(abs(e)<=F(1,4) for e in err),sum(abs(e)<=F(1,8) for e in err),[float(sum(err[i:i+7])) for i in range(0,28,7)]]
p=predicted(phases[str(epoch)])
qround=lambda a:F((4*a+F(1,2))//1,4)
pr=[qround(a-extra if i==3 else a)+(extra if i==3 else 0) for i,a in enumerate(p)]
assert pr==yellow
U=8400; S0=40000; DAY=U*S0
Y=3068055*S0; P=248057*S0; J=2285826512*4; A=23145819*400
K=[0]
for e in [60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]:K.append(K[-1]+Y//24-e*100*S0)
Csol=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646]
a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
mt=[]
for side,ar in enumerate([a1,a2]):
    h=side*A//2
    for i,v in enumerate(ar):mt.append((h+i*DAY,v*S0*(-1 if side else 1)))
    mt.append((h+A//4,(ar[6]+53)*S0*(-1 if side else 1)))
mt=sorted(mt+[(A,0)]);soltab=list(zip(K,[v*S0 for v in Csol]))
def trunc(a,b):return abs(a)//abs(b)*(1 if a*b>=0 else -1)
def lerp(tab,x):
    i=min(len(tab)-2,bisect_right([a for a,b in tab],x)-1);l,a=tab[i];h,b=tab[i+1];return a+trunc((b-a)*(x-l),h-l)
stats=[]
for w in [-1,0,1]:
    lo=(epoch+71*w)*Y;hi=lo+71*Y
    rs=[]
    for k in range((lo+J-1)//J,(hi+J-1)//J):
        t=k*J;sm=lerp(soltab,t%Y);lm=lerp(mt,t%A)
        a=lm;b=sm+trunc(lm*202,2573)
        rs.append((a/DAY*1440,b/DAY*1440,(a-b)/DAY*1440,(t+a)//DAY!=(t+b)//DAY))
    stats.append([len(rs),statistics.mean(abs(r[2]) for r in rs),max(abs(r[2]) for r in rs),sum(r[3] for r in rs),min(r[2] for r in rs),max(r[2] for r in rs)])
print(json.dumps(dict(Z=str(Z),extra=str(extra),red=list(map(str,red)),yellow=list(map(str,yellow)),red_groups=[str(sum(red[i:i+7])) for i in range(0,28,7)],yellow_groups=[str(sum(yellow[i:i+7])) for i in range(0,28,7)],metrics={k:met(v) for k,v in phases.items()},reverse=met(phases[str(epoch)],-1),nearest_quarter_matches=sum(a==b for a,b in zip(pr,yellow)),mansion_rows=[[n,str(a),str(b),str(a-b)] for n,a,b in zip(names,p,yellow)],node_clock_comparison=stats),ensure_ascii=False,indent=2))
