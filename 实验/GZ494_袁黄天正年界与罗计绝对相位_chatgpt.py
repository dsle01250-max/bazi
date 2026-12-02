# GZ494 actual Python calculations; Swiss Ephemeris 2.10.03 Moshier.
import swisseph as s
from scipy.optimize import brentq
from math import floor
import statistics
U=72576000; S=73632888; B=897639909; L=970215909; T=962011956; J=974115187; H0=3899270; H1=3899278
base=52950849; p=29.530594; off=116.4/360; flags=s.FLG_MOSEPH
def wrap(x): return (x+180)%360-180
def sun(t): return s.calc_ut(t,s.SUN,flags)[0][0]
def moon(t): return s.calc_ut(t,s.MOON,flags)[0][0]
def root(y): return brentq(lambda t:wrap(sun(t)-270),s.julday(y,12,8,0,s.JUL_CAL),s.julday(y,12,17,0,s.JUL_CAL))
def civil(t): return s.revjul(t+off,s.JUL_CAL)
def day(t): return (floor(t+off+.5)+49)%60
def predicted(A,y):
    w=((A*S)%U)*360/U%60
    b=((A*B)%U)*p/U
    j=s.julday(y,12,1,0,s.JUL_CAL)
    days=[j+i for i in range(31) if day(j+i-off)==floor(w)]
    return w,b,days
for label in [1564,1573]:
    A=base+label-1573
    for y in [label-1,label]:
        w,b,days=predicted(A,y)
        ws=root(y)
        nm=None
        for i in range(1,33):
            a=ws-i; z=a+1
            if wrap(moon(a)-sun(a))<0<=wrap(moon(z)-sun(z)):
                nm=brentq(lambda t:wrap(moon(t)-sun(t)),a,z);break
        print(label,y,w,b,civil(ws),day(ws),civil(nm),day(nm))
        for j in days:
            W=j-off+w%1; P=W-b
            print('ancient',civil(W),civil(P),'day',day(W),day(P),'errors h',(W-ws)*24,(P-nm)*24)
res=[]
for label in range(1564,1574):
    A=base+label-1573;y=label-1
    w,b,ds=predicted(A,y);ws=root(y)
    assert len(ds)==1
    W=ds[0]-off+w%1
    node=s.calc_ut(W,s.MEAN_NODE,flags)[0][0];apog=s.calc_ut(W,s.MEAN_APOG,flags)[0][0]
    vals=[wrap((270+180-(a*h%U)*360/U)%360-node) for a in [A,A-2*U//3] for h in [H0,H1]]
    ap=wrap((270+180+(A*8203953%U)*360/U)%360-apog)
    res.append((label,(W-ws)*24,*vals,ap))
for a in res: print(a)
print('MAE',[statistics.mean(abs(r[i]) for r in res) for i in range(1,7)])
# actual MAE: 2.2199035048484803 h; 58.76813080124963, .007881103512272603,
# 61.231869198750374,119.99211889648772, .538122602089652 deg.
# independent modern mean node/apogee, not actual osculating node, not full historical chart.
# 270 degree winter coordinate is explicit inferred reference, not verified Yuan's native mansion origin.
