# GZ380 模4日时纳音联合可逆与五虎对偶
前驱 74010709ee4b1f7b5798ba184843a702c7284fc4。
冻结甲子0、子0、H(g,h)=(12g+h)mod60、N(g)=F[(q%5+1-[1,5,4][q%3])mod5]，q=floor(g/2),F=[金,水,火,土,木]。固定物理时刻/时支，反事实日序+1使H+12；日柱纳音五类改变360/720，30名改变360/720；时柱纳音五类及30名改变720/720。时干+2、时支不变。实际时间不移动，真实天体不变；只有同样重算纪日宿才+1。不得把弦望历注退日直接用作出生换日。
新定理：q(H)=6g+floor(h/2) mod30，故 N(H)=F[(g+c(h))mod5]，c=[0,0,2,2,4,4,3,3,0,0,2,2]。已知时支时，时柱纳音与日柱mod5双射。对每h穷举60g，键g%4、N(g)、N(H)分别4/5/5；(g%4,N(g))20；(g%4,N(H))20；(N(g),N(H))25；三者60，十二h全同，720/720唯一恢复。先g%4和时纳音CRT得g mod20，再对g,g+20,g+40用日纳音选择唯一。冻结JDN+49/+11，X为角0值宿，g≡X+2(mod4)；非直接g≡X，需保留偏置。
旧GZ377漏检干支差4倍数，附日纳音剩2种/相位；本轮穷举差值只8/16/44/52出现（60g上次数40/20/20/40）。无一为5倍数，附独立时纳音即0/840（420积日×2），每h条件相同，实际720×59差值实验也为0。若日纳音、时纳音从同一个错误日柱同步重算则不是独立校验，不保证检测共同错位。若日柱缺失但保留独立三字段可作形式逆算，不等同真实出生时间恢复。
五虎对偶：立春年序y、寅月起m0..11，月柱M=(12y+m+2)%60，固定m，模4年余数+年纳音+月纳音同样每m60唯一，720/720；年序+1月纳音720/720变化。年宿的绝对锚需另证，不把值日宿套到年份。年月日时双钟若输入年/月标签混用会破坏约束。此轮没有重新跑节气/朔日真实星历，旧P364/GZ128相关测试保留。
实际V8代码：
```js
const mod=(x,n)=>(x%n+n)%n,F=['金','水','火','土','木'],N=g=>{let q=Math.floor(g/2);return F[mod(q%5+1-[1,5,4][q%3],5)]},H=(g,h)=>mod(12*g+h,60);
let day=0,hour=0,exactD=0,exactH=0;
for(let g=0;g<60;g++)for(let h=0;h<12;h++){
 let a=H(g,h),b=H(g+1,h);day+=+(N(g)===N((g+1)%60));hour+=+(N(a)===N(b));
 exactD+=+(Math.floor(g/2)===Math.floor(((g+1)%60)/2));exactH+=+(Math.floor(a/2)===Math.floor(b/2));}
console.log(day,hour,exactD,exactH);
for(let h=0;h<12;h++){
 const fs=[g=>g%4,g=>N(g),g=>N(H(g,h)),g=>[g%4,N(g)].join(),g=>[g%4,N(H(g,h))].join(),g=>[N(g),N(H(g,h))].join(),g=>[g%4,N(g),N(H(g,h))].join()];
 console.log(h,fs.map(f=>new Set(Array.from({length:60},(_,g)=>f(g))).size),Array.from({length:5},(_,g)=>N(H(g,h))).join(''));
}
let comp={},miss=0;
for(let g=0;g<60;g++)for(let t=4;t<60;t+=4)if(N(g)===N((g+t)%60)){comp[t]=(comp[t]||0)+1;for(let h=0;h<12;h++)miss+=+(N(H(g,h))===N(H((g+t)%60,h)));}
console.log(comp,miss);
for(let k of [0,2]){let hit=0;for(let h=0;h<12;h++){let map=new Map();for(let g=0;g<60;g++){let a=[g%4,N(g),N(H(g,h+k))].join();map.set(a,[...(map.get(a)||[]),g]);}for(let g=0;g<60;g++){let a=[g%4,N(g),N(H(g,h+k))].join();hit+=+(map.get(a).length===1&&map.get(a)[0]===g);}}console.log(k,hit);}
```
实际输出同日纳音360/720、同时纳音0/720，同30名360/0；12组[4,5,5,20,20,25,60]，差值8:40,16:20,44:20,52:40，miss0，k0/k2各720。保存代码为实际分块等价核心，独立CLI/CI NOT_RUN。
GZ381优先寻找早期禄命年/月日/时纳音分字段实证（五行精纪、敦煌、藏汉禄命），对抗两种父层残余地址与北斗/值宿/禄命身；检查星曜映射是独立输入还是从干支生成，不重复GZ377纳音纠错或P364夜子。E4无新增/E5 OPEN。