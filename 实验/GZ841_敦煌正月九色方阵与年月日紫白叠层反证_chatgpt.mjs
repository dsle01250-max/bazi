import fs from 'node:fs';
function run(old){
const wrap=x=>((x-1)%9+9)%9+1,base=[4,9,2,3,5,7,8,1,6],color=Object.fromEntries(old.typed.map(x=>[x.n,x.color])),obs="白白黄白绿紫碧黑赤".split("");
const orient=(a,k)=>{let b=a.slice();if(k>=4)b=b.map((_,i)=>b[3*Math.floor(i/3)+2-i%3]);for(let j=0;j<k%4;j++)b=b.map((_,i)=>b[3*(2-i%3)+Math.floor(i/3)]);return b;};
const plate=(c,s,k=0)=>orient(base.map(x=>wrap(c+s*(x-5))),k);
const trials=Array.from({length:9},(_,i)=>i+1).flatMap(c=>[1,-1].flatMap(s=>Array.from({length:8},(_,k)=>{const p=plate(c,s,k);return{c,s,k,p,score:p.filter((x,i)=>color[x]===obs[i]).length};})));
const fits=trials.filter(x=>x.score===9),best=Array.from({length:9},(_,i)=>({c:i+1,score:Math.max(...trials.filter(x=>x.c===i+1).map(x=>x.score))}));
const y=old.source924.yearStart,m=old.source924.monthStart,d=old.source924.dayStart;
const isGood=x=>[1,6,8,9].includes(x),good=(c,s=1,k=0)=>plate(c,s,k).map((v,i)=>isGood(v)?i:-1).filter(i=>i>=0),intersection=(...a)=>a[0].filter(x=>a.every(v=>v.includes(x)));
const common=Array.from({length:9},(_,i)=>i+1).flatMap(Y=>Array.from({length:9},(_,i)=>i+1).flatMap(M=>Array.from({length:9},(_,i)=>i+1).map(D=>({Y,M,D,ym:intersection(good(Y),good(M)).length,all:intersection(good(Y),good(M),good(D)).length}))));
const pairCounts=Array.from({length:5},(_,n)=>({n,count:common.filter(x=>x.ym===n).length/9})),tripleCounts=Array.from({length:5},(_,n)=>({n,count:common.filter(x=>x.all===n).length}));
const sample={y,m,d,year:plate(y,1),month:plate(m,1),day:plate(d,1),yearGood:good(y),monthGood:good(m),dayGood:good(d),ym:intersection(good(y),good(m)),all:intersection(good(y),good(m),good(d)),dayStep:Array.from({length:9},(_,i)=>({step:i,star:wrap(d+i),overlap:intersection(good(y),good(m),good(wrap(d+i)))}))};
const variants=[1,-1].flatMap(ms=>[1,-1].flatMap(ds=>Array.from({length:8},(_,mk)=>Array.from({length:8},(_,dk)=>({ms,ds,mk,dk,overlap:intersection(good(y),good(m,ms,mk),good(d,ds,dk)).length}))).flat()));
const checks=[old.source924.monthStart===4,fits.length>0,fits.every(x=>x.c===4),best.filter(x=>x.c!==4).every(x=>x.score<9),common.length===729,common.every(x=>x.all<=x.ym),pairCounts.reduce((a,x)=>a+x.count,0)===81,tripleCounts.reduce((a,x)=>a+x.count,0)===729,sample.dayStep.reduce((a,x)=>a+x.overlap.length,0)===4*sample.ym.length,variants.length===256];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,fits,best,sample}));
return{scope:"S2404 electronic linearized color order interpreted as 3 rows, orientation not established; D4 and signed cyclic Lo Shu alternatives, duplicate grids may reflect parameter redundancy. Later Qing monthly sequence reused only as conditional comparison. Joint favorable directions are hypothetical AND, not stated historical rule. All three start values interpreted as central indices solely for test. No actual daily sequence or historical personal divination.",obs,base,fits,best,trials,common,pairCounts,tripleCounts,sample,variants,checks};}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(new URL('../原始证据/GZ787_九宫三元相位与年紫白异接口及唐九宫贵神实际输出_chatgpt.json',import.meta.url),'utf8'))),null,2));
