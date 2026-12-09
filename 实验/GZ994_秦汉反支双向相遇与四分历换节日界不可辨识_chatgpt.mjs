import {readFileSync} from 'node:fs';
function run(old){
const z="子丑寅卯辰巳午未申酉戌亥",s="甲乙丙丁戊己庚辛壬癸",mod=(x,m)=>((x%m)+m)%m;
const r=p=>6-Math.floor(p/2);
const first=(p,n)=>n===r(p), single=(p,n)=>mod(n-r(p),12)===0, dual=(p,n)=>mod(n-r(p),6)===0;
const crossing=(p,n)=>[0,1].includes(mod(11-p-2*(n-1),12));
const rows=Array.from({length:12},(_,p)=>({p:z[p],r:r(p),single:z[mod(p+r(p)-1,12)],other:z[mod(p+r(p)+5,12)],crossAt:(11-p)/2}));
const samples=[{month:7,n:28,observed:"癸未"},{month:12,n:18,observed:"庚午"}].map(x=>{let a=old.yearRows.find(y=>y.y===94).rows[x.month===12?12:x.month-1],p=z.indexOf(a.computed[1]),d=Math.floor(a.tick/old.U)+x.n-1;return {...x,moon:a.computed,p,day:s[mod(d,10)]+z[mod(d,12)],first:first(p,x.n),single:single(p,x.n),dual:dual(p,x.n),firstDay:r(p)}});
const counts={total:0,first:0,single:0,dual:0,dualOnly:0,crossingMismatch:0};for(let L of [29,30])for(let p=0;p<12;p++)for(let n=1;n<=L;n++){counts.total++;counts.first+=+first(p,n);counts.single+=+single(p,n);counts.dual+=+dual(p,n);counts.dualOnly+=+(dual(p,n)&&!single(p,n));counts.crossingMismatch+=+(dual(p,n)!==crossing(p,n))}
const phase=Array.from({length:32},(_,a)=>({anchor:a,exactMidnight:Array.from({length:16},(_,i)=>mod(a+(2*i+1)*487,32)).filter(x=>x===0).length}));
const ticks=Array.from({length:16},(_,i)=>(2*i+1)*old.Q%old.U);
const ext=[{p:0,single:5,other:11},{p:3,single:7,other:1},{p:7,single:9,other:3},{p:8,single:9,other:3}].map(x=>({...x,match:rows[x.p].single===z[x.single]&&rows[x.p].other===z[x.other]}));
const tests={oldConstants:old.Q*32===487*old.U,phaseOdd:phase.every(x=>x.exactMidnight===x.anchor%2),allOdd:ticks.every(x=>x%(old.U/32)===0&&(x/(old.U/32))%2===1),distinct:new Set(ticks).size===16,dayMatch:samples.every(x=>x.day===x.observed),repeat:samples.every(x=>!x.first&&x.single&&x.dual),crossing:counts.crossingMismatch===0,counts:counts.total===708&&counts.first===24&&counts.single===70&&counts.dual===118&&counts.dualOnly===48,external:ext.every(x=>x.match),opposite:rows.every(x=>mod(z.indexOf(x.other)-z.indexOf(x.single),12)===6),evenOdd:rows.every((x,p)=>x.r===Math.floor((11-p)/2)+1)};
for(let [k,v] of Object.entries(tests))if(!v)throw Error(k);
return {rows,samples,counts,phase,ticks,ext,tests};
}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ993_东汉四分历永元闰月民日归属与建除换节反证实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
