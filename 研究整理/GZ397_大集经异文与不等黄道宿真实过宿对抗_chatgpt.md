# GZ397 不等黄道宿真实过宿对抗
前驱 c7e959abcf2fe892d54019ff6bf5adf77559b747。昴0名序冻结，SKA831，NK811；T397逐项771=5×45+8×15+14×30+6，斗35候选761；与SKA同23/28、22/28，异觜参井翼角及候选斗。总折25.7/25.3666667日；删牛765/755，不强补。T397总结45五宿支持本字45、其余版本三十五冲突留档。
Sewell&Dikshit1896角度独立表：直接按长"毕井翼氐斗壁"短"胃参柳亢心危"余常宽，Garga 27普通权重合810须臾形式、与SKA常规27仅胃异；实际验证由SKA改胃/删牛的向量与独立角度表直接编码相同，非拟合。Garga基准360/27，Brahma基准47435/3600度，牛补余4.2375°。保留1896表半秒差及井比例栏异文。角度规则与时宽结构可能有共同历史数学基础，非独立实际观测空间宽。
实际Python Swiss Moshier/Lahiri 2000-01-01 12UT至2020-01-01 12UT，6h网格展开黄经，Brent逐边界根，固定娄0无拟合。Garga7219根7218区间，10.430139..40.755062h；Brahma7487根7486区间，6.629579..40.280139h，牛268区间均7.810313h。模型MAE/RMSE小时（SKA,NK,T397,T397斗35,固定24）：Garga [2.118215,3.063781]/[1.710417,2.045324]/[5.343777,9.194701]/[5.568100,9.349931]/[6.347134,8.343049]；Brahma [2.130013,3.054117]/[1.874491,2.371393]/[5.193389,8.948698]/[5.397605,9.088547]/[6.622036,8.651362]。Brahma剔牛7218，SKA/NK/T397 MAE2.097329/1.683801/5.274445；牛单独3.010313/7.010313/3.010313h。SKA牛6m=4.8h、NK1m=.8h，均偏短，6m较近而非证实古史。Brahma常规觜/参/井/翼/角/胃/斗均23.828918/11.899298/35.652907/35.708797/23.900184/11.996377/36.403756h，反例不因换等分而消失。与GZ396等分结果排序变化，时宽评价取决于空间分区。非独立古代星距或古人实际误差，不判历史路径。
实际Python核心（实际分块执行，保存等价整合未另跑）：
```python
import numpy as np, swisseph as swe
from scipy.optimize import brentq
from collections import Counter
names="昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁奎娄胃"
ska=np.array([30,45,30,15,45,30,15,30,30,45,30,30,15,45,30,15,30,30,45,6,30,30,15,30,45,30,30,30])
t397=np.array([30,45,15,45,15,30,15,30,30,15,30,15,15,45,30,15,30,30,45,6,30,30,15,30,45,30,30,30])
nk=ska.copy();nk[19]=1;nk[27]=15
g=ska.copy();g[27]=15;g[19]=0
alt=t397.copy();alt[18]=35
g_direct=np.array([45 if h in "毕井翼氐斗壁" else 15 if h in "胃参柳亢心危" else 0 if h=="牛" else 30 for h in names])
assert np.array_equal(g,g_direct)
for v in [t397,alt]:print(v.sum(),Counter(v),sum(v==ska),[(names[i],ska[i],v[i]) for i in range(28) if v[i]!=ska[i]])
swe.set_sid_mode(swe.SIDM_LAHIRI)
j0=swe.julday(2000,1,1,12);j1=swe.julday(2020,1,1,12)
def moon(j):return swe.calc_ut(j,swe.MOON,swe.FLG_MOSEPH|swe.FLG_SIDEREAL)[0][0]
grid=np.arange(j0,j1+.001,.25);unw=np.rad2deg(np.unwrap(np.deg2rad([moon(float(t)) for t in grid])))
order=names[names.index("娄"):]+names[:names.index("娄")]
def times(w,labels):
 e=np.r_[0,np.cumsum(w)];assert abs(e[-1]-360)<1e-8
 ts=[];ls=[]
 for i,x in enumerate(e[:-1]):
  for n in range(int(np.floor((unw[0]-x)/360))+1,int(np.floor((unw[-1]-x)/360))+1):
   tar=x+360*n;q=np.searchsorted(unw,tar)
   ts.append(brentq(lambda t:(moon(t)-tar+180)%360-180,grid[q-1],grid[q],xtol=1e-9));ls.append(labels[i])
 perm=np.argsort(ts);return np.diff(np.array(ts)[perm]),np.array(ls)[perm][:-1],len(ts)
for lab in ['Garga','Brahma']:
 labels=order.replace("牛","") if lab=='Garga' else order
 w=np.array([g_direct[names.index(n)]/30*(360/27 if lab=='Garga' else 47435/3600) for n in labels])
 if lab=='Brahma':w[labels.index('牛')]=360-w.sum()
 d,h,n=times(w,labels);print(lab,n,d.min()*24,d.max()*24)
 for k,v in [('SKA',ska),('NK',nk),('T397',t397),('T397斗35',alt),('fixed24',np.ones(28)*30)]:
  pred=np.array([v[names.index(s)]/30 for s in h]);sel=h!='牛';err=abs(d-pred)*24
  print(k,err.mean(),np.sqrt(np.mean(err**2)),err[sel].mean(),err[~sel].mean() if np.any(~sel) else None)
 for s in "觜参井翼角胃牛斗":
  a=d[h==s]
  if len(a):print(s,len(a),a.mean()*24,w[labels.index(s)])
```
CLI/CI NOT_RUN。GZ398优先1896/1912所指862 Deogarh碑文历日木星宿及独立铭文测试，验证不等黄道宿实际使用、区分Garga/Brahma/等分（旧P273/P383坐标冻结），并查Brahmagupta Bhāskara原梵颂及牛宽异文。若碑文不可读，转实际恒星距星表（非按时宽生成），不得据形式一致归因中国传承。E4无新增/E5 OPEN。