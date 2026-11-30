# GZ382 五行局未知命宫联合逆向
前驱 6dc5b23663b470694cf24793b55d647288e529d4。
继承P319/P376，y=年柱0..59，p=命宫子0..11，C=(12y+2+((p−2)mod12))mod60，J=N(C)五行，M=B(p)=min(p,12−p)，S=y%6身主，H=y%4天马类别，A=B(y%12)生年北斗分类（跨文本条件对照），E=通常命宫支五行，N=年纳音，D=floor(y/10)旬，K=y%5。60×12=720形式状态，不是720真实命盘。
实际V8联合键：
p+J+S 360键各2，无年唯一；
p+J+S+A 660（600单60双），p+J+S+H 720单；
M+J+S 210（60双150四），年唯一0、宫唯一120状态；
M+J+S+H 420（120单300双），年唯一240、宫唯一120状态；
M+J+S+A 385（100单260双25四），年唯一200；
M+J+S+H+E 720单；
M+J+S+H+N 660（600单60双），年唯一720、宫唯一600；
M+J+S+N 330（300双30四）；
p+J+S+N 360仍各2；p+J+S+D 720单；
M+J+S+H+D 或 +K 均660、年唯一720、宫唯一600。
已知p时J给y mod5，S/H给y mod12，CRT唯一y mod60，P319已有组成结论，本轮不是首创。p+J+S候选年差30，年纳音差30不变，生年北斗在卯酉反射仍碰撞。
未知p时反射配对p/q=丑亥、寅戌、卯酉、辰申、巳未；在相同J条件下，y mod5的差分别4/0/2/4/1（每对5个y余数全同）。当S+H固定生年支后，仍可有不同年干组。加年纳音后全720年柱唯一，但60组寅戌宫仍同键，同一y各1组。例甲子y0命寅C2丙寅火，命戌C10甲戌火，同命主禄存；原宫纳音名称不同。实际未另行全域枚举加30纳音名；根据剩余碰撞及C地址差8可解析排除寅戌同名，待独立复跑。E命宫地支五行能全排碰撞为实际枚举，不宣称史书同用此反演。
实际V8核心：
```js
const mod=(x,n)=>(x%n+n)%n,F=['金','水','火','土','木'],N=g=>{let q=Math.floor(mod(g,60)/2);return F[mod(q%5+1-[1,5,4][q%3],5)]},B=b=>Math.min(b,12-b),E=['水','土','木','木','土','火','火','土','金','金','土','水'];const rows=[];
for(let y=0;y<60;y++)for(let p=0;p<12;p++){const g=mod(12*y+2+mod(p-2,12),60);rows.push({y,p,j:N(g),m:B(p),s:y%6,a:B(y%12),h:y%4,e:E[p],n:N(y),d:Math.floor(y/10),k:y%5})}
function calc(keys){const map=new Map();for(let r of rows){let k=keys.map(x=>r[x]).join('|');map.set(k,[...(map.get(k)||[]),r])}let v=[...map.values()];return [keys.join('+'),map.size,v.reduce((o,x)=>(o[x.length]=(o[x.length]||0)+1,o),{}),v.filter(x=>new Set(x.map(r=>r.y)).size===1).reduce((s,x)=>s+x.length,0),v.filter(x=>new Set(x.map(r=>r.p)).size===1).reduce((s,x)=>s+x.length,0)]}
for(let k of ['pjs','pjsa','pjsh','mjs','mjsh','mjsa','mjshe','mjshn','mjsn','pjsn','pjsd','mjshd','mjshk'])console.log(calc(k.split('')));
for(let p=1;p<6;p++){let q=12-p;console.log(p,q,Array.from({length:5},(_,y)=>mod(rows.slice(0,60).find(r=>r.p===q&&r.j===rows[y*12+p].j).y-y,5)))}
```
实际分块运行上述等价核心，独立CLI/CI NOT_RUN。无真实出生日期、原刻或独立古盘。GZ383优先命主星名与其实际落宫两种字段，查全书L1255左辅右弼语义及捷览原刻，比较斗君（月将星）与月建月将/命宫转换，先查旧账，避免重复；区分星曜身份与位置。E4无新增/E5 OPEN。