# GZ539: consolidated equivalent of actually executed Python blocks.
# Depends on exact GZ538 frozen node functions, not modern star positions.
# This wrapper not independently rerun after upload.
import runpy
from pathlib import Path
g=runpy.run_path(str(Path(__file__).with_name("GZ538_火星十三节点及共同日宿度_chatgpt.py")))
import numpy as np, swisseph as s
from scipy.optimize import brentq
W,phase,z,nodes,flags,wrap,dl,off=[g[k] for k in ("W","phase","z","nodes","flags","wrap","dl","off")]
def gate(a):
 a=a%365.24; sign=1 if a<=182.62 else -1;u=a if a<=182.62 else a-182.62
 return sign*(.04*u if u<=72 else .026*(182.62-u))
def retro(a,kind):
 a=a%365.24; sign=1 if a<=182.62 else -1;u=a if a<=182.62 else a-182.62
 if kind=="fold":return sign*(u if u<=72 else 182.62-u)/100
 return gate(a)
def candidates(y):
 t,v=nodes(y);base=v[2];a=base-z(y)
 out={"B":(t.copy(),v[1].copy()),"C":(t.copy(),base.copy())}
 f=gate(124.5-a[4])
 for kind in ["none","fold","gate"]:
  for div in ([1] if kind=="none" else [1,3]):
   for mode in ["angle","both"]:
    u=base.copy();tt=t.copy()
    u[4:6]+=f/3
    if kind!="none":
     u[6]+=retro(241.25+a[6],kind)/div
     u[7:9]+=2*retro(119-a[7],kind)/div
    if mode=="both":
     h=3*gate(246.25+u[7]-z(y))
     tt[5]+=f;tt[8]+=h
    out[f"{kind}{div}_{mode}"]=(tt,u)
 return out
def lon(t):return s.calc_ut(t,s.MARS,flags)[0][0]
def spica(t):return s.fixstar2_ut("Spica",t,flags)[0][0]
def conj(t):return wrap(lon(t)-s.calc_ut(t,s.SUN,flags)[0][0])
def speed(t):return s.calc_ut(t,s.MARS,flags|s.FLG_SPEED)[0][3]
def root(t,f,lo,hi):
 for j in range(lo,hi):
  a,b=t+j,t+j+1;fa,fb=f(a),f(b)
  if fa*fb<=0 and abs(fa-fb)<180:return brentq(f,a,b)
 return None
ys=[y for y in range(700,1326) if phase(y)]
allc={y:candidates(y) for y in ys};names=list(allc[ys[0]])
truth={}
for y in ys:
 d,x=phase(y);q=root(W(y)+d,conj,-45,45)
 t1=root(q,speed,260,430);t2=root(t1,speed,1,150)
 assert speed(t1-1)>0 and speed(t2-1)<0
 truth[y]=(t1,t2)
groups=[[y for y in ys if 900<=y<=1125],[y for y in ys if 800<=y<=899 or 1126<=y<=1225],[y for y in ys if y<800 or y>1225]]
def report(gg):
 for name in names:
  e=[];st=[];non=0;flip=0;zeros=0;wins=[]
  for y in gg:
   t,v=allc[y][name]
   if np.any(np.diff(t)<=0):non+=1;continue
   e.append(wrap(np.array([spica(q)-lon(q) for q in t])+v*360/365.25))
   dv=np.diff(v);flip+=sum(dv*np.sign(dl)<0);zeros+=sum(abs(dv[dl==0])>1e-10)
   a,b=truth[y];f=t[4]<=a<=t[5];r=t[7]<=b<=t[8]
   u=(t[4]+t[5])/2;w=(t[7]+t[8])/2
   st.append([f,r,f and r,abs(a-u)<=4.5,abs(b-w)<=4.5,(abs(a-u)<=4.5) and (abs(b-w)<=4.5),abs(a-u),abs(b-w)])
   wins.append([t[5]-t[4],t[8]-t[7]])
  ar=np.array(st);ee=np.array(e)
  print(name,non,flip,zeros,np.mean(abs(ee)),np.mean(abs(ee[:,4:9])),ar[:,:6].sum(0).astype(int),ar[:,6:].mean(0),np.mean(wins,0))
for gg in groups+[ys]:
 print("N",len(gg));report(gg)
for name in names:
 e=np.array([[allc[y][name][0][-1]-allc[y2][name][0][0],wrap((allc[y][name][1][-1]-allc[y2][name][1][0])*360/365.25)] for y,y2 in zip(ys,ys[1:])])
 print("seam",name,np.mean(abs(e),axis=0))
for y in [1007,1008,850,1250]:
 ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-off,s.julday(y+1,1,1,12,s.JUL_CAL)-off)
 vals={n:{} for n in names}
 for t in ts:
  tr=lon(t);sp=spica(t)
  for name in names:
   av=[(a,*allc[a][name]) for a in ys if y-4<=a<=y+1 and allc[a][name][0][0]<=t<=allc[a][name][0][-1]]
   if not av:continue
   a,tt,v=av[-1];vals[name][t]=wrap(sp+np.interp(t,tt,v)*360/365.25-tr)
 common=set.intersection(*(set(v) for v in vals.values()))
 print(y,len(ts),len(common),[(n,np.mean([abs(v[t]) for t in common])) for n,v in vals.items()])
# Gate/fold retreat coefficients and endpoint labels are provisional interpretations.
# Only internal nodes changed; seam invariance expected. No gap extrapolation.
