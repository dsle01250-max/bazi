# Actual Python calculations, GZ498. C002 historical chart as transcribed in Takesako 2020.
import swisseph as s, math, numpy as np
from scipy.optimize import brentq
wrap=lambda x:(x+180)%360-180
lon=135.7681;lat=35.0116
t=s.julday(1706,1,1,20-lon/15,s.GREG_CAL)
ps=[s.SUN,s.MOON,s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN,s.MEAN_NODE,s.MEAN_APOG]
vals=[s.calc_ut(t,p,s.FLG_MOSEPH)[0][0] for p in ps]
asc=s.houses_ex(t,lat,lon,b'P')[1][0]
target=129+2*360/365.25; approx=(280.7+14*15)%360
print(s.version,t,vals,asc,(math.floor(t+lon/360+.5)+49)%60,target,approx,wrap(approx-target),wrap(asc-target))
for hour in [6,19,20,21]:
    tj=s.julday(1706,1,1,hour-lon/15,s.GREG_CAL)
    print(hour,s.houses_ex(tj,lat,lon,b'P')[1][0],s.calc_ut(tj,s.MOON,s.FLG_MOSEPH)[0][0],s.calc_ut(tj,s.SUN,s.FLG_MOSEPH)[0][0])
hh=brentq(lambda h:wrap(s.houses_ex(s.julday(1706,1,1,h-lon/15,s.GREG_CAL),lat,lon,b'P')[1][0]-target),19,20)
print('equivalent hour',hh)
for la,lo,name in [(35.0116,135.7681,'Kyoto'),(35.6895,139.6917,'Edo'),(0,135.7681,'equator')]:
    print(name,s.houses_ex(s.julday(1706,1,1,20-lo/15,s.GREG_CAL),la,lo,b'P')[1][0])
hist=np.array([280.7,129.,279.7,255.8,250.9,118.8,43.9,target])
sign=np.array([9,3,8,8,7,3,1,4])
delta=np.arange(0,30,.001)
matches=(np.floor((hist[None,:]-delta[:,None])%360/30)==sign[None,:]).sum(1)
tol=.5*360/365.25+.05
loerr=((hist[None,:]-delta[:,None]-30*sign[None,:]+180)%360-180)
valid=((loerr>=-tol)&(loerr<=30+tol)).all(1)
print('scores tropical',matches[0],'max',matches.max(),'interval',delta[matches==matches.max()][[0,-1]],'conditional rounding interval',delta[valid][[0,-1]])
w=np.array([3,4,4,4,4,5,5,5,5,6,6,6,7,7,8,8,8,8,8,9,9,9,10,10,11,11,11,12,12,13])
x=np.arange(30,60);c=np.cos(np.radians(x));pred=60*(1-c)/(1-c+11/9*(1+c))
print('w',list(zip(x,w,pred)), 'match',np.sum(np.floor(pred+.5)==w),'new45–59',np.sum(np.floor(pred[15:]+.5)==w[15:]))
U=72576000;S=73632888;B=897639909;L=970215909;T=962011956;H=3899278;P=8203953;Y=365.2425
A=52950849+1706-1573
phase=lambda n:360*(A*n%U)/U
wday=phase(S)%60
ds=[s.julday(1705,12,d,0,s.GREG_CAL) for d in range(1,32) if (math.floor(s.julday(1705,12,d,0,s.GREG_CAL)+.5)+49)%60==math.floor(wday)]
W=ds[0]-116.4/360+wday%1;d=t-W
D=(phase(B)+360*B/U/Y*d)%360; M=(phase(T)+360*T/U/Y*d)%360
lm=(270+phase(L)+360*L/U/Y*d)%360;ls=(270+360*d/Y)%360
xs=np.arange(0,181,15)
F=np.array([0,128,255,379,498,604,690,742,745,676,524,288,0])/60
G=np.array([0,70,135,193,241,273,289,284,260,217,155,81,0])/60
R=np.array([0,30,63,91,116,135,147,150,142,121,90,47,0])/60
ww=np.array([0,1,3,8,13,20,27,35,43,49,55,59,60])
def f(v,arr,signed=True):
    v=v%360
    return np.interp(min(v,360-v),xs,arr)*(-1 if signed and v>180 else 1)
X=2*D%360;m=(M+180+f(X,F))%360;k=math.floor(min(X,360-X)+.5)
q=math.floor(np.interp(k,xs,ww)+.5);q=w[k-30] if 30<=k<=59 else q
predmoon=(lm-f(m,G)-q/60*f(m,R))%360
e=math.tan(math.radians(7243/3600));ap=92+25/60+50/3600+45/216000+58/3600*((1706-1)+.95+d/Y-(1447+252/365.25))
predsun=(ls-math.degrees(math.atan2(e*math.sin(math.radians(ls-ap)),1+e*math.cos(math.radians(ls-ap)))))%360
node=(270+180-phase(H)-360*H/U/Y*d)%360;apog=(270+180+phase(P)+360*P/U/Y*d)%360
print('W',s.revjul(W+116.4/360,s.GREG_CAL),'d',d,'D M X m k q',D,M,X,m,k,q)
print('pred',predmoon,predsun,node,apog,'modern',vals[1],vals[0],vals[7],vals[8])
print('errors',wrap(predmoon-vals[1]),wrap(predsun-vals[0]),wrap(node-vals[7]),wrap(apog-vals[8]),'relative moon-sun C002',wrap(predmoon-predsun-(129-280.7)), 'modern',wrap(vals[1]-vals[0]-(129-280.7)))
# Actual: day index13, asc139.0971085, target130.9712526, approx130.7, equivalent19.3385617.
# tropical 5/8, best 7/8 offset9.701..10.971; hypothetical rounding margin interval10.358..11.242 (not unique historical boundary).
# Zhou w30..59 26/30, new45..59 13/15. W1705-12-22 03:14.4 local Beijing proxy; q=8 at44°.
# ancient mixed moon126.5274219, sun280.6336058, node51.2270062, apog181.7407732.
# relative moon-sun C002 -2.4061839°, modern -1.6434646°. No historical Jeongkyo calendar reconstruction.
