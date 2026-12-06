import {readFileSync} from "node:fs";
function run(f,q){
const check=[],ok=(n,b)=>{if(!b)throw Error(n);check.push(n)};
const E=["木","木","火","火","土","土","金","金","水","水"],B=["水","土","木","木","土","火","火","土","金","金","土","水"];
const factors=[10,20],results=factors.map(w=>{
const weights=[w,2,1,.5,.5],contexts=Object.entries(q.table).map(([season,rank])=>{
 const rows=f.rows.map(x=>{const e=E[x.i%10],b=B[x.i%12],ri=rank.indexOf(e),rj=rank.indexOf(b);return {i:x.i,g:x.g,b:x.b,pol:x.pol,stem:e,branch:b,ri,rj,weighted:[2*x.g*weights[ri],2*x.b*weights[rj]],key:[x.g,x.b,weights[ri],weights[rj]].join("/")}});
 const distinct=k=>new Set(rows.map(k)).size,alias=rows.slice(0,30).filter((x,i)=>x.key===rows[i+30].key).map(x=>x.i);
 return {season,distinct:distinct(x=>x.key),weightedOnly:distinct(x=>x.weighted.join("/")),rankFull:distinct(x=>[x.g,x.b,x.ri,x.rj].join("/")),alias,rows};
 });return {w,contexts};
});
ok("same stem and earth antipodes",f.rows.slice(0,30).every((r,i)=>E[i%10]===E[(i+30)%10])&&f.rows.slice(0,30).filter((r,i)=>B[i%12]===B[(i+30)%12]).length===10);
ok("rank alone cannot invert",results.every(v=>v.contexts.every(x=>x.rankFull===50&&x.distinct<=50)));
const lengths=[81,54,72,48,64],corrected=lengths.map(x=>x+1),total=corrected.reduce((a,b)=>a+b,0),prefix=a=>a.map((x,i)=>a.slice(0,i+1).reduce((s,y)=>s+y,0)),boundaries=prefix(corrected);
ok("324 independent units",total===324&&9*36===324&&4*81===324&&lengths.reduce((a,b)=>a+b,0)===319);
let perms=[];function rec(a,left){if(!left.length){let p=prefix(a).slice(0,-1);perms.push({a,p,hit36:p.filter(x=>x%36===0).length,hit72:p.filter(x=>x%72===0).length});return}for(let i=0;i<left.length;i++)rec([...a,left[i]],left.filter((_,j)=>i!==j))}rec([],corrected);
ok("120 arrangements",perms.length===120&&perms.every(x=>x.hit36===0&&x.hit72===0));
const stems=f.rows.slice(0,10).map((x,i)=>({stem:x.pillar[0],element:E[i],base:E[i],yun:["土","金","水","木","火"][i%5],huainan:["火","金","水","木","土"][i%5]}));
ok("three stem readings distinct",stems.filter(x=>x.yun===x.huainan).length===6&&stems.filter(x=>x.base===x.yun).length===2);
const earthRows=Array.from({length:4},(_,i)=>({branch:["辰","未","戌","丑"][i],role:"土",qi:["水","土","水","土"][i]}));ok("earth six-qi two classes",new Set(earthRows.map(x=>x.qi)).size===2);
return{scope:"Song Zhang Xingcheng historical interpretations, not Han original. Rank weights tested 10/20 alternatives for wang, no assertion of exact native coefficient, half represented exactly by x2 integer. Under fixed active phase table, stem/branch conventional five elements used for conditioning; no dated chart. Corrected tone values treated as hypothetical contiguous intervals only to test total-vs-address ambiguity.",check,results,lengths,corrected,boundaries,perms,stems,earthRows};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(...["原始证据/GZ751_太玄干支别数三十址与纳音四数和合等价实际输出_chatgpt.json","原始证据/GZ741_土寄旺定位双层与旺衰读数可逆条件实际输出_chatgpt.json"].map(read)),null,2));
