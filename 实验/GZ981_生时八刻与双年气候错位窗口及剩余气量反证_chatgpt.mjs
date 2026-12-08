import fs from 'node:fs';
function run(a,b){
const checks=[],check=(v,n)=>{if(!v)throw Error(n);checks.push(n)},D=120n*BigInt(a.D),M=120n*BigInt(a.M),Q=10n*BigInt(a.Y),zero=BigInt(a.epoch.find(x=>x.n==="711760").n)*120n*BigInt(a.Y),floor=t=>t/D,number=t=>Number(t)/Number(D);
const modes=["exact","civil"].map(mode=>{let months=new Map;for(let k=0;k<b.gates.length-1;k++){let l=BigInt(b.gates[k][mode+"Month"]),r=BigInt(b.gates[k+1][mode+"Month"]);for(let q=l;q<r;q++)months.set(String(q),{name:(k+10)%12+1,leap:q!==l,k});}const rows=[];for(let y=0;y<60;y++)for(let s of [{term:"立春",k:1,prev:12},{term:"清明",k:3,prev:2}]){const t=zero+BigInt(12*y+s.k)*Q+Q/2n,q0=t/M,day=floor(t),q=mode==="civil"&&floor((q0+1n)*M)===day?q0+1n:q0,l=months.get(String(q));if(!l)throw Error("label missing");const end=mode==="civil"?floor((q+1n)*M)*D:(q+1n)*M,hit=l.name===s.prev,window=hit?number(end-t):0;rows.push({year:1064+y,term:s.term,q:String(q),label:l,hit,window,exactTick:String(t),endTick:String(end),birthDay: String(day),atConjunctionCivilDay:floor(q*M)===day});}
const stats=["立春","清明"].map(term=>{let r=rows.filter(x=>x.term===term),h=r.filter(x=>x.hit);return {term,n:r.length,hit:h.length,normal:h.filter(x=>!x.label.leap).length,leap:h.filter(x=>x.label.leap).length,min:Math.min(...h.map(x=>x.window)),max:Math.max(...h.map(x=>x.window)),mean:h.reduce((s,x)=>s+x.window,0)/h.length,shortest:h.reduce((a,b)=>a.window<b.window?a:b),longest:h.reduce((a,b)=>a.window>b.window?a:b)};});return {mode,stats,rows};});
const widths={last:[864,864,864,864,144],first:[144,864,864,864,864],equal:[900,900,900,900]},bins=w=>{let t=0;return [...w,...w].map((v,i)=>{let a=t;t+=v;return {i,half:i<w.length?0:1,start:a,end:t,small:v===144}});},B=Object.fromEntries(Object.entries(widths).map(([k,v])=>[k,bins(v)]));
const overlaps=Object.entries(B).filter(([k])=>k!=="equal").map(([k,v])=>{let r=v.flatMap(x=>B.equal.map(y=>({historic:x.i,modern:y.i,seconds:Math.max(0,Math.min(x.end,y.end)-Math.max(x.start,y.start))})).filter(z=>z.seconds));return {mode:k,edges:r.length,splitHistoric:v.filter(x=>r.filter(z=>z.historic===x.i).length>1).length,splitEqual:B.equal.filter(y=>r.filter(z=>z.modern===y.i).length>1).length,overlaps:r};});
const paired=modes[0].rows.map((x,i)=>({term:x.term,year:x.year,exact:x,civil:modes[1].rows[i]})).filter(x=>x.exact.label.name!==x.civil.label.name||x.exact.label.leap!==x.civil.label.leap||x.exact.hit!==x.civil.hit);
check(b.gates.length===720,"reuse frozen principal addresses");
check(Q%2n===0n,"half principal exact");
check(modes.every(m=>m.rows.length===120&&m.rows.every(x=>x.window>=0)),"120 term events each");
check(modes.every(m=>m.stats.every(x=>x.hit>0&&x.min>0)),"both textual label candidates have positive windows");
check(modes.every(m=>m.stats[0].min<m.stats[1].max&&m.stats[1].min<m.stats[0].max),"window ranges overlap");
check(Object.values(B).every(v=>v.at(-1).end===7200&&v.find(x=>x.half===1).start===3600),"same hour and midpoint");
check(B.last.filter(x=>x.small).length===2&&B.last.length===10,"eight big two small");
check(overlaps.every(x=>x.overlaps.reduce((s,z)=>s+z.seconds,0)===7200&&x.splitEqual>0),"overlap conserves time but equal bins lose historic labels");
check(B.last[0].end===864&&B.equal[0].end===900,"different first boundary");
check(modes.every(m=>m.stats.every(s=>s.normal+s.leap===s.hit)),"leap flag preserved");
return {round:"GZ981",scope:"Mean-qi model anchored at GZ354/GZ975. Windows end at next physical conjunction or civil month start; not actual almanac, not a definition of qi amount. 'first' small-first per half is P233 candidate; no assignment of initial/central/final qi.",checks,modes,paired,B,overlaps};}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(run(read("实验/历推GZ354_实际输出_chatgpt.json"),read("原始证据/GZ975_明天历闰限精确门控与季土月名信息损失实际输出_chatgpt.json")),null,2));
