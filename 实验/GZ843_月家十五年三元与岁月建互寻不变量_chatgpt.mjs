import fs from 'node:fs';
function run(a,b){
const mod=(n,k)=>((n%k)+k)%k,wrap=n=>mod(n-1,9)+1,S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",gz=k=>S[mod(k,10)]+B[mod(k,12)];
const rows=Array.from({length:2160},(_,t)=>{const y=Math.floor(t/12),m=t%12+1,g=mod(t+2,60),c=wrap(8-t),A=wrap(1-y),G=y%60;return{t,y,m,g,c,A,G,monthGz:gz(g),yearGz:gz(G),invariant:mod(g+c,3),yearInMonth:wrap(5+A-c),monthInYear:wrap(5+c-A)}});
const fields=[["g"],["c"],["g","c"],["G","c"],["A","g"],["A","g","c"],["G","g","c"],["G","A","g","c"],["yearInMonth","monthInYear"],["g","c","yearInMonth"]];
const fibers=fields.map(keys=>{const m=new Map();for(const x of rows){const k=keys.map(k=>x[k]).join(",");m.set(k,(m.get(k)||0)+1)}return{keys,count:m.size,sizes:[...new Set(m.values())].sort((a,b)=>a-b)}});
const starts=[0,5,10,15].map(y=>rows[y*12]);const r924={y:924,g:2,c:a.source924.monthStart,A:a.source924.yearStart,predicted:wrap(8-12*(924-1684)),expectedInvariant:1,actualInvariant:mod(2+a.source924.monthStart,3)};
const phases=Array.from({length:9},(_,delta)=>({delta,possiblePairs:new Set(rows.slice(0,180).map(x=>x.g+","+wrap(x.c+delta))).size,match924:rows.slice(0,180).filter(x=>x.g===r924.g&&wrap(x.c+delta)===r924.c).map(x=>x.t),firstMonthMatch924:wrap(r924.predicted+delta)===r924.c}));
const p=Array.from({length:9},(_,i)=>i+1).flatMap(Y=>Array.from({length:9},(_,i)=>i+1).map(M=>({Y,M,yearInMonth:wrap(5+Y-M),monthInYear:wrap(5+M-Y)})));
const shifts=Array.from({length:60},(_,y)=>{const trueC=wrap(8-12*y),stemC=wrap(8-12*(y%10));return{y,gz:gz(y),trueC,stemC,match:trueC===stemC}});
const checks=[a.source924.monthStart===4,b.checks.every(Boolean),rows.every(x=>x.invariant===1),fibers[2].count===180&&fibers[2].sizes.join()==="12",starts.map(x=>x.c).join()==="8,2,5,8",r924.actualInvariant===0&&r924.predicted===2,phases.filter(x=>x.match924.length).map(x=>x.delta).join()==="2,5,8",p.every(x=>x.yearInMonth+x.monthInYear===10),new Set(p.map(x=>x.yearInMonth+","+x.monthInYear)).size===9,shifts.filter(x=>x.match).length===20,shifts[10].trueC!==shifts[10].stemC,fibers[7].count===2160];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,fibers,starts,r924,phases,shifts:shifts.slice(0,12)}));
return{scope:"Later Qing named-month and annual common epoch, not native 924 full calendar; S2404 electronic text 丙寅 and reconstructed center four from same witness, no original image. Stem-only reset candidate inferred from Qing criticism, not independent full Zongjing reconstruction. Year/month mutual lookup per Qing example; no selection efficacy claim. 2160 nominal months, leap not independently advanced. Relative phase compatibility not historical source identification.",rows,fibers,starts,r924,phases,mutual:p,shifts,checks};}
const paths=["原始证据/GZ787_九宫三元相位与年紫白异接口及唐九宫贵神实际输出_chatgpt.json","原始证据/GZ842_同光闰正闰腊与月九宫周期门控实际输出_chatgpt.json"];
console.log(JSON.stringify(run(...paths.map(p=>JSON.parse(fs.readFileSync(new URL('../'+p,import.meta.url),'utf8')))),null,2));
