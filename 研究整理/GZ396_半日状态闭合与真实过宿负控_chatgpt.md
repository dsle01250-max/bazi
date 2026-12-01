# GZ396 半日闭合与真实过宿负控
前驱 77506ecce2efc68093f0776782482a5ccbb2ff32。继承GZ395冻结28宿时宽。Yano已有胃30→15修复交替解释，本轮新增单编辑非唯一穷举及真实月27等分过宿对抗。
第一制BS4.7连续6(奎娄胃昴毕觜)/12(参至房)/9(心至壁不含牛)，赋予长45中30短15须臾仅本轮比较代理，不是原文给逐宿时宽。与SKA第二制非牛27逐宿同9，交叉行45/30/15列45/30/15=[1,5,0]/[3,6,3]/[2,5,2]；NK同9，第一行[1,4,1]其余同。第一制代理总765=25.5日，仅反例不说古文实测月周期。
NK四类DN6,N6,DND6,ND9，27常规宿总54半日；牛特殊1m额外不属于完整半日状态。冻结45只DND、15只N、30可DN/ND，忽略牛插段的物理时间；SKA昼起内部0冲突末夜，夜起11冲突末昼；NK昼起0冲突末昼，夜起12冲突末夜。枚举任意常规一宿换为另一15/30/45、两种起始相位；闭合解6：昴30→15夜起、毕45→30夜起、壁45→30昼起、奎30→15昼起、娄30→15昼起、胃30→15昼起。只固定昼起仍4解；若固定其他NK已知类型，则不是此自由模型。胃减半修复但非仅由闭合唯一推出。牛1m造成实际27日+48min、牛6m造成额外4.8h；不称严格天文日夜闭合。
实际Python Swiss2.10.03 Moshier/Lahiri 2000-01-01 12UT到2020-01-01 12UT，6h网格，Brent求根，现代27等分13又1/3°，以娄为0。7219交界根、7218完整过宿间隔，0.86723405635..1.13293720363日（20.813617..27.190493h），均1.01195450492日；短于1日3416，其余3802。以现代同名等分宿对古时宽原数预测，MAE/RMSE小时、误差≤6h数：第一制代理7.53488386/9.30926707/3206；SKA5.89788531/7.88563466/4277；NK6.28948629/8.23069187/4010；固定24h 1.71198920/1.94214709（全部≤6h）；固定27.321662/27日 1.70692356/1.92083837（全部≤6h）。等分模型中15/45误差必大于6h，非28不等宿空间验证。Lahiri现代坐标与古名义映射为比较约定，无古星历/经度拟合，不能据此说古时宽错或效验。每宿样本平均时长约24.0294..24.5755h。
实际Python核心分块已执行：
```python
import numpy as np,swisseph as swe
from scipy.optimize import brentq
from collections import Counter
names="昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁奎娄胃"
ska=np.array([30,45,30,15,45,30,15,30,30,45,30,30,15,45,30,15,30,30,45,6,30,30,15,30,45,30,30,30])
nk=ska.copy();nk[19]=1;nk[27]=15
idx=[i for i in range(28) if i!=19]
first={i:45 if i in [25,26,27,0,1,2] else 30 if 3<=i<=14 else 15 for i in idx}
for v in [ska,nk]:print(sum(first[i]==v[i] for i in idx),Counter((first[i],int(v[i])) for i in idx))
def check(v,start=0):
 phase=start;wrong=[]
 for i in idx:
  n=v[i]//15
  if n!=2 and phase!=(0 if n==3 else 1):wrong.append(names[i])
  phase=(phase+n)%2
 return wrong,phase
for v in [ska,nk]:print([(s,check(v,s)) for s in [0,1]])
sol=[]
for i in idx:
 for w in [15,30,45]:
  if w==ska[i]:continue
  v=ska.copy();v[i]=w
  for s in [0,1]:
   wrong,end=check(v,s)
   if not wrong and end==s:sol.append((names[i],int(ska[i]),w,s))
print(sol)
swe.set_sid_mode(swe.SIDM_LAHIRI)
j0=swe.julday(2000,1,1,12);j1=swe.julday(2020,1,1,12)
def moon(j):return swe.calc_ut(j,swe.MOON,swe.FLG_MOSEPH|swe.FLG_SIDEREAL)[0][0]
grid=np.arange(j0,j1+0.01,.25);ang=np.array([moon(float(j)) for j in grid])
unw=np.rad2deg(np.unwrap(np.deg2rad(ang)));step=360/27;bins=np.floor(unw/step).astype(int);roots=[]
for i in np.where(np.diff(bins)!=0)[0]:
 assert bins[i+1]-bins[i]==1
 target=(bins[i]+1)*step
 def f(t):return (moon(t)-target+180)%360-180
 roots.append((bins[i]+1,brentq(f,grid[i],grid[i+1],xtol=1e-9)))
dur=np.diff([r[1] for r in roots]);nm27=names.replace("牛","")
h=[nm27[(nm27.index("娄")+r[0])%27] for r in roots[:-1]];lookup={n:i for i,n in enumerate(names)}
print(swe.version,len(roots),len(dur),min(dur),max(dur),np.mean(dur),np.sum(dur<1),np.sum(dur>=1))
for label,v in [('first',first),('SKA',ska),('NK',nk)]:
 pred=np.array([v[lookup[x]]/30 for x in h]);print(label,np.mean(abs(dur-pred))*24,np.sqrt(np.mean((dur-pred)**2))*24,np.sum(abs(dur-pred)<=.25))
for x in [1,27.321662/27]:print(x,np.mean(abs(dur-x))*24,np.sqrt(np.mean((dur-x)**2))*24)
print([(n,round(float(np.mean(dur[np.array(h)==n]))*24,4)) for n in nm27])
```
保存整合脚本未独立CLI/CI。GZ397优先T397大方等大集经274–275古宿时宽异文、Brahmagupta与Garga/Utpala不等宿坐标规则及真实不等宿界对抗（古表若只给时宽则先建独立星距代理，不用归一化后反验同一时宽）；查P273/P383/P308旧账，避免重复现代等分。