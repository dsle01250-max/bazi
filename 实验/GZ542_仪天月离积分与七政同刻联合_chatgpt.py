# GZ542: equivalent wrapper for independently executed Python blocks.
# Historical predictions use only source constants/previous frozen candidates.
# Wrapper imports prior files; not independently CLI-run after upload.
import numpy as np, swisseph as s, runpy
from pathlib import Path
from fractions import Fraction as F
base=Path(__file__).parent
def read(n):return runpy.run_path(str(base/n))
j=read("GZ533_仪天木土同日多距星锚及相对角距_chatgpt.py")
m=read("GZ538_火星十三节点及共同日宿度_chatgpt.py")
v=read("GZ540_金星十四节点及共同日宿度_chatgpt.py")
w=read("GZ541_水星双锚缺槽与共同日宿度_chatgpt.py")
U=10100;S=3688970;Y=F(S,U);C=F("3689088.99")/U;M=F(298259,U);Aperiod=F("278301.0165")/U;Qm=Aperiod/4
W=j["W"];Z=j["native_z"];solar=j["solar"];off=114.35/360
rates=np.array([[1215,1230,1249,1271,1293,1315,1338],[1362,1383,1407,1429,1451,1470,1485],[1485,1470,1451,1429,1407,1385,1362],[1338,1315,1293,1271,1249,1230,1215]])
edges=np.array([float(k*Qm+i) for k in range(4) for i in range(7)]+[float(Aperiod)])
vals=np.r_[rates.ravel(),rates[0,0]]/101; widths=np.diff(edges)
int0=np.r_[0,np.cumsum(vals[:-1]*widths)];int1=np.r_[0,np.cumsum((vals[:-1]+vals[1:])/2*widths)]
meanv=1+C/M
def anocorr(q,linear=True):
 q=float(q)%float(Aperiod);i=np.searchsorted(edges,q,side="right")-1;x=q-edges[i]
 integral=(int1 if linear else int0)[i]+vals[i]*x
 if linear:integral+=(vals[i+1]-vals[i])*x*x/(2*widths[i])
 return integral-(int1[-1] if linear else int0[-1])*q/float(Aperiod)
def localyear(y,t):
 return y if W(y)<=t<W(y+1) else y+1 if t>=W(y+1) else y-1
def sunmoon(y,t):
 y=localyear(y,t);d=t-W(y);A=716497+y-1001;leap=float(A*Y%M);q=(float(A*Y%Aperiod)+d)%float(Aperiod);phase=(leap+d)%float(M)
 sun=Z(y)+d+solar(d);mo=Z(y)+d+float(C/M)*phase
 a,b=anocorr(q,False),anocorr(q,True)
 return sun,np.array([mo,mo+a,mo+b,mo-b,mo+solar(d)+b]),q,phase
def blocks(y):
 out={}
 for n in ["木","土"]:
  out[n]=[(a,*j["pts"](n,a).T) for a in range(y-4,y+2) if j["phase"](n,a)]
 out["火"]=[(a,t,vs[2]) for a in range(y-4,y+2) if m["phase"](a) for t,vs in [m["nodes"](a)]]
 out["金"]=[(a,t,vs[2]) for a in range(y-4,y+2) if v["phase"](a) for t,vs in [v["nodes"](a)]]
 out["水"]=[(a[0],*w["block"](a,post,"C")) for a in w["anchors"](range(y-2,y+2)) for post in [False,True]]
 return out
H=j["H"];hs=np.r_[0,np.cumsum(H)];names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
def host(x):
 x=x%365.25;i=np.searchsorted(hs,x,side="right")-1;return x,names[i],x-hs[i]
def wrap(x):return (x+180)%360-180
flags=s.FLG_MOSEPH|s.FLG_NONUT
planets={"日":s.SUN,"月":s.MOON,"木":s.JUPITER,"土":s.SATURN,"火":s.MARS,"金":s.VENUS,"水":s.MERCURY}
target=s.julday(1007,8,3,12,s.JUL_CAL)-off
if __name__=="__main__":
 print(s.version,Y,C,M,Aperiod,Qm,M-Aperiod)
 rawint=sum(F(int(val),101)*min(F(1),Qm-i) for row in rates for i,val in enumerate(row))
 print("raw integral",float(rawint),float(Aperiod*meanv),float(rawint-Aperiod*meanv),int1[-1])
 for y in [1007,1008,850,1250]:
  bb=blocks(y);ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-off,s.julday(y+1,1,1,12,s.JUL_CAL)-off)
  counts={n:0 for n in planets};overlaps=counts.copy();es=[];elong=[];complete=[];unique=amb=0
  for t in ts:
   sun,mo,q,ph=sunmoon(y,t);pos={"日":sun,"月":mo[1]}
   ns={}
   for n,bs in bb.items():
    av=[(a,tt,p) for a,tt,p in bs if tt[0]<=t and (t<tt[-1] if n=="水" else t<=tt[-1])]
    ns[n]=len(av);overlaps[n]+=len(av)>1
    if not av or (n=="水" and len(av)>1):continue
    a,tt,p=av[-1];pos[n]=np.interp(t,tt,p)
   sp=s.fixstar2_ut("Spica",t,flags)[0][0];truth={n:s.calc_ut(t,p,flags)[0][0] for n,p in planets.items()}
   err={n:wrap(sp+p*360/365.25-truth[n]) for n,p in pos.items()}
   for n in pos:counts[n]+=1
   if len(pos)==7:
    complete.append(err);unique+=all(x==1 for x in ns.values());amb+=any(x>1 for x in ns.values())
   es.append(wrap(sp+np.r_[sun,mo]*360/365.25-np.r_[truth["日"],np.repeat(truth["月"],5)]))
   elong.append(wrap((mo-sun)*360/365.25-wrap(truth["月"]-truth["日"])))
   if abs(t-target)<1e-8:print("target",t,[(n,host(p),truth[n],err[n]) for n,p in pos.items()],q,ph)
  print(y,len(ts),"sunmoon MAE",np.mean(abs(np.array(es)),0),"bias",np.mean(es,0),"elong",np.mean(abs(np.array(elong)),0))
  print("joint",counts,overlaps,len(complete),unique,amb,{n:np.mean([abs(e[n]) for e in complete]) for n in planets})
# Mean lunar longitude + periodic integral residual is a designed candidate, not recovered native 程积.
# Raw rate table is retained, including 1385. Correction detrends by its own integral/period.
# Old H=365.25 used for all output; C in phase is exact, C vs H difference not corrected.
# Native 9-track latitude, true quarter anchors, civil-day integer rates remain OPEN.
