# GZ541: equivalent of actual executed independent Python blocks.
# No missing arc/day imputed. Consolidated wrapper not independently rerun.
import runpy
from pathlib import Path
import numpy as np, swisseph as s
g=runpy.run_path(str(Path(__file__).with_name("GZ526_水星外合全域相位及留窗反证_chatgpt.py")))
U,S,Y,C,c,p,r,P,off,W,solar,oldfc=[g[k] for k in ("U","S","Y","C","c","p","r","P","off","W","solar","fc")]
def fc(x):return oldfc(x%c,182.63,"raw")
def Z(y):
 a=716497+y-1001;w=(123+float(a*S%C/U))%c-75
 return 74.75+w*(1-.107)
def anchors(ys):
 out=[]
 for y in ys:
  a=716497+y-1001;w=W(y);z=float(a*r%C/U);d=float((-a*S%p)/U)
  if w is None:continue
  for k in range(4):
   q=d+k*P
   if q>=Y:continue
   x=(q+z)%c;f=fc(x);S0=solar(q+f)
   out.append((y,k,w,q,x,w+q+f+S0,Z(y)+q+f+2*S0))
 return sorted(out,key=lambda q:q[2]+q[3])
flags=s.FLG_MOSEPH|s.FLG_NONUT
def wrap(x):return (x+180)%360-180
Dpre=np.array([0,17,44,47]);Lpre=np.array([0,34,66,66]);Xpre=np.array([0,27.94,56.94,56.94])
Dpost=np.array([-58.8799,-46.8799,-43.8799,-16.8799,0]);Lpost=np.array([-48.8799,-60.8799,-60.8799,-30.8799,0]);Xpost=np.array([-57.88,-55.88,-55.88,-27.94,0])
def block(anchor,post,mode):
 y,k,w,d,x,t,l=anchor
 D,L,X=(Dpost,Lpost,Xpost) if post else (Dpre,Lpre,Xpre)
 f0=fc(x);q0=solar(d+f0)
 f=np.array([fc(x+v) for v in X]);q=np.array([solar(d+v+fv) for v,fv in zip(D,f)])
 if mode=="A":return t+D,l+L
 g=np.zeros(len(D));kv=g.copy()
 if post:
  g[-2:]=q[-2:];kv[-1]=2;kv[-2]=1.3 if q[-2]>=0 else 2
 else:
  g[:2]=q[:2];kv[0]=2;kv[1]=2 if q[1]>=0 else 1.3
 tt=t+D+f-f0+g-q0
 v=l+L+f-f0 if mode=="B" else l+L+f-f0+kv*q-2*q0
 return tt,v
def truth(t):return s.fixstar2_ut("Spica",t,flags)[0][0]-s.calc_ut(t,s.MERCURY,flags)[0][0]
H=np.array([13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75])
hs=np.r_[0,np.cumsum(H)];names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
modes=["A","B","C"]
if __name__=="__main__":
 print(s.version)
 anc=anchors(range(700,1326));print("anchors",len(anc))
 for m in modes:
  gaps=[];ag=[];err=[];non=flips=zero=0
  for a,b in zip(anc,anc[1:]):
   pre,post=block(a,False,m),block(b,True,m)
   gaps.append(post[0][0]-pre[0][-1])
   ag.append(wrap((post[1][0]-pre[1][-1])*360/365.25))
   for tt,v in [pre,post]:
    non+=np.sum(np.diff(tt)<=0)
    dv=np.diff(v);dl=np.diff(Lpre if len(tt)==4 else Lpost)
    flips+=sum(dv*dl<0);zero+=sum(abs(dv[dl==0])>1e-9)
    err.extend(wrap(np.array([truth(t) for t in tt])+v*360/365.25))
  print(m,len(gaps),min(gaps),max(gaps),np.mean(gaps),sum(np.array(gaps)<=0),np.mean(abs(np.array(err))),non,flips,zero)
  print("angle gap",min(ag),max(ag),np.mean(ag),np.mean(abs(np.array(ag))))
 for y in [1007,1008,850,1250]:
  local=anchors(range(y-2,y+2))
  ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-off,s.julday(y+1,1,1,12,s.JUL_CAL)-off)
  missing={m:0 for m in modes};overlap={m:0 for m in modes};valid={m:{} for m in modes}
  for m in modes:
   bb=[(a[0],a[1],"prefix",*block(a,False,m)) for a in local]+[(a[0],a[1],"suffix",*block(a,True,m)) for a in local]
   for t in ts:
    av=[(yy,k,side,tt,v) for yy,k,side,tt,v in bb if tt[0]<=t<tt[-1]]
    if not av:missing[m]+=1;continue
    if len(av)>1:overlap[m]+=1;continue
    yy,k,side,tt,v=av[0];pos=np.interp(t,tt,v);e=wrap(truth(t)+pos*360/365.25);valid[m][t]=e
    if abs(t-(s.julday(1007,8,3,12,s.JUL_CAL)-off))<1e-8:
     j=np.searchsorted(hs,pos%365.25,side="right")-1
     print("event",m,yy,k,side,pos%365.25,names[j],pos%365.25-hs[j],e,s.calc_ut(t,s.MERCURY,flags)[0][0])
  common=set.intersection(*(set(v) for v in valid.values()))
  print(y,len(ts),[(m,len(valid[m]),missing[m],overlap[m],np.mean(abs(np.array(list(valid[m].values())))),np.mean([abs(valid[m][t]) for t in common])) for m in modes],len(common))
# Double-anchor reverse propagation is a research candidate, not original procedure.
# The two anchored blocks leave the missing interval undefined. Modern data only external evaluation.
