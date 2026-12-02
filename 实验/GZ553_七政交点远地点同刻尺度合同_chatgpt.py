# GZ553: same formulas as actually executed independent Python blocks.
# This wrapper imports read-back frozen GZ542 and predecessors; not independently CLI-run after upload.
import numpy as np, swisseph as s, runpy
from pathlib import Path
from fractions import Fraction as F
g=runpy.run_path(str(Path(__file__).with_name("GZ542_仪天月离积分与七政同刻联合_chatgpt.py")))
U=10100;Y=F(3688970,U);C=F("3689088.99")/U;M=F(298259,U);N=F("274843.2279")/U;Ap=F("278301.0165")/U
H=365.25;c=float(C);off=114.35/360
W,Z,solar,host,wrap,blocks,E=[g[k] for k in ("W","Z","solar","host","wrap","blocks","anocorr")]
flags=s.FLG_MOSEPH|s.FLG_NONUT
def base(y,t):
 yy=y+1 if t>=W(y+1) else y-1 if t<W(y) else y
 a=716497+yy-1001;d=t-W(yy)
 p=(float(a*Y%N)+d)%float(N);q=(float(a*Y%Ap)+d)%float(Ap);l=(float(a*Y%M)+d)%float(M)
 L0=Z(yy)+d+float(C/M)*l;e=E(q,False)
 up=np.array([L0+e-H*(p+e*float(N/C))/float(N)+H/2,L0-H*p/float(N)+H/2,(L0-c*p/float(N)+c/2)*H/c])%H
 apo=np.array([L0-H*q/float(Ap),(L0-c*q/float(Ap))*H/c])%H
 return yy,Z(yy)+d+solar(d),L0+e,up,apo,e
if __name__=="__main__":
 target=s.julday(1007,8,3,12,s.JUL_CAL)-off
 print("scale",C,H,float(C)-H,"mean rates",float(360/N-360/C-360/M),float(360/C+360/M-360/Ap))
 for y in [850,1007,1008,1250]:
  bb=blocks(y);ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-off,s.julday(y+1,1,1,12,s.JUL_CAL)-off)
  count=unique=0;miss={n:0 for n in bb};joint=[];ups=[];aps=[];ne=[];te=[];ae=[]
  for t in ts:
   yy,sun,mo,up,apo,e=base(y,t);ups.append(up);aps.append(apo)
   pos={"日":sun,"月":mo,"升":up[0],"降":(up[0]+H/2)%H,"远":apo[0]};ns=[]
   for n,bs in bb.items():
    av=[(a,tt,p) for a,tt,p in bs if tt[0]<=t and (t<tt[-1] if n=="水" else t<=tt[-1])]
    ns.append(len(av));miss[n]+=not av or (n=="水" and len(av)>1)
    if av and not(n=="水" and len(av)>1):pos[n]=np.interp(t,av[-1][1],av[-1][2])
   sp=s.fixstar2_ut("Spica",t,flags)[0][0]
   nm=s.calc_ut(t,s.MEAN_NODE,flags)[0][0];nt=s.calc_ut(t,s.TRUE_NODE,flags)[0][0];am=s.calc_ut(t,s.MEAN_APOG,flags)[0][0]
   ne.append(wrap(sp+up*360/H-nm));te.append(wrap(sp+up*360/H-nt));ae.append(wrap(sp+apo*360/H-am))
   if len(pos)==10:
    count+=1;unique+=all(x==1 for x in ns);joint.append([ne[-1][0],ae[-1][0]])
   if abs(t-target)<1e-8:print("example",[(n,host(x),(sp+x*360/H)%360) for n,x in pos.items()],"紫气",None)
  ups=np.array(ups);aps=np.array(aps)
  print(y,len(ts),"joint",count,unique,miss,np.mean(abs(np.array(joint)),0),"node",np.mean(abs(np.array(ne)),0),"true node",np.mean(abs(np.array(te)),0),"apo",np.mean(abs(np.array(ae)),0))
  print("scale",np.max(abs(wrap((ups[:,2]-ups[:,1])*360/H))),np.max(abs(wrap((aps[:,1]-aps[:,0])*360/H))),"cancel",np.max(abs(wrap((ups[:,0]-ups[:,1])*360/H))))
  print("step",np.min(wrap(np.diff(ups[:,2])*360/H)),np.max(wrap(np.diff(ups[:,2])*360/H)),np.min(wrap(np.diff(aps[:,1])*360/H)),np.max(wrap(np.diff(aps[:,1])*360/H)))
# The actually executed blocks recreated frozen wood/Saturn/Mars/Venus/Mercury arrays directly.
# Legacy mixed output retained for joint comparison; uniform C normalization is a sensitivity control, not a repaired historical H table.
# No Ming Ziqi epoch transferred; no modern ephemeris used in historical candidate generation.
