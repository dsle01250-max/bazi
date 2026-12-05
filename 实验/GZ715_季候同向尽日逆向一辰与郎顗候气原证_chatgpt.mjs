import {readFileSync} from 'node:fs';
function run(old){
let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},sum=a=>a.reduce((s,x)=>s+x,0),D=2880,C=240;
let models=old.models.map(m=>{
let rows=m.rows,N=rows.length,idx=n=>rows.findIndex(x=>x.n===n),between=(i,a,b)=>a<=b?i>=a&&i<=b:i>=a||i<=b;
let cold=[idx("否"),idx("临")],warm=[idx("泰"),idx("遁")];ck(cold.every(x=>x>=0)&&warm.every(x=>x>=0));
let a=rows.map((x,i)=>{
let c=between(i,...cold),w=between(i,...warm);ck(!(c&&w));let bg=c?"寒":w?"温":"未定",dir=x.three?"温":"寒",strength=x.three!==x.six?"决":"微",len=x.b-x.a;
let kind=x.kind!=="mixed"?"full":bg==="未定"?"unknown":bg===dir?"same":"opposite";
let low=kind==="full"||kind==="same"?len:C,high=kind==="unknown"?len:low;
let soilLo=kind==="full"||kind==="same"?x.intersection:x.low,soilHi=kind==="unknown"?x.intersection:kind==="opposite"?x.high:x.intersection;
ck(low<=high&&soilLo<=soilHi&&soilHi<=x.intersection);
return {...x,bg,dir,strength,gateKind:kind,min:low,max:high,soilLo,soilHi};
});
let mixed=a.filter(x=>x.kind==="mixed"),stats={};for(let k of ["full","same","opposite","unknown"]){let z=a.filter(x=>x.gateKind===k);stats[k]={count:z.length,days:sum(z.map(x=>x.b-x.a))/D,min:sum(z.map(x=>x.min))/D,max:sum(z.map(x=>x.max))/D,soilLo:sum(z.map(x=>x.soilLo))/D,soilHi:sum(z.map(x=>x.soilHi))/D}}
let cross={};for(let x of mixed){let k=x.bg+"/"+x.strength+x.dir;cross[k]=(cross[k]||0)+1}
ck(mixed.length===48);ck(sum(Object.values(stats).map(x=>x.count))===N);
let diagnostic=mixed.filter(x=>x.bg!=="未定");let months=[{month:11,mild:10,strong:9,dir:"温"},{month:3,mild:2,strong:1,dir:"寒"}];ck(months.every(x=>x.month-x.mild===1&&x.month-x.strong===2));
return {name:m.name,cold,warm,rows:a,stats,cross,months,summary:{oldGate:m.totals.gate,minGate:sum(a.map(x=>x.min))/D,maxGate:sum(a.map(x=>x.max))/D,soilMin:sum(a.map(x=>x.soilLo))/D,soilMax:sum(a.map(x=>x.soilHi))/D,knownMixed:diagnostic.length,unknownMixed:mixed.length-diagnostic.length,opposite:stats.opposite.count,same:stats.same.count}};
});
ck(models.every(m=>m.summary.minGate>m.summary.oldGate));
let four=[{three:1,top:0,result:"决温"},{three:1,top:1,result:"微温"},{three:0,top:1,result:"决寒"},{three:0,top:0,result:"微寒"}];
let m=models[0],hist=m.rows.filter(x=>x.kind==="mixed").reduce((a,x)=>(a[x.strength+x.dir]=(a[x.strength+x.dir]||0)+1,a),{});ck(four.every(x=>hist[x.result]>0));
return {scope:"GZ714 generic one-chen lower budget refined using Jilan Tu explicit same-background full residence rule. Cold from Pi through Lin inclusive, warm Tai through Dun inclusive on saved order; intervening blocks intentionally unknown. Endpoint inclusivity diagnostic; no independent Han ephemeris or weather measurements. Month offsets are two textual examples, not universal climate formula. Named Lang Yi memorial is historical application, not independent proof of meteorological prediction.",checks,models,four,hist,summary:models.map(({name,stats,cross,summary})=>({name,stats,cross,summary}))};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],'utf8')))));
