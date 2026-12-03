// Frozen-table static QA only; no production calendrical operator.
const fs=require('node:fs');
const rows=JSON.parse(fs.readFileSync(process.argv[2]||'原始证据/GZ583_纪元月离二十八行电子原表结构化_chatgpt.json','utf8')).rows;
rows[0][1]=-11;rows[12][3]=-123;rows[18][6]=-2492;
const b=5453n,M=534751n,D=7290n;
const norm=(v,i)=>(Array.isArray(v)?v:[v]).filter(x=>x!==null).map((x,j)=>x*(i>=14||i===13&&j===1?-1:1));
const ds=rows.map((r,i)=>({a:norm(r[3],i),p:norm(r[5],i),A:r[4],P:r[6],V:r[2],g:r[1],f:i===27?4043n:D}));
const ok=(n,d,t)=>2n*(n-BigInt(t)*d)<d&&2n*(n-BigInt(t)*d)>-d;
const arr=ds.map(d=>{const each=d.a.map(a=>{let v=[];for(let p=Math.floor(a*5.453)-4;p<=Math.ceil(a*5.453)+4;p++)if(ok(1000n*BigInt(p),b,a))v.push(p);return v});let list=[[]];for(const e of each)list=list.flatMap(v=>e.map(p=>[...v,p]));return list.map(p=>({p,u:p.reduce((a,b)=>a+b,0)})).filter(({u})=>ok(M*b*d.f+400n*1000n*BigInt(u)*D,400n*b*d.f,d.V))});
function gOk(i,u,v){const f=ds[i].f,h=ds[(i+1)%28].f;return ok(1000n*D*(BigInt(v)*f-BigInt(u)*h),b*f*h,ds[i].g)}
function solve(useA,useG,close,showP=false){let count=0n,example=null;for(const first of arr[0]){let map=new Map([[first.u+','+first.u,{S:first.u,u:first.u,n:1n,ex:[first.p]}]]);for(let i=1;i<28;i++){let next=new Map;for(const x of map.values()){if(useA&&!ok(1000n*BigInt(x.S),b,ds[i].A)||showP&&x.S!==ds[i].P)continue;for(const c of arr[i]){if(useG&&!gOk(i-1,x.u,c.u))continue;const S=x.S+c.u,k=S+','+c.u;if(next.has(k))next.get(k).n+=x.n;else next.set(k,{S,u:c.u,n:x.n,ex:[...x.ex,c.p]})}}map=next}for(const x of map.values()){if(close&&x.S!==0||useG&&!gOk(27,x.u,first.u))continue;count+=x.n;if(!example)example=x.ex}}return {count:String(count),example}}
const out=[];for(const A of [false,true])for(const G of [false,true])for(const C of [false,true])out.push({A,G,C,...solve(A,G,C)});
console.log(JSON.stringify({candidateCounts:arr.map(a=>a.length),originalAllowed:ds.map((d,i)=>arr[i].some(c=>String(c.p)===String(d.p))),out,showP:solve(true,true,true,true)},null,2));
