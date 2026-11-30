# GZ386 动态水星昼夜与四主选择器
前驱 c8d91f410661b046363fb7b775b65531b2efc433。冻结曜序[日,月,火,水,金,木,土]，列昼、夜二行。C七政[[1,0,0,1,0,1,1],[0,1,1,0,1,0,0]]；P Phaladipika将C夜水置1；I BPHS将P金土昼夜互换。G托勒密固定六曜与C同，水星晨昼夕夜。1表示相应分类/强度条件成立，不是同一历史量纲或预测权重。BPHS与C固定六曜4/6同，Phala与C6/6同；水星始终强不是两派都归属的历史断言。
实际Python Swiss2.10.03 Moshier 2000-01-01至2020-01-01不含末端、日12UT 7305日，地心视回归黄经有向差 Mercury−Sun wrap[-180,180)。负3642，正3663，范围−27.78794174867062..27.376456388497985°；零0。晨夕仅黄经东西位置代理，不含真实晨昏能见、纬度或古历定义。每时刻人为配昼夜两状态，共14610个完整7曜掩码，102270个曜字段比较。C/G全表同7284/14610、单曜字段94944/102270；P/G7305/14610、94965/102270；I/G0/14610、65745/102270。P与G每时刻必有且仅一昼/夜完整匹配；C晨星日两表同、夕星日两表皆不同；I金土固定交换故整表零。C/P静态14字段13同，C/I9同。非实际生辰分布/术数效验。
实际Python：
```python
import swisseph as swe,numpy as np
j0=int(swe.julday(2000,1,1,12));j1=int(swe.julday(2020,1,1,12))
ds=np.array([((swe.calc_ut(j,swe.MERCURY,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0]+180)%360)-180 for j in range(j0,j1)])
print(swe.version,len(ds),np.sum(ds<0),np.sum(ds>0),np.min(ds),np.max(ds))
C=np.array([[1,0,0,1,0,1,1],[0,1,1,0,1,0,0]])
P=np.array([[1,0,0,1,0,1,1],[0,1,1,1,1,0,0]])
I=np.array([[1,0,0,1,1,1,0],[0,1,1,1,0,0,1]])
G=np.repeat(C[None,:,:],len(ds),axis=0);G[:,0,3]=ds<0;G[:,1,3]=ds>0
for name,v in [('China',C),('Phala',P),('BPHS',I)]:
 print(name,np.sum(G==v),G.size,np.sum(np.all(G==v,axis=2)),len(ds)*2,np.sum(v==C))
```
GZ385冻结40宫宿拓扑，命度/身度独立均匀枚举1600组合（不是实际天文分布，未加月轨/地平限制）。四主身份Q=(命宫主,命度主,太阴身星,身度主)，昼选择命度主、夜选择身度主的形式化选择器（原文仅优先）。同度主244组、不同1356组；同宫主250组（仅比较两个锚所属宫主，不是四主含身宫主）。度主各交段数土8日4月7木7金4火5水5，平方和244。带选择结果的Q键403种，31种两昼夜可行，372种唯一昼夜；不以选择器派生输出当独立出生信息，若实际文本记录选择角色名而非单曜身份，不存在此同名歧义。真实星历仅用于水星，不称真实四主模型验证。
实际V8：
```js
const X=["女虚危","斗牛女","尾箕斗","氐房心尾","轸角亢氐","张翼轸","柳星张","井鬼柳","毕觜参井","胃昴毕","奎娄胃","危室壁奎"],D="土土木火金水日月水金火木",S="木金土日月火水",names="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸";
const seg=X.flatMap((xs,p)=>[...xs].map(x=>({p,x,c:D[p],d:S[names.indexOf(x)%7]})));let same=0,sameC=0,counts={};for(let a of seg)for(let b of seg){same+=+(a.d===b.d);sameC+=+(a.c===b.c);for(let night of [0,1]){let sel=night?b.d:a.d,k=[a.c,a.d,"月",b.d,sel].join();let v=counts[k]||new Set();v.add(night);counts[k]=v;}}console.log(seg.length,same,sameC,Object.keys(counts).length,Object.values(counts).filter(v=>v.size===2).length,Object.values(counts).filter(v=>v.size===1).length)
```
实际核心已分块执行，整合CLI/CI NOT_RUN。无新原刻/独立史盘，E4无新增/E5 OPEN。GZ387优先319纸草已有P311/312之外未验的宫主/界主/三方主实际字段及异常，独立实录与标准算法逐项盲比；并核七政古盘命度及昼夜实际主星选择，若证据不足不机械延伸形式枚举。