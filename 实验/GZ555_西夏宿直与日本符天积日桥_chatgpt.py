# GZ555 consolidation of actually executed Python blocks, not independently rerun.
import swisseph as s
import numpy as np
jd=lambda y,m,d:s.julday(y,m,d,0,s.JUL_CAL)
rdate=lambda t:s.revjul(t,s.JUL_CAL)
names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
H=np.array([13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75])
red=np.array([12,9,15,5,5,18,11,26,8,12,10+2588.99/10100,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17])
tb=jd(930,10,3);ta=jd(1171,10,31)
print(s.version,ta-tb,(ta-tb)%28,(names.index("星")-names.index("房"))%28)
print("day",[(rdate(t),int(t+.5)%7,(int(t+.5)+49)%60) for t in [tb,ta]])
for m,o,n in zip(range(6,13),[-118,-88,-59,-30,0,29,59],list("毕参井鬼星张轸")):
 t=ta+o
 print(m,rdate(t),names[(names.index("房")+int(t-tb))%28],n,(int(t+.5)+49)%60,int(t+.5)%7)
cand=[jd(1047,10,1)+d for d in range(61) if (int(jd(1047,10,1)+d+.5)+49)%60==(int(ta+.5)+49)%60]
print("1047",[(rdate(t),names[(names.index("房")+int(t-tb))%28],int(t+.5)%7) for t in cand])
for d in [14,15]:
 t=jd(1113,1,d)
 print("Japan",d,rdate(t-165428),t-jd(660,2,18),int(t+.5)%7,(int(t+.5)+49)%60)
print("bridge",jd(1129,2,12)-jd(1113,1,15),171300-165428,rdate(jd(1129,2,12)-171300))
rows=[("日","女",5.19,s.SUN),("月","尾",4.93,s.MOON),("木","井",21.30,s.JUPITER),("火","翼",.93,s.MARS),("土","室",9.32,s.SATURN),("金","女",9.95,s.VENUS),("水","危",4.10,s.MERCURY),("头","室",1.14,s.MEAN_NODE),("尾","轸",9.44,s.MEAN_APOG)]
wrap=lambda x:(x+180)%360-180
flags=s.FLG_MOSEPH|s.FLG_NONUT
for h in [H,red]:
 b=np.r_[0,np.cumsum(h)]
 L=np.array([(b[names.index(n)]+v)*360/sum(h) for _,n,v,_ in rows])
 print("ring",sum(h),"headtail",(L[-1]-L[-2])%360,"opposition residual",abs(wrap(L[-1]-L[-2]-180)),"relative source",list(zip([x[0] for x in rows],wrap(L-L[0]))))
 for d in [14,15]:
  t=jd(1113,1,d)-7/24 # Japan UTC+9 02:00 control; not historical LMT
  tr=np.array([s.calc_ut(t,p,flags)[0][0] for *_,p in rows])
  er=wrap(L-L[0]-wrap(tr-tr[0]))
  print(d,rdate(t),tr,er,"pair residual",wrap(L[-1]-L[-2]-wrap(tr[-1]-tr[-2])),"opposite hypotheses",wrap(er[-2:]+180))
# 1113 ring is an explicit Song proxy, not Japanese native host table.
# 1171 June 毕 is a reconstruction by Peng/Li, not original independently read.
# No historical Ziqi absolute position is generated.
