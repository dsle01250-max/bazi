// GZ601; E1 conditional comparison. Reuse exact GZ599/GZ600 JSON, no historical ephemeris.
import {readFileSync} from 'node:fs';
const load=p=>JSON.parse(readFileSync(new URL('../原始证据/'+p,import.meta.url),'utf8'));
const pc=[[[1,6,"土"],[7,12,"金"]],[[1,8,"金"],[9,14,"水"],[15,21,"土"]],[[1,6,"水"],[7,12,"木"],[13,17,"金"]],[],[[1,6,"木"],[7,14,"金"]],[[18,21,"木"],[22,28,"火"],[29,30,"土"]],[[1,7,"土"],[8,14,"水"],[15,22,"木"]],[[1,7,"火"],[8,11,"金"],[12,19,"水"],[20,24,"木"],[25,30,"土"]],[[1,12,"木"],[13,17,"金"],[18,21,"水"],[22,27,"土"],[28,30,"火"]],[[1,7,"水"],[8,14,"木"],[25,27,"土"],[28,30,"火"]],[[1,7,"水"],[8,13,"金"],[26,30,"土"]],[[1,12,"金"],[13,16,"木"],[28,30,"火"]]];
function run(rows,bmask,pc){
 const expand=rr=>rr.map(row=>row.flatMap(([p,w])=>Array(w).fill(p)));
 const P=pc.map(row=>{const a=Array(30).fill(null);for(const [s,t,p] of row)for(let d=s;d<=t;d++){if(a[d-1]!==null)throw Error("overlap");a[d-1]=p}return a});
 const E=expand(rows.E),I=expand(rows.I),C=expand(rows.ChaldeanDay),N=expand(rows.ChaldeanNight);
 const cmp=(a,b)=>a.map((row,i)=>row.reduce((s,x,j)=>{if(x!=null&&b[i]?.[j]!=null){s.n++;if(x===b[i][j])s.same++}return s},{n:0,same:0}));
 const sum=x=>x.reduce((a,b)=>({n:a.n+b.n,same:a.same+b.same}),{n:0,same:0});
 const per={E:cmp(P,E),I:cmp(P,I),Cday:cmp(P,C),Cnight:cmp(P,N),B:cmp(P,bmask)};
 const common=P.map((row,i)=>row.map((x,j)=>x!=null&&bmask[i]?.[j]!=null?x:null));
 const overlap={PC_E:sum(cmp(common,E)),PC_B:sum(cmp(common,bmask)),B_E:sum(cmp(bmask.map((row,i)=>row.map((x,j)=>common[i][j]!=null?x:null)),E))};
 // Center-sampled ordinal labels, no historical ephemeris: same 29-day month interpreted as truncated vs rescaled to 30 bins.
 const cal=E.map((row,i)=>{const a=Array.from({length:29},(_,d)=>row[d]),z=Array.from({length:29},(_,d)=>row[Math.floor((2*d+1)*30/58)]);return {month:i+1,n:29,changed:a.filter((x,j)=>x!==z[j]).length,days:a.map((x,j)=>x!==z[j]?j+1:null).filter(x=>x!=null)}});
 const x2={PC:P[9][1],E:E[9][1],I:I[9][1],Cday:C[9][1],Cnight:N[9][1],B:null,reconstructedB:"金"};
 const moonAquarius12={PC:P[10][11],E:E[10][11],I:I[10][11],Cday:C[10][11],Cnight:N[10][11]};
 const v4={B:bmask[4][3],PC:P[4][3],E:E[4][3],I:I[4][3],Cday:C[4][3],Cnight:N[4][3]};
 return {scope:"Strict exact endpoints of published restored PC81/89 table, not independent papyrus reading; ordinal day vs degree bins, conditional only",pc,mask:P,per,totals:Object.fromEntries(Object.entries(per).map(([k,v])=>[k,sum(v)])),commonOverlap:overlap,month29:{per:cal,changed:cal.reduce((s,x)=>s+x.changed,0),n:348},historicalProbes:{x2,moonAquarius12,v4}};
}
const out=run(load('GZ599_D30与埃及迦勒底界主实际输出_chatgpt.json').rows,load('GZ600_巴比伦历月界主与黄道实际输出_chatgpt.json').mask,pc);
console.log(JSON.stringify(out,null,2));
