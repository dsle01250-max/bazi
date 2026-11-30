# GZ388 有向弧修正与离散投射反例
前驱 22ce5b28151a9276521963907303b832d17d085d。基础L(A,U,V)=A+V−U mod360；Balabhadra T=L+30I((A−U)mod360>(V−U)mod360) mod360；闭区间，U=V视零弧仅含U为本轮边界候选，不锁原术退化。原日/夜例普通314/10°，修正344/10°，2/2。T非全局固定相移；正常两向弧互补，F_T+D_T=2A+30 mod360；端点两项不加，U=V且A≠U两项都加。
实际V8固定A0、360²整数S/M共129600组，F修正64620组；和0/30/60分别719/128522/359。联合(F_T,D_T)721键，其中365键唯一日月离角、356键有2离角；仅形式格点，非实际人口或天文分布。普通F,D和恒2A，已知A时单独F即可逆离角；T对离角一般存在差30的两个候选，必须结合额外天体锚/分支状态。去A时普通A模180，T通常同样二解但相对普通反演减15°；边界需分流。
GZ387冻结319角分A=处女10°57′、F=摩羯9°35′、D=金牛12°19′、E=双鱼23°58′、N=狮子15°15′、C=巨蟹23°54′、V=金牛19°36′、S=射手5°5′。月巨蟹26°22′复原值，按夜D−A=M−Sun反推Sun天蝎25°（同一公式派生而非独立原墨）。T夜F仍摩羯9°35′，反向教师/知识T为双子12°19′而非纸草D金牛12°19′，不可能用该加宫规则同时解释两点（非退化）。印度名誉夜T(A,Jup,F)=摩羯16°52′，与希腊胜利金牛19°36′不同，语义并非完全同一。
比鲁尼§476以同319夜输入（木修处女3°40′土白羊3°43′）复算：友爱A+F−D=金牛8°13′，与E有向残差−2655′；困厄A+D−F=摩羯13°41′，与N残差−8906′；火A+Mars−F、木A+D−Jup、土A+Sat−F与C/V/S全同，福灵同。五同二异但火/木/土含复原字段，非5个独立古盘盲验。金水分别相差44°15′、148°26′，同曜不同功能，不说历史算法错误。
新离散化实验：连续L与T后按floor(angle/30)分宫，对照先把A/U/V取整宫再计算B=floor(A/30)+floor(V/30)−floor(U/30) mod12。旋转30°保持结果，固定A在首宫0..29度，U/V各0..359，共3888000整数度组合。B与L同2593440（66.7037037%），B与T同1621710（41.7106481%）。双模型命中指示[L,T] 10:1294020,11:1299420,00:972270,01:322290。此为量化负控，不是七政斗标的历史误差；斗标以月建宫、时支为输入，不是实际黄经，代数均属Z12的A+V−U但三种锚点物理含义不同。GZ83已证正月卯时斗标未。未找到七政直接使用福点/灵点连续差的原术，不用类似结构推直接来源。
实际V8分块等价代码：
```js
const mod=(x,n=360)=>(x%n+n)%n;
function L(a,u,v){return mod(a+v-u)}
function T(a,u,v){return mod(L(a,u,v)+(mod(a-u)<=mod(v-u)?0:30))}
let hist={},pairs=new Map(),corr=0;
for(let s=0;s<360;s++)for(let m=0;m<360;m++){let f=T(0,s,m),d=T(0,m,s),key=mod(f+d);hist[key]=(hist[key]||0)+1;let k=[f,d].join();let v=pairs.get(k)||new Set();v.add(mod(m-s));pairs.set(k,v);corr+=+(f!==L(0,s,m))}
console.log(hist,pairs.size,[...pairs.values()].reduce((o,v)=>(o[v.size]=(o[v.size]||0)+1,o),{}),corr);
console.log([[250,128+10/60,192+10/60],[74,192+10/60,128+10/60]].map(([a,u,v])=>[L(a,u,v),T(a,u,v)]));
let basic=0,corrected=0,counts={};
for(let a=0;a<30;a++)for(let u=0;u<360;u++)for(let v=0;v<360;v++){let l=L(a,u,v),t=T(a,u,v),b=mod(Math.floor(v/30)-Math.floor(u/30),12),x=Math.floor(l/30)===b,y=Math.floor(t/30)===b;basic+=+x;corrected+=+y;let k=[x,y].map(Number).join("");counts[k]=(counts[k]||0)+1}
console.log(basic,corrected,counts);
const q=x=>mod(x,21600),lon=(s,d,m)=>1800*s+60*d+m,fmt=x=>{x=q(x);return [Math.floor(x/1800),Math.floor(x%1800/60),x%60]},A=lon(5,10,57),F=lon(9,9,35),D=lon(1,12,19),E=lon(11,23,58),N=lon(4,15,15),C=lon(3,23,54),V=lon(1,19,36),S=lon(8,5,5),p={金:lon(6,29,18),水:lon(8,13,53),火:lon(7,22,32),木:lon(5,3,40),土:lon(0,3,43)},m=lon(3,26,22),s=q(m-(D-A));
function Tm(a,u,v){return q(a+v-u+(q(a-u)<=q(v-u)?0:1800))}
let pred=[q(A+F-D),q(A+D-F),q(A+p.火-F),q(A+D-p.木),q(A+p.土-F)],raw=[E,N,C,V,S];console.log(fmt(s),fmt(m),pred.map(fmt),raw.map((r,i)=>q(r-pred[i]+10800)-10800),[Tm(A,m,s),Tm(A,s,m),Tm(A,p.木,Tm(A,m,s))].map(fmt));
```
保存整合代码为实际执行分块等价式，未单独CLI/CI。GZ389优先Tājika递归Sahama多锚关系与阿拉伯原表（严格功能名、可选锚、昼夜与分支），以Gansten明确的构型拆分传播链作正控，再找中国七政独立虚点/神煞输入与离散化是否保留对应不变量。若无独立原术则转新古盘，不无限枚举派生项。E4无新增/E5 OPEN（中国历史归属）。