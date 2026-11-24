import swisseph as swe, numpy as np, math
from scipy.optimize import brentq
from math import sin,cos,atan2,asin,radians
R=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3]
Y=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
rows={"子":[f"危{i}" for i in range(11,0,-1)]+[f"虚{i}" for i in range(9,0,-1)]+[f"女{i}" for i in range(11,1,-1)],"丑":["女1","女0"]+[f"牛{i}" for i in range(6,-1,-1)]+[f"斗{i}" for i in range(23,2,-1)],"巳":[f"轸{i}" for i in range(9,0,-1)]+[f"翼{i}" for i in range(19,0,-1)]+["张16","张15"],"午":[f"张{i}" for i in range(14,0,-1)]+[f"星{i}" for i in range(6,0,-1)]+[f"柳{i}" for i in range(13,3,-1)]}
for a,x,b,y in [("丑","斗19","午","张1"),("子","虚6","午","星5"),("子","女3","午","柳4")]:
 print(a,x,rows[a].index(x)+1,b,y,rows[b].index(y)+1,rows[b][rows[a].index(x)])
names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
boundZ=["女2","斗4","尾3","氐1","轸10","张15","柳3","井8","毕6","胃3","奎1","危12"]
boundD=["女1","斗3","尾3","氐1","轸9","张14","柳3","井8","毕6","胃3","奎1","危12"]
C=365.2575
for name,arr in [('R',R),('Y',Y)]:
 assert abs(sum(arr)-C)<1e-8
 cum=np.r_[0,np.cumsum(arr)]
 pos=lambda x: cum[names.index(x[0])]+int(x[1:])
 for bn,bs in [('Z',boundZ),('D',boundD)]:
  for p,x,q,y in [(1,'斗19',6,'张1'),(0,'虚6',6,'星5'),(0,'女3',6,'柳4')]:
   dp=(pos(x)-pos(bs[p]))%C;dq=(pos(y)-pos(bs[q]))%C
   wp=(pos(bs[(p-1)%12])-pos(bs[p]))%C;wq=(pos(bs[(q-1)%12])-pos(bs[q]))%C
   print(name,bn,x,y,'head',dq-dp,'tail',(wq-dq)-(wp-dp),'proportional',dq-dp*wq/wp)
jd0=swe.julday(1987,6,26,0)-8/24
rad=math.pi/180
def coords(t,beta0=False):
 lon,lat=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][:2]
 eps=swe.calc_ut(t,swe.ECL_NUT)[0][0]
 l,b,e=map(radians,(lon,0 if beta0 else lat,eps))
 x=cos(b)*cos(l);y=cos(b)*sin(l)*cos(e)-sin(b)*sin(e);z=cos(b)*sin(l)*sin(e)+sin(b)*cos(e)
 return lon,lat,atan2(y,x),asin(z)
def alt(t,p,beta0=False):
 _,_,a,d=coords(t,beta0)
 H=radians((swe.sidtime(t)*15+120)%360)-a
 return sin(p*rad)*sin(d)+cos(p*rad)*cos(d)*cos(H)
def err(a,b):return abs((a-b+180)%360-180)
def roots(p,b0):
 grid=jd0+np.arange(89*12+1)/12
 v=[alt(t,p,b0) for t in grid]
 return [brentq(lambda x:alt(x,p,b0),a,b,xtol=1e-9) for a,b,x,y in zip(grid,grid[1:],v,v[1:]) if x>0 and y<=0]
print(swe.version)
for p in [0,20,40,55]:
 a=roots(p,False); b=roots(p,True)
 pairs=[(t,min(b,key=lambda x:abs(t-x))) for t in a]
 pairs=[(t,u) for t,u in pairs if abs(t-u)<.25]
 time=[(u-t)*1440 for t,u in pairs]; angles=[];diff=0;zero=[]
 for t,u in pairs:
  l,be,*_=coords(t)
  desc=(swe.houses_ex(t,p,120,b'P')[1][0]+180)%360
  desc0=(swe.houses_ex(u,p,120,b'P')[1][0]+180)%360
  angles.append(err(l,desc));diff+=int(l//30!=desc//30)
  zero.append(err(coords(u)[0],desc0))
 print(p,len(a),len(b),len(pairs),np.mean(abs(np.array(time))),max(abs(np.array(time))),np.mean(angles),max(angles),diff,max(zero))
