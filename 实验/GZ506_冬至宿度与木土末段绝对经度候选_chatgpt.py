# GZ506 actual Python computations, isolated from modern solar longitude as input.
# GZ505 functions imported from the committed predecessor, whose top-level diagnostics also run.
import runpy
from pathlib import Path
import numpy as np, math
import swisseph as s
from fractions import Fraction as F
p=Path(__file__).with_name("GZ505_仪天木土入历竞争与定合校正_chatgpt.py")
g=runpy.run_path(str(p))
solar=g['solar']; correction=g['correction']; W=g['W']
A=716503;U=10100;S=3688970;C=F('3689088.99');C70=F('3689808.99')
scale=360/float(C/U);off=114.35/360
order=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
R=[12,9,15,5,5,18,11,26,8,12,10+2588.99/10100,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17]
Y=[13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75]
rs=dict(zip(order,np.r_[0,np.cumsum(R)[:-1]]));ys=dict(zip(order,np.r_[0,np.cumsum(Y)[:-1]]))
jdur=[17.5,81,33.5,27,41,40.5,27,23.5,80.5,17.3701]
jdeg=[3.5,15,4,0,-5.75,-5.75,0,3.5,15.63,2.4956]
sdur=[19,65.5,19,37,49.045,49.04,37,19,64.5,19]
sdeg=[2.055,6.56,.88,0,-3.07,-3.07,0,.88,6.56,1.0405]
star=[('木',F('4028587.756'),F('98.95'),s.JUPITER,jdur,jdeg,[0,.2,.25]),('土',F('3818608.35'),F('100.11'),s.SATURN,sdur,sdeg,[0,.13,.3])]
wrap=lambda x:(x+180)%360-180
def anchor(a,w):
 rr=(rs['虚']+2+float(a*S%C/U))%sum(R)-rs['斗']
 assert 0<=rr<26
 sp=s.fixstar2_ut('Spica',w,s.FLG_MOSEPH)[0][0]
 return (sp+(ys['斗']+rr*(1-.107))*360/sum(Y))%360
def back(t,ds,gs):
 rem=t;x=0
 for d,g in zip(ds[::-1],gs[::-1]):
  take=min(rem,d);x+=take*g/d;rem-=take
  if rem<=1e-10:return x
 raise ValueError(rem)
w=W(1007);event=s.julday(1007,8,3,12,s.JUL_CAL)-off
sp=s.fixstar2_ut('Spica',w,s.FLG_MOSEPH)[0][0]
rr=(rs['虚']+2+float(A*S%C/U))%sum(R)-rs['斗']
print('phase',float(A*S%C/U),'red',rr,'Spica',sp,'W',w,'D',event-w)
for c in [C,C70]:print('phase branch',float(c/U),(rs['虚']+2+float(A*S%c/U))%sum(R))
for v in [rr,rr*(1-.107),rr*23.5/26,rr*(1-107/1010),rr*(1-107/10100)]:print('anchor candidate',v,(sp+(ys['斗']+v)*360/sum(Y))%360)
for n,P,Rp,pl,ds,gs,co in star:
 p=float(P/U);print(n,'closure',sum(ds),sum(ds)-p,sum(gs),sum(gs)-(p-S/U))
 d=float((-A*S%P)/U);f=correction(n,(d-float(A*Rp%C/U))%float(C/U));q=solar(d+f);dc=d+f-q;qc=solar(dc);dt=dc-(event-w)
 zz=anchor(A,w);oldsun=(zz+scale*(dc+qc))%360;truth=s.calc_ut(event,pl,s.FLG_MOSEPH)[0][0]
 print(n,'event',d,f,q,dc,dt,'old sun',oldsun,'truth',truth)
 for k in co:
  for qr in [q,qc]:
   lon=(zz+scale*(d+f-k*qr))%360;pred=(lon-back(dt,ds,gs)*scale)%360
   print(k,qr,lon,wrap(lon-oldsun),pred,wrap(pred-truth))
 vals=[];closures=[];anchors=[]
 for y in range(1001,1024):
  a=716497+y-1001;ww=W(y);d=float((-a*S%P)/U)
  if d>=S/U:continue
  f=correction(n,(d-float(a*Rp%C/U))%float(C/U));q=solar(d+f);dc=d+f-q
  zz=anchor(a,ww);anchors.append(zz)
  oldsun=(zz+scale*(dc+solar(dc)))%360
  for lag in [7,14,21]:
   tru=s.calc_ut(ww+dc-lag,pl,s.FLG_MOSEPH)[0][0]
   row=[]
   for k in co:
    ll=(zz+scale*(d+f-k*q))%360
    row.append(wrap(ll-back(lag,ds,gs)*scale-tru))
   row.append(wrap(oldsun-back(lag,ds,gs)*scale-tru));vals.append(row)
  closures.append([wrap(zz+scale*(d+f-k*q)-oldsun) for k in co])
 vals=np.array(vals)
 print(n,len(vals),np.mean(np.abs(vals),0),np.mean(vals,0),np.max(np.abs(vals),0),min(anchors),max(anchors),np.mean(np.abs(closures),0))
# Executed equivalent blocks in Python; merged script uses GZ505 predecessor import, not independently rerun as uploaded file.
# main event: Jupiter .2=146.1501800°, .25=146.2525642°, actual144.2282515;
# Saturn .13=154.6129016°, .3=154.9847749°, actual152.3891561.
# Jupiter 63 MAE [1.31860005,1.37282361,1.38898032,1.32323103];
# Saturn 66 MAE [.88265695,.96966681,1.13659963,.88007079].
