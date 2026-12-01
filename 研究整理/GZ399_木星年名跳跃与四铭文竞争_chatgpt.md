# GZ399 木星偕日升、年名与平宫竞争
前驱 8ce9d8d1aeeb36073b3dac23908e8ad2af484df5。冻结GZ397三宿界：A等分、B Garga、C Brahma，娄0现代Lahiri代理。十二年名从昴起 groups=["昴毕","觜参","井鬼","柳星","张翼轸","角亢","氐房","心尾","箕斗","女虚","危室壁","奎娄胃"]。C牛特殊按Dikshit 15/19前Asadha、4/19后Sravana（把固定4.2375°按比例分配的本轮约定，不锁古表秒数）。Garga/Parāśara异组未实算。旧Dikshit四黄经 A3/4 B4/4 C4/4（475等分亢/Caitra，其余三同），旧平宫2/4（Fleet原判断）。无纪年Bhumara两候选117°4′及121°30′三模型均Magha，不能作两独立例。
新实际Python 4日期固定儒略12UT采样，寻找过去450日最后一次太阳领先木星正向穿越阈值角。9°与11° A/B各2/4、C3/4；13°与15°均2/4（475本年过阈值在赠地日之后，退到474事件；528退到527）。11°最近事件475-10-18 17.9107367UT λ192.8463° A亢 B亢 C氐，481-04-04 12.6847348UT 2.1827° 三娄；510-10-01 6.9841878UT 175.3505° 三角；528-03-18 19.5584910UT 345.8473° 三壁（Bhādrapada非铭文Āśvayuja）。旧Dikshit 347°45′距B奎起346°40′及C约346°49′边界不远；现代11°代理未到奎。并非否定铭文或史学家历元，古历表、可见性、时刻、黄道零点未锁，12UT只是日期代表，尤其475/528邻晨出日期敏感。9°/11°/13°/15°不是从铭文拟合。
400-01-01至600-01-01儒略12UT，11°代理183次，182间隔395.244826..403.102049d，均398.835438d。A年名步0/1/2=8/147/27；B12/140/30；C13/138/31。均无其他步。A/B同167/183，A/C159/183，B/C175/183。表明真实晨出代理年名有重复和跳跃，不是每太阳年+1，非实际观测频次。古平年公式每3750太阳年多44木星平年，平均85.22727太阳年多1；与晨出跳年机制方向和周期不同。12个五年组=60；不等中国干支10×12同余的历史证明。
实际Python核心分块等价：
```python
import swisseph as s,numpy as np
from scipy.optimize import brentq
from collections import Counter
s.set_sid_mode(s.SIDM_LAHIRI)
names="娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁奎"
groups=["昴毕","觜参","井鬼","柳星","张翼轸","角亢","氐房","心尾","箕斗","女虚","危室壁","奎娄胃"]
gn=["Karttika","Margasirsa","Pausa","Magha","Phalguna","Caitra","Vaisakha","Jyestha","Asadha","Sravana","Bhadrapada","Asvayuja"]
gmap={h:i for i,hs in enumerate(groups) for h in hs}
g=np.array([1.5 if h in "毕井翼氐斗壁" else .5 if h in "胃参柳亢心危" else 0 if h=="牛" else 1 for h in names])
models={}
for k,b in [('A',360/27),('B',360/27),('C',47435/3600)]:
 v=g.copy()
 if k=='A':v=(v>0).astype(float)
 v*=b
 if k=='C':v[names.index('牛')]=360-v.sum()
 models[k]=np.r_[0,np.cumsum(v)]
def hlabel(x,e):return names[np.searchsorted(e,x%360,side='right')-1]
def yearidx(x,e):
 h=hlabel(x,e)
 if h=='牛':
  i=names.index(h)
  return 8 if x<e[i]+(e[i+1]-e[i])*15/19 else 9
 return gmap[h]
def row(x):return [(hlabel(x,e),gn[yearidx(x,e)]) for e in models.values()]
old=[(475,10,18,195+24/60,'Vaisakha'),(481,4,6,4+21/60,'Asvayuja'),(510,9,30,177+47/60,'Caitra'),(528,3,19,347+45/60,'Asvayuja'),(508,7,29,117+4/60,'Magha'),(520,8,3,121+30/60,'Magha')]
for y,m,d,x,exp in old:print(y,x,exp,row(x))
def lon(t,p):return s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_SIDEREAL)[0][0]
def elong(t):return (lon(t,s.SUN)-lon(t,s.JUPITER)+180)%360-180
def roots(t0,t1,angle):
 grid=np.arange(t0,t1+1,1.)
 vals=[elong(t)-angle for t in grid]
 return [brentq(lambda t:elong(t)-angle,grid[i],grid[i+1],xtol=1e-8) for i in range(len(grid)-1) if vals[i]<=0<vals[i+1] and vals[i+1]-vals[i]<10]
grants=[(475,10,19,'Vaisakha'),(482,3,7,'Asvayuja'),(511,1,3,'Caitra'),(528,3,19,'Asvayuja')]
for a in [9,11,13,15]:
 for y,m,d,exp in grants:
  t=s.julday(y,m,d,12,s.JUL_CAL);r=roots(t-450,t,a)[-1];print(a,y,s.revjul(r,s.JUL_CAL),lon(r,s.JUPITER),row(lon(r,s.JUPITER)))
t0=s.julday(400,1,1,12,s.JUL_CAL);t1=s.julday(600,1,1,12,s.JUL_CAL);rs=roots(t0,t1,11)
print(len(rs),np.diff(rs).min(),np.diff(rs).mean(),np.diff(rs).max())
for k,e in models.items():
 ys=[yearidx(lon(r,s.JUPITER),e) for r in rs];print(k,Counter((b-a)%12 for a,b in zip(ys,ys[1:])),Counter(ys))
print([(k,l,sum(yearidx(lon(r,s.JUPITER),models[k])==yearidx(lon(r,s.JUPITER),models[l]) for r in rs)) for k,l in [('A','B'),('A','C'),('B','C')]])
```
实际分块执行，保存整合未独立CLI/CI。GZ400优先古印度木星平年60年名公式、五年yuga与中国岁星/太岁超辰原术对抗，查汉书律历志/淮南子天文训/史记天官书及GZ255旧账，分别太阳年、平均木星宫年、晨出周期、恒星/回归、方向与编号；如可取Dikshit原历法平参数再核铭文。禁止由60同数推同源。E4无新增/E5 OPEN。
