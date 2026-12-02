# GZ540: reproduction of actually executed Python blocks.
# Predecessor arrays and date model frozen. Wrapper not independently CLI-run.
import runpy
from pathlib import Path
import numpy as np, swisseph as s
g=runpy.run_path(str(Path(__file__).with_name("GZ524_金星常合相位及内合留点外验_chatgpt.py")))
U,S,Y,C,c,p,r,off,W,solar,dd,dl,dx,D,fc=[g[k] for k in ("U","S","Y","C","c","p","r","off","W","solar","dd","dl","dx","D","fc")]
dd,dl,dx=map(np.array,(dd,dl,dx));L=np.r_[0,np.cumsum(dl)]
def phase(y):
 a=716497+y-1001;d=float((-a*S%p)/U)
 return (d,float(a*r%C/U)) if d<Y and W(y) is not None else None
def Z(y):
 a=716497+y-1001;w=(123+float(a*S%C/U))%c-75
 return 74.75+w*(1-.107)
def wrap(x):return (x+180)%360-180
flags=s.FLG_MOSEPH|s.FLG_NONUT
def nodes(y,retro=False,scale=1):
 d,x=phase(y);xx=dx.copy()
 if retro:xx[5:8]*=-1
 f=np.array([fc(q) for q in (x+np.r_[0,np.cumsum(xx)])%c])
 f[[1,12,13]]*=scale
 q=np.array([solar(t) for t in d+D+f])
 g=np.zeros(14);g[[0,1,12,13]]=q[[0,1,12,13]];g[[6,7]]=-q[[6,7]]
 t=W(y)+d+D+f+g
 A=Z(y)+d+f[0]+2*q[0]+L
 B=Z(y)+d+L+f+2*q[0]
 kv=np.zeros(14);kv[[0,13]]=2;kv[1]=2 if q[1]>=0 else 1.3;kv[12]=1.2 if q[12]>=0 else 2;kv[[6,7]]=-.6
 V=Z(y)+d+L+f+kv*q
 fv=f.copy();fv[[0,1]]*=-1
 E=Z(y)+d+L+fv+kv*q
 return t,np.array([A,B,V,E])
def truth(t):
 return np.array([s.fixstar2_ut("Spica",q,flags)[0][0]-s.calc_ut(q,s.VENUS,flags)[0][0] for q in t])
ys=[y for y in range(700,1326) if phase(y)]
groups=[[y for y in ys if 900<=y<=1125],[y for y in ys if 800<=y<=899 or 1126<=y<=1225],[y for y in ys if y<800 or y>1225]]
H=np.array([13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75])
hs=np.r_[0,np.cumsum(H)];order=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
if __name__=="__main__":
 print(s.version,len(ys),[len(g) for g in groups],sum(dd),sum(dl),sum(dx),float(p/U),sum(dd)-float(p/U),sum(dl)-float(p/U))
 for retro in [False,True]:
  for scale in [1,4/3]:
   nd={y:nodes(y,retro,scale) for y in ys}
   print("retro,scale",retro,scale)
   for gg in groups:
    errors=[];flips=[];leave=[];non=0
    for y in gg:
     t,v=nd[y];errors.append(wrap(truth(t)+v*360/365.25));dv=np.diff(v,axis=1)
     flips.append(np.sum(dv*np.sign(dl)<0,axis=1));leave.append(np.sum(abs(dv[:,dl==0])>1e-10,axis=1));non+=int(np.any(np.diff(t)<=0))
    print(len(gg),np.mean(abs(np.array(errors)),axis=(0,2)),np.sum(flips,0),np.sum(leave,0),non)
   seam=np.array([[nd[y][0][-1]-nd[y2][0][0],*wrap((nd[y][1][:,-1]-nd[y2][1][:,0])*360/365.25)] for y,y2 in zip(ys,ys[1:])])
   print("seam",np.mean(abs(seam),0),sum(seam[:,0]<0),sum(seam[:,0]>0))
 nd={y:nodes(y) for y in ys}
 for y in [1007,1008,850,1250]:
  ts=np.arange(s.julday(y,1,1,12,s.JUL_CAL)-off,s.julday(y+1,1,1,12,s.JUL_CAL)-off)
  es=[];over=miss=0;spread=[]
  for t in ts:
   av=[(a,*nd[a]) for a in ys if y-4<=a<=y+1 and nd[a][0][0]<=t<=nd[a][0][-1]]
   if not av:miss+=1;continue
   over+=len(av)>1;a,tt,v=av[-1];j=min(np.searchsorted(tt,t,side="right")-1,12);u=(t-tt[j])/(tt[j+1]-tt[j])
   pos=v[:,j]+u*(v[:,j+1]-v[:,j]);h=2*u-u*u if j==3 else u*u if j==9 else u
   cv=v[2,j]+h*(v[2,j+1]-v[2,j])
   e=wrap(truth([t])[0]+np.r_[pos,cv]*360/365.25);es.append(e)
   if len(av)>1:
    spread.append(abs(wrap((np.interp(t,av[-1][1],av[-1][2][2])-np.interp(t,av[0][1],av[0][2][2]))*360/365.25)))
   if abs(t-(s.julday(1007,8,3,12,s.JUL_CAL)-off))<1e-8:
    pp=pos[2]%365.25;ii=np.searchsorted(hs,pp,side="right")-1
    print("event",a,j,u,pp,order[ii],pp-hs[ii],s.calc_ut(t,s.VENUS,flags)[0][0],e)
  print(y,len(ts),len(es),miss,over,np.mean(abs(np.array(es)),0),np.max(abs(np.array(es)),0),"overlap spread",np.mean(spread) if spread else None)
 print("seam range",min(nd[y][0][-1]-nd[y2][0][0] for y,y2 in zip(ys,ys[1:])),max(nd[y][0][-1]-nd[y2][0][0] for y,y2 in zip(ys,ys[1:])))
# Actual independent block fc used equal cell floor; predecessor uses searchsorted, equivalent except floating cell boundary.
# Evening retro 10 days is inherited inferred value. Angle multipliers and node labels are candidate interpretations.
# No historical position is filled from modern target; no native integer daily rates or forced seams.
