import {readFileSync} from "node:fs";
function experiment(a,b,c,d){
 let checks=0;const ck=v=>{if(!v)throw Error("check "+checks);checks++};
 const order=a.lunar.map(x=>x.gua), wind=a.roots.map(x=>x.gua),counts=c.counts,common=a.common.map(x=>x.gua),center=a.central.map(x=>x.gua);
 const sum=g=>g.reduce((s,x)=>s+counts[x],0);
 const budget={lunar:sum(order),wind:sum(wind),common:sum(common),parents:sum(["乾","坤"]),center:sum(center),all:sum(Object.keys(counts))};
 ck(budget.lunar===27&&budget.wind===27&&budget.common===18&&budget.parents===9&&budget.center===9&&budget.all===36);
 ck(b.monthly.length===60&&new Set(b.monthly).size===60);
 let monthly=[];
 for(const L of [29,30]){
 const ticks=2*L,rows=[];
 for(let t=0;t<ticks;t++){
 const clip=t,scaled=Math.floor((2*t+1)*60/(2*ticks));
 rows.push({t,clip,scaled,clipPentad:Math.floor(clip/10),scaledPentad:Math.floor(scaled/10),clipHalfPentad:Math.floor(clip/5),scaledHalfPentad:Math.floor(scaled/5)});
 }
 const summary=(key)=>{let seen=new Set(rows.map(x=>x[key]));let omitted=Array.from({length:60},(_,i)=>i).filter(i=>!seen.has(i));return {unique:seen.size,omitted,omittedHex:omitted.map(i=>b.monthly[i]),pentads:order.map((g,i)=>rows.filter(x=>Math.floor(x[key]/10)===i).length),halfPentads:Array.from({length:12},(_,i)=>rows.filter(x=>Math.floor(x[key]/5)===i).length)}};
 let clip=summary("clip"),scaled=summary("scaled");
 ck(clip.unique===ticks&&scaled.unique===ticks);
 ck(clip.pentads.reduce((s,x)=>s+x,0)===ticks&&scaled.pentads.reduce((s,x)=>s+x,0)===ticks);
 let differs=rows.filter(x=>x.clip!==x.scaled).length,phaseDiff=rows.filter(x=>x.clipPentad!==x.scaledPentad).length,subDiff=rows.filter(x=>x.clipHalfPentad!==x.scaledHalfPentad).length;
 const markers=a.nominalLunar.find(x=>x.L===L).marks.map((day,i)=>({day,gua:order[i],clip:order[Math.floor((day-1)/5)],scaled:order[Math.floor(((2*day-1)*3)/L)],scaledEarlierTie:order[Math.ceil(((2*day-1)*3)/L)-1]}));
 ck(markers.every(x=>x.gua===x.clip));ck(markers.filter(x=>x.gua!==x.scaled).length===(L===29?1:0));ck(markers.every(x=>x.gua===x.scaledEarlierTie));
 monthly.push({L,ticks,clip,scaled,differs,phaseDiff,subDiff,markers,rows});
 }
 const actual=d.months.map(x=>({name:x.name,offset:x.offset,length:x.length,...Object.fromEntries(["clip","scaled"].map(k=>[k,monthly.find(y=>y.L===x.length)[k].omittedHex]))}));
 const days=d.months.reduce((s,x)=>s+x.length,0);ck(days===177);
 const totals={months:actual.length,days,slots:2*days,nominalSlots:60*actual.length,missing:60*actual.length-2*days,centralSlots:0};ck(totals.missing===6);
 const annual=[];for(let n of [12,13])for(let short=0;short<=n;short++){let days=30*n-short;annual.push({months:n,short,days,nominalPentads:6*n,nominalHalfPentads:12*n,actualHalfDaySlots:2*days,missingSlots:2*short,centralSlots:0});}
 const weights=order.map(g=>({gua:g,counters:counts[g],days:5,delta:counts[g]-5}));ck(weights.reduce((s,x)=>s+x.delta,0)===-3);
 return {scope:"Frozen GZ719,633,632,716. Two hypothetical civil-day readouts (clip and normalized midpoint), not historical rules; symbolic body/use is not a time duration.",checks,budget,weights,monthly,actual,totals,annual,nominalQuarter:{months:3,pentads:18,days:90,centerSlots:0},nominalYear:{months:12,pentads:72,days:360,centerSlots:0}};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ719_四季受音七十二日与六情月相双地址反证实际输出_chatgpt.json","原始证据/GZ633_原序双轮与月年卦序实际输出_chatgpt.json","原始证据/GZ632_阴阳卦筹与秋土双九实际输出_chatgpt.json","原始证据/GZ716_郎顗具名历日四分术与双卦民日读出实际输出_chatgpt.json"].map(load)),null,2));
