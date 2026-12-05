import {readFileSync} from 'node:fs';
// GZ700 conditional experiment; node script old699.json old694.json
function run(old,hist){
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",pillars=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);
const tomb=["乙未","丙戌","辛丑","壬辰"],waste=[["庚申","辛酉"],["壬子","癸亥"],["甲寅","乙卯"],["丙午","丁巳"]],consume=["壬子","乙卯","戊午","辛酉"],keep="辰未戌丑",strike="戌丑辰未",forbid=["甲子","丙子","庚子","壬子"],poor=["乙亥","丁亥","辛亥","癸亥"];
const names=["守日","四击","五墓","四耗","四废","四忌","四穷"];
let checks=0;const check=v=>{if(!v)throw Error("check "+checks);checks++};
function flags(q,last,p){let a=pillars[p],b=a[1];return [b===keep[q],b===strike[q],a===(last?"戊辰":tomb[q]),a===consume[q],waste[q].includes(a),a===forbid[q],a===poor[q]].reduce((n,v,i)=>n+(+v<<i),0)}
const lookup=Array.from({length:12},()=>Array(60));for(let z of old.truth)lookup[z.m][(z.m*30+z.p)%60]=parseInt(z.flags,16);
check(lookup.every(a=>a.filter(Number.isInteger).length===60));
const keys=["season_pillar","season_last_pillar","month_pillar","month_stem","month_branch","season_last_flags","month_flags","month_allflags"];
const keyFns=[x=>[x.q,x.p],x=>[x.q,x.last,x.p],x=>[x.m,x.p],x=>[x.m,x.p%10],x=>[x.m,x.p%12],x=>[x.q,x.last,x.f],x=>[x.m,x.f],x=>[x.m,x.f,x.old]];
function metric(rows,fn,budget){let mp=new Map;for(let x of rows){let k=fn(x).join("|"),v=mp.get(k)||[0,0];v[+x.soil]++;mp.set(k,v)}let cells=[...mp.values()],dp=Array(budget+1).fill(-1e6);dp[0]=0;for(let [n,y] of cells)for(let k=budget;k>=n+y;k--)dp[k]=Math.max(dp[k],dp[k-n-y]+y);return {cells:cells.length,error:cells.reduce((s,x)=>s+Math.min(...x),0),best:dp[budget]<0?null:dp[budget],conflict:cells.filter(x=>x.every(Boolean)).length}}
function count(rows){return names.map((_,i)=>[rows.filter(x=>x.f>>i&1).length,rows.filter(x=>x.soil&&(x.f>>i&1)).length])}
const nominal=[],pool=[];for(let phase=0;phase<60;phase++){let rows=Array.from({length:360},(_,d)=>{let q=Math.floor(d/90),m=Math.floor(d/30),p=(phase+d)%60,last=m%3===2;return {q,m,p,last,soil:d%90>=72,f:flags(q,last,p),old:lookup[m][p]}});
check(rows.every(x=>((x.old>>7)&1)===(x.f&1)&&((x.old>>9)&1)===((x.f>>1)&1)));
let ms=keyFns.map(fn=>metric(rows,fn,72));check(ms[0].error===72&&ms[0].best===36);check(ms[1].error===0&&ms[1].best===72);check(ms[2].error===0&&ms[2].best===72);
for(let d=0;d<360;d++){let x=rows[d];let start=(phase+90*x.q+(x.last?60:0))%60,local=(x.p-start+60)%60;check((x.last&&local>=12)===x.soil)}
pool.push(...rows);nominal.push({phase,count:count(rows),metrics:ms})}
const historical=[],hp=[];for(let a of hist.rows){let q="春夏秋冬".indexOf(a.season),start=a.seasonStart.day,end=a.end.day,p0=pillars.indexOf(a.seasonStart.pillar),cut=a.lastJie.day,soil=a.native.day;check(q>=0&&p0>=0&&start<cut&&cut<=soil&&soil<end);
let rows=Array.from({length:end-start},(_,d)=>{let day=start+d,p=(p0+d)%60,last=day>=cut;return {q,p,last,soil:day>=soil,f:flags(q,last,p)}});
let budget=end-soil,metrics=[keyFns[0],keyFns[1],keyFns[5]].map(fn=>metric(rows,fn,budget));check(metrics[1].error===0&&metrics[1].best===budget);
hp.push(...rows);historical.push({year:a.year,q,start,end,cut,soil,p0,budget,count:count(rows),metrics})}
const range=a=>[Math.min(...a),Math.max(...a)];
function stats(a,k){return Array.from({length:k},(_,i)=>({error:range(a.map(x=>x.metrics[i].error)),best:range(a.map(x=>x.metrics[i].best??-1)),conflict:range(a.map(x=>x.metrics[i].conflict))}))}
let pooled=keyFns.map(fn=>metric(pool,fn,4320));check(pooled[1].error===2880&&pooled[1].best===2592);check(pooled[2].error===2880&&pooled[2].best===2592);
let hb=hp.filter(x=>x.soil).length, historicalPooled=[keyFns[0],keyFns[1],keyFns[5]].map(fn=>metric(hp,fn,hb));
const totals={nominal:names.map((_,i)=>[range(nominal.map(x=>x.count[i][0])),range(nominal.map(x=>x.count[i][1]))]),metrics:stats(nominal,keys.length),historicalMetrics:stats(historical,3),pooled,historicalPooled,historicalBudget:hb};
let truth=Array.from({length:4},(_,q)=>Array.from({length:2},(_,last)=>Array.from({length:60},(_,p)=>flags(q,!!last,p).toString(16).padStart(2,"0")).join("")));
return {scope:"Nominal 360 fixed and pooled phases; historical GZ694 saved civil day bounds, counterfactual Qing flags (not historical Song annotations); lastJie known, no middle month invented; errors best possible arbitrary static classifier within given group, not historical rules. -1 best=unreachable exact budget.",names,keys,historicalKeys:[keys[0],keys[1],keys[5]],checks,totals,truth,encoding:"truth[q][last] contains 60 two-digit hex flags in sexagenary Jiazi-index order; nominal rows recovered from phase,d; historical rows from start,end,cut,soil,p0. Old flags recovered from pinned GZ699 truth.",nominal,historical};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],'utf8')),JSON.parse(readFileSync(process.argv[3],'utf8')))));
