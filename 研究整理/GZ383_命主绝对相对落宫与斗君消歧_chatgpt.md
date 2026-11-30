# GZ383 命主绝对相对落宫与斗君消歧
前驱 1fd39066a1570a2df9332e8da1cd56548b8009d2。旧P303/304/317/378/379斗君及辅星关系保留。
GZ382基础键Q=(命主B(p),五行局J,身主y%6,天马y%4)，420键；Q+年纳音660键。继承P376 Z(k,d)=1+ceil(d/k)+(-1)^r*r mod12、r=k ceil(d/k)−d；天府P=4−Z；按B索引命主落宫L=[P+2,P+3,禄存(y%10),4+h,Z−7,Z−4,P+10] mod12；禄存表[2,3,5,6,5,6,8,9,11,0]。相对坐标R=L−p mod12，实际功能宫逆序索引为−R。全60年×12宫×30日×12时支259200形式状态，非真实历法样本，30日是否实际存在不在本轮。
实际V8每固定(d,h)720状态，共360次，全部输出Q+L420，Q+R720，Q+N+L660，Q+N+R720。绝对L没有增加Q的区分数；Q中每一碰撞的同J同命主身份给同主星位置，文曲固定h，禄存寅戌同年干组且同支。Q+R在固定d,h全逆；相对字段本身依赖命宫，不是独立天文输入。
汇总隐藏d,h，以键→不同(y,p)集合，Q+L 4380键（1440单/2940双），Q+R4440（1560单/2880双），Q+N+L7260（7200单/60双），Q+N+R7320（全单）；键数是跨日时的不同观察键，不是年宫状态数，不能与720直接比。最后60双为寅戌。甲子寅戌同火局、禄存皆在寅，寅命相对命宫，戌命相对官禄宫（逆排十二功能宫，戌−寅=8 mod12）；用户界面早期图误写财帛，明确勘误。
斗君D=e+2−p，实际V8固定独立已知流年e各12次：Q+D720、Q+(D−p)660、Q+N+D720、Q+N+(D−p)720；以e=y%12本命年代理同。若e未观测并任意取12支，绝对D不能约束p（每p都有e解）。相对D−p=e+2−2p，只得p mod6；对Q反射卯酉仍碰撞，Q+N剩寅戌则可消。与P379已知公式不同的新量为未知命宫联合消歧。形式共同锚e+1−m下，斗君+h，六壬式盘−h，1728组未反射288同（h0/6），反射h→−h全1728；人为共同锚非真实月将/流年同步，不证传播。
实际V8核心（各分块已实际执行）：
```js
const mod=(x,n)=>(x%n+n)%n,F=['金','水','火','土','木'],N=g=>{let q=Math.floor(mod(g,60)/2);return F[mod(q%5+1-[1,5,4][q%3],5)]},B=p=>Math.min(p,12-p),L=[2,3,5,6,5,6,8,9,11,0],K={水:2,木:3,金:4,土:5,火:6};
const z=(k,d)=>{let a=Math.ceil(d/k),r=k*a-d;return mod(1+a+(-1)**r*r,12)};
let pooled=Array.from({length:4},()=>new Map()),stats={};
for(let h=0;h<12;h++)for(let d=1;d<=30;d++){let sets=Array.from({length:4},()=>new Set());for(let y=0;y<60;y++)for(let p=0;p<12;p++){let j=N(12*y+2+mod(p-2,12)),b=B(p),s=y%6,t=y%4,n=N(y),Z=z(K[j],d),P=mod(4-Z,12),lord=mod([P+2,P+3,L[y%10],4+h,Z-7,Z-4,P+10][b],12),base=[b,j,s,t],full=[...base,n];
let keys=[[...base,lord],[...base,mod(lord-p,12)],[...full,lord],[...full,mod(lord-p,12)]];
keys.forEach((x,i)=>{let k=x.join('|');sets[i].add(k);let a=pooled[i].get(k)||new Set();a.add(y*12+p);pooled[i].set(k,a)})}
let k=sets.map(s=>s.size).join();stats[k]=(stats[k]||0)+1}
console.log(stats,pooled.map(m=>[m.size,[...m.values()].reduce((a,v)=>(a[v.size]=(a[v.size]||0)+1,a),{})]));
for(let e=0;e<12;e++){let s=Array.from({length:4},()=>new Set());for(let y=0;y<60;y++)for(let p=0;p<12;p++){let k=[B(p),N(12*y+2+mod(p-2,12)),y%6,y%4],n=N(y),D=mod(e+2-p,12),R=mod(D-p,12);[[...k,D],[...k,R],[...k,n,D],[...k,n,R]].forEach((x,i)=>s[i].add(x.join()))}console.log(e,s.map(x=>x.size))}
let same=0,reverse=0;for(let e=0;e<12;e++)for(let m=1;m<=12;m++)for(let h=0;h<12;h++){let d=mod(e+1-m+h,12);same+=+(d===mod(e+1-m-h,12));reverse+=+(d===mod(e+1-m-(-h),12))}console.log(same,reverse);
```
CLI/CI NOT_RUN。无新Swiss。GZ384优先查同一古命盘的功能宫名/绝对支/星名字段，避免再无限枚举自身派生字段；比较七政、印度及希腊占星的宫主身份→实际位置→相对宫位，先审GZ/P旧账。斗君与月将输入分层保留，历史传播未证。