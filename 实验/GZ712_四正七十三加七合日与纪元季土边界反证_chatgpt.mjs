import {readFileSync} from 'node:fs';
function run(q,hist){
let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++};const sum=a=>a.reduce((s,v)=>s+v,0),range=a=>[Math.min(...a),Math.max(...a)],mod=(x,m)=>(x%m+m)%m;
const card=["坎","震","离","兑"],Q=7305,Y=29220,D=874800,unit=D/80;
ck(q.seq.length===60&&q.seq.filter((n,i)=>i%15===0).join()==="中孚,解,咸,贲");
ck(q.seq.filter((n,i)=>i%15===14).join()==="晋,井,大畜,颐");
let models={};for(let mode of ["uniform","jing","yu"]){let rows=[],t=0;for(let s=0;s<4;s++){
if(mode!=="uniform"){let len=mode==="jing"?73:80;rows.push({s,n:card[s],a:t,b:t+len,len});t+=len}
for(let i=0;i<15;i++){let len=mode==="uniform"?487:i===14?414:mode==="yu"&&i===0?480:487;rows.push({s,n:q.seq[s*15+i],a:t,b:t+len,len});t+=len}ck(t===(s+1)*Q)}ck(t===Y);models[mode]=rows}
let diff=[];for(let t=0;t<Y;t++){let labels=Object.values(models).map(a=>a.find(z=>z.a<=t&&t<z.b).n);if(labels[1]!==labels[2])diff.push(t);ck((labels[1]!==labels[2])===(mod(t,Q)>=73&&mod(t,Q)<80))}ck(diff.length===28);
let civil=[];for(let p=0;p<80;p++){let count=0,ju=0,yu=0;for(let t=p;t<Y;t+=80){let [u,j,y]=Object.values(models).map(a=>a.find(z=>z.a<=t&&t<z.b).n);count+=+(j!==y);ju+=+(u!==j);yu+=+(u!==y)}civil.push({p,count,ju,yu})}ck(sum(civil.map(x=>x.count))===28);
const tick=x=>Math.round((x.day+x.hour/24)*D),yt=Math.round(hist.constants.year*D);ck(yt%12===0);
let grid={};for(let [mode,rows] of Object.entries(models)){let a=rows.filter(x=>x.s===0);grid[mode]={whole:[...a.map(x=>x.a),Q].map(x=>x*unit),half:[...a.flatMap(x=>[x.a,(x.a+x.b)/2]),Q].map(x=>Math.round(x*unit))}}
let cases=hist.rows.map(r=>{let origin=tick(r.mid)-yt/12,start=tick(r.native),end=tick(r.end);ck(end>start);let relative=[start-origin,end-origin];let metrics={};for(let [m,g] of Object.entries(grid)){metrics[m]={};for(let [k,bs] of Object.entries(g)){let pick=relative.map((v,i)=>{let z=bs.reduce((a,b)=>Math.abs(b-v)<Math.abs(a-v)?b:a);return {signed:z-v,abs:Math.abs(z-v),civil:Math.floor((origin+z)/D)-Math.floor((origin+v)/D)}});metrics[m][k]=pick}}return {year:r.year,season:r.season,origin,start,end,relative,metrics}});
let aggregates={};for(let m of Object.keys(grid)){aggregates[m]={};for(let k of ["whole","half"]){let all=cases.flatMap(x=>x.metrics[m][k]);aggregates[m][k]={absDay:range(all.map(x=>x.abs/D)),civilSame:all.filter(x=>x.civil===0).length,exact:all.filter(x=>x.abs===0).length,total:all.length}}}
ck(cases.length===240);ck(cases.every(x=>x.relative[0]>80*unit));let role={};for(let [m,rows] of Object.entries(models)){let a=rows.filter(x=>x.s===0);role[m]=a.map(x=>({n:x.n,a:x.a,b:x.b}))}
return {scope:"Native Jing four transfer durations from Tang; Yu later interpretation 73+7 not same source algorithm. Uniform/Jing/Yu exact tick projection, civil sample phase diagnostic. GZ694 Ji-yuan native mean seasonal endpoints reused; prior cardinal derived from mid minus Y/12, cross-era quarter-relative comparison not historical alignment. Half-block candidates diagnostic, not a historical day reading.",checks,models,diff,civil,cases,grid,summary:{difference:diff.length/80,civilChanged:range(civil.map(x=>x.count)),civilHistogram:civil.reduce((a,x)=>(a[x.count]=(a[x.count]||0)+1,a),{}),uniformJing:range(civil.map(x=>x.ju)),uniformYu:range(civil.map(x=>x.yu)),quarterDays:Q/80,relative:range(cases.map(x=>x.relative[0]/D)),aggregates,role}};
}
console.log(JSON.stringify(run(...process.argv.slice(2,4).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
