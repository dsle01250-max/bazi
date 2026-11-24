# P308. Python 3, pyswisseph 2.10.03, scipy, numpy.
from fractions import Fraction as F
from bisect import bisect_right
import numpy as np
import swisseph as s
from scipy.optimize import brentq
L=F(40,3)
cuts27=[i*L for i in range(28)]
cuts28=sorted(cuts27[:21]+[20*L+L*F(3,4),21*L+L/15]+cuts27[22:])
eq28=[F(360*i,28) for i in range(29)]
assert len(cuts28)==29
assert [cuts28[i+1]-cuts28[i] for i in range(20,23)]==[10,F(38,9),F(112,9)]
assert len(set(cuts27[:-1])&set(eq28[:-1]))==1
assert len(set(cuts28[:-1])&set(cuts27[:-1]))==26
common=sorted(set(cuts28+eq28))
overlap=sum(y-x for x,y in zip(common,common[1:]) if bisect_right(cuts28,(x+y)/2)==bisect_right(eq28,(x+y)/2))
assert overlap==F(2198,9)
v=F(30*1460,48*60+12);assert 90-v==F(18040,241)
order="婁胃昴畢觜參井鬼柳星張翼軫角亢氐房心尾箕斗女虛危室壁奎"
raw=[["星",4,"張",4,"翼",1],["翼",3,"軫",4,"角",2],["角",2,"亢",4,"氐",3],["氐",1,"房",4,"心",4],["尾",4,"箕",4,"斗",1],["斗",3,"女",4,"虛",2],["虛",2,"危",4,"室",3],["室",1,"壁",4,"奎",4],["婁",4,"胃",4,"昴",1],["昴",3,"畢",4,"觜",2],["觜",2,"參",4,"井",3],["井",1,"鬼",4,"柳",4]]
actual=[z for x in raw for z in [a for i in range(0,len(x),2) for a in [x[i]]*x[i+1]]]
assert actual==[order[(i+36)//4%27] for i in range(108)]
s.set_sid_mode(s.SIDM_LAHIRI)
flags=s.FLG_MOSEPH|s.FLG_SIDEREAL|s.FLG_SPEED
def moon(t):return s.calc_ut(t,s.MOON,flags)[0][0]
def cross(t,lon,target):
    return brentq(lambda u:((moon(u)-lon+180)%360)-180-target,t-2,t+2,xtol=1e-9)
start=s.julday(1987,1,1,12)
results=[];diffs=[]
for d in range(365):
    t=start+d;lon=moon(t);i=int(lon/float(L));p=lon-i*float(L)
    a=cross(t,lon,-p);b=cross(t,lon,float(L)-p)
    ft=(t-a)/(b-a);fl=p/float(L)
    diffs.append([7,20,6,10,7,18,16,19,17][i%9]*(fl-ft)*365.2425)
    if i not in [20,21]:continue
    if i==20:
        c=cross(t,lon,float(L*F(3,4))-p);ct=a+(b-a)*.75
        end=cross(t,lon,float(L+L/15)-p);last=cross(t,lon,float(2*L)-p)
        et=b+(last-b)/15;first=a
    else:
        first=cross(t,lon,-p-float(L));c=cross(t,lon,-p-float(L)/4)
        ct=first+(a-first)*.75
        end=cross(t,lon,float(L/15)-p);et=a+(b-a)/15;last=b
    def sat_balance(c1,c2):
        bs=[first,c1,c2,last];q=bisect_right(bs,t)-1
        f=(t-bs[q])/(bs[q+1]-bs[q])
        return q,10-(q+1+f)*2.5
    q1,b1=sat_balance(c,end);q2,b2=sat_balance(ct,et)
    results.append((d,i,q1,q2,(b1-b2)*365.2425,(ct-c)*1440,(et-end)*1440))
assert len(results)==27
print("P307 repeat",np.mean(np.abs(diffs)),np.max(np.abs(diffs)))
print("P308 local",len(results),sum(r[2]!=r[3] for r in results),np.mean(np.abs([r[4] for r in results])),max(abs(r[4]) for r in results))
print("cut shifts",max(abs(r[5]) for r in results),max(abs(r[6]) for r in results))
print("108 feet",len(actual),"equal28 overlap",overlap,"remaining months",90-v)
