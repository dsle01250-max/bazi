// GZ600 direct research; run from repo root.
import {readFileSync} from 'node:fs';
function research(g,cn){
const P=[..."火土木水金"],mod=(x,n)=>(x%n+n)%n;
// Pilloni 2024 appendix B, BM 36303+ column. Known unambiguous interior spans only. IV uncertain middle boundary omitted, II and VI gaps not imputed. No physical date assigned.
const spans=[
[[1,5,"木"],[6,12,"金"],[13,20,"水"],[21,25,"土"],[26,30,"火"]],
[[1,5,"金"],[6,14,"水"],[27,30,"火"]],
[[1,6,"水"],[7,12,"木"],[13,16,"金"],[17,24,"火"],[25,30,"土"]],
[[1,8,"火"],[20,24,"木"],[25,30,"土"]],
[[1,5,"木"],[6,11,"金"],[12,17,"土"],[18,24,"水"],[25,30,"火"]],
[[1,7,"金"],[8,11,"水"]]
];
const B=spans.map(row=>Array.from({length:30},(_,i)=>row.find(([a,b])=>i+1>=a&&i+1<=b)?.[2]??null));
const expand=r=>r.flatMap(([p,n])=>Array(n).fill(p));
const models=Object.fromEntries(Object.entries(g.rows).map(([k,v])=>[k,v.map(expand)]));
// Yavanajataka 1.42 independent textual rule: exact same two alternating vectors.
const Y=Array.from({length:12},(_,i)=>{const v=[["火",5],["土",5],["木",8],["水",7],["金",5]];return expand(i%2?v.reverse():v)});
if(Y.some((r,i)=>r.join("")!==models.I[i].join("")))throw Error("Yavanajataka identity");
const known=B.flatMap((r,m)=>r.flatMap((v,d)=>v===null?[]:[{m,d,v}]));
const score=(model,shift=0,dir=1)=>known.reduce((s,{m,d,v})=>s+Number(model[mod(dir*m+shift,12)][dir===1?d:29-d]===v),0);
const rowStats=Object.entries(models).map(([name,v])=>({name,n:known.length,native:score(v),perMonth:B.map((row,m)=>({known:row.filter(x=>x!==null).length,match:row.filter((x,d)=>x!==null&&x===v[m][d]).length})),bestWholeMonthReflection:Math.max(...[1,-1].flatMap(dir=>Array.from({length:12},(_,shift)=>score(v,shift,dir))))}));
const complete=[0,2,4].map(m=>({m:m+1,orderB:spans[m].map(x=>x[2]).join(""),orderE:g.rows.E[m].map(x=>x[0]).join(""),widthB:spans[m].map(x=>x[1]-x[0]+1),widthE:g.rows.E[m].map(x=>x[1]),boundariesB:spans[m].slice(0,-1).map(x=>x[1]),boundariesE:g.rows.E[m].slice(0,-1).map((_,i)=>g.rows.E[m].slice(0,i+1).reduce((s,x)=>s+x[1],0))}));
// 30-day symbolic month address -> same nominal sign and ordinal degree. No actual lunisolar-to-ecliptic correspondence implied.
const chinese=cn.raw.map(row=>({stemSegments:row.length,elementCount:new Set(row.map(x=>x[1])).size,stemCount:new Set(row.map(x=>x[0])).size,elementSequence:row.map(x=>x[1]).filter((x,i,a)=>i===0||x!==a[i-1])}));
const possibleFullMonthBijections=complete.flatMap(b=>chinese.map((c,i)=>({b:b.m,cn:i+1,possible:c.elementCount===5}))).filter(x=>x.possible).length;
const first=B.map(r=>r[0]),triplicity=["木","金","水","火"];
const firstComparison={babylon:first,triplicity:triplicity,match:first.filter((x,m)=>x===triplicity[m%4]).length,day:first.filter((x,m)=>x===models.ChaldeanDay[m][0]).length,night:first.filter((x,m)=>x===models.ChaldeanNight[m][0]).length};
// Train no parameters: using month I/III/V as full rows and II/IV/VI masked rows as distinct partial check (not independent objects).
const byName=Object.fromEntries(rowStats.map(r=>[r.name,{complete:r.perMonth.filter((_,i)=>[0,2,4].includes(i)).reduce((s,x)=>s+x.match,0),partial:r.perMonth.filter((_,i)=>[1,3,5].includes(i)).reduce((s,x)=>s+x.match,0)}]));
if(known.length!==138||possibleFullMonthBijections!==0||firstComparison.match!==6||complete.length!==3)throw Error("unexpected");
return {scope:"E1 ordinal-cell comparison of published scholarly transcription, E2 received Yavanajataka; not independent reading of cuneiform, not a physically validated date-angle conversion. Five planet labels distinct from Chinese element labels.",spans,mask:B,known:known.length,rowStats,complete,firstComparison,chinese,possibleFullMonthBijections,byName,YavanajatakaVsD30:360};
}
const paths=["原始证据/GZ599_D30与埃及迦勒底界主实际输出_chatgpt.json","原始证据/GZ596_司令分段与坐标变换实际输出_chatgpt.json"];
console.log(JSON.stringify(research(...paths.map(p=>JSON.parse(readFileSync(p,'utf8')))),null,2));
