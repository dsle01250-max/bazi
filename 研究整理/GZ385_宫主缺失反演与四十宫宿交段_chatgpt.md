# GZ385 缺失去向与宫宿双层
前驱 23d0ef737ef741a8c9f89406779b8c5215743b2c。旧GZ384固定D=[4,3,2,1,0,2,3,4,5,6,6,5]白羊0、曜日月水金火木土0..6；a上升，F_i=P[D(a+i)]−a mod12。枚举每个12古例全部4096保留掩码，候选a要求同守护星的可见去向相同。必要天文过滤：太阳/水星循环星座间距≤1，太阳/金星≤2，水/金≤3（共同可能太阳星座的必要条件），并非精确距日角约束或全星历可行。三条件在太阳已观测时水金条件冗余。未知方向本轮未重新枚举。
实际Python 49152掩码，按保留数量k的[总,仅结构唯一,加天文正确唯一]：
0:12,0,0
1:144,0,0
2:792,0,0
3:2640,0,0
4:5940,0,7
5:9504,0,469
6:11088,303,2969
7:9504,1302,5430
8:5940,1939,4683
9:2640,1335,2375
10:792,532,757
11:144,120,142
12:12,12,12
全部原始a未排除，空候选0；古例原文P的水日间距0/1、金日0/1/2。派生F非独立残盘。
实际Swiss2.10.03 Moshier 2000-01-01至2020-01-01不含末端，日12UT、地心回归黄道、7曜各7305日，12个形式a=87660行，非真实地点上升。全部字段唯一80400→87036，交替mask1365六宫0→144，前8 mask255 29842→72999，原a全保留。全字段候选分布原1:80400,2:7248,12:12；过滤1:87036,2:612,12:12。六宫隔位不含任何同守护星重复行，结构全12候选；不能单靠字段数量判断。非人口比例、非古历复原。
实际Python核心（将GZ384数组显式保留）：
```python
import numpy as np, swisseph as swe
D=np.array([4,3,2,1,0,2,3,4,5,6,6,5])
cases=[[2165,3,[1,0,1,3,3,9,3]],[2171,4,[10,7,10,10,10,7,0]],[2178,4,[1,10,1,0,11,5,0]],[2186,6,[8,3,8,6,5,8,8]],[2196,1,[9,8,9,8,10,6,7]],[2203,6,[3,1,3,5,4,4,11]],[2216,8,[1,10,1,3,3,5,4]],[2224,8,[7,0,7,8,4,11,5]],[2228,6,[9,8,9,10,5,3,8]],[2234,1,[1,10,2,1,2,6,3]],[2240,3,[2,9,2,3,10,7,10]],[2246,11,[10,7,9,9,9,7,3]]]
pairs=[[(i,j) for i in range(12) for j in range(i+1,12) if D[(i+a)%12]==D[(j+a)%12]] for a in range(12)]
masks=np.arange(4096); pop=np.array([int(m).bit_count() for m in masks])
def gap(a,b):return min((a-b)%12,(b-a)%12)
def mask_valid(f,a,astro=False):
 flags=np.ones(4096,dtype=bool)
 for i,j in pairs[a]:
  if f[i]!=f[j]:flags &= (masks & ((1<<i)|(1<<j)))!=((1<<i)|(1<<j))
 if astro:
  ix={v:np.where(np.roll(D,-a)==v)[0] for v in [0,2,3]}
  for u,v,g in [(0,2,1),(0,3,2),(2,3,3)]:
   for i in ix[u]:
    for j in ix[v]:
     if gap(f[i],f[j])>g:flags &= (masks & ((1<<i)|(1<<j)))!=((1<<i)|(1<<j))
 return flags
agg=np.zeros((13,5),int)
for line,a,p in cases:
 f=(np.array(p)[np.roll(D,-a)]-a)%12
 v=np.array([mask_valid(f,b) for b in range(12)])
 w=np.array([mask_valid(f,b,True) for b in range(12)])
 for k in range(13):
  q=pop==k
  agg[k]+=[q.sum(),np.sum((v.sum(axis=0)==1)&q),np.sum((w.sum(axis=0)==1)&w[a]&q),np.sum(~w[a]&q),np.sum((w.sum(axis=0)==0)&q)]
print(agg)
j0=int(swe.julday(2000,1,1,12));j1=int(swe.julday(2020,1,1,12))
bodies=[swe.SUN,swe.MOON,swe.MERCURY,swe.VENUS,swe.MARS,swe.JUPITER,swe.SATURN]
P=np.array([[int(swe.calc_ut(j,b,swe.FLG_MOSEPH)[0][0]//30) for b in bodies] for j in range(j0,j1)],dtype=np.int8)
F=np.concatenate([(P[:,np.roll(D,-a)]-a)%12 for a in range(12)]);true=np.repeat(np.arange(12),len(P))
for mask in [4095,1365,255]:
 vis=[i for i in range(12) if mask>>i&1];V=[];W=[]
 for a,pp in enumerate(pairs):
  valid=np.ones(len(F),bool)
  for i,j in pp:
   if i in vis and j in vis:valid &= F[:,i]==F[:,j]
  ast=valid.copy();ix={v:[i for i in vis if D[(i+a)%12]==v] for v in [0,2,3]}
  for u,v,g in [(0,2,1),(0,3,2),(2,3,3)]:
   if ix[u] and ix[v]:
    dif=(F[:,ix[u][0]]-F[:,ix[v][0]])%12
    ast &= np.minimum(dif,12-dif)<=g
  V.append(valid);W.append(ast)
 V=np.array(V);W=np.array(W);ok=W[true,np.arange(len(F))]
 print(mask,(V.sum(axis=0)==1).sum(),((W.sum(axis=0)==1)&ok).sum(),(~ok).sum())
```
宫宿拓扑：据星宗整数过宫句，不使用疑误宿宽/连续古度。子0宫的宿组X=["女虚危","斗牛女","尾箕斗","氐房心尾","轸角亢氐","张翼轸","柳星张","井鬼柳","毕觜参井","胃昴毕","奎娄胃","危室壁奎"]，宫主D="土土木火金水日月水金火木"，度主角0循环S="木金土日月火水"。40交段，身份(D,S)31键22单9双；(宫支,S)40唯一。双碰撞土土(子女/丑女)、木火(寅尾/亥室)、木水(寅箕/亥壁)、木木(寅斗/亥奎)、火土(卯氐/戌胃)、金土(辰氐/酉胃)、水月(巳张/申毕)、水火(巳翼/申觜)、水水(巳轸/申参)。同主6类9段，月月不存在。子虚土日唯一，与卷10术例一致；巳轸水水及巳翼水火各有申候选，与卷6同/异主示例一致；原文例为说明性而非历史出生实测。无角距精确复原。
实际V8：
```js
const X=["女虚危","斗牛女","尾箕斗","氐房心尾","轸角亢氐","张翼轸","柳星张","井鬼柳","毕觜参井","胃昴毕","奎娄胃","危室壁奎"],D="土土木火金水日月水金火木",S="木金土日月火水",names="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸";let m=new Map(),n=new Map();for(let p=0;p<12;p++)for(let x of X[p]){let v=S[names.indexOf(x)%7],k=D[p]+v;m.set(k,[...(m.get(k)||[]),[p,x]]);let k2=p+v;n.set(k2,[...(n.get(k2)||[]),x])}console.log(m.size,n.size,[...m].filter(([k,v])=>v.length>1))
```
实际分块已运行，归档整合CLI/CI NOT_RUN。下一GZ386优先宫宿双主身份→实际星位的联合约束，明确身星月、身度主、昼夜主从，比较希腊sect与印度不同主宰输入，不将同名当历史来源；优先独立古例与真实星历筛选（不无限枚举自派生字段）。E4无新增/E5 OPEN。