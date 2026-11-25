const fs=require('node:fs');
function run(d){
const abs=Math.abs,mean=a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:null,inv=x=>abs(x)<1e-12?null:1/abs(x), names=["Jupiter","Mars","Saturn","Venus","Mercury"],out={};
for(const [name,p] of Object.entries(d)){
 let t=0,n=p.rows.length;const rows=p.rows.map((a,i)=>{
 const prev=p.rows[(i+n-1)%n],v=a.avgV,u=prev.avgV,k=a.K,psi=Math.PI+2*Math.PI*t/p.P;
 function circ(r){const w=r*(r-Math.cos(psi))/(r*r+1-2*r*Math.cos(psi));return {gain:w,K:inv((p.q-1)*w)}}
 const ke=circ(p.kepler.r),ind=circ(p.indiaCircle.r),first=1/abs(1-p.q),firstK=p.rows[0].K;
 const cand={fixed:firstK,phase:first,stage:inv(1-v),prev:inv(1-u),mean:inv(1-(v+u)/2),weighted:inv(1-(a.V+prev.V)/(a.D+prev.D)),circle:ke.K,india:ind.K,circleNorm:ke.K===null?null:ke.K*firstK/p.kepler.conjK,indiaNorm:ind.K===null?null:ind.K*firstK/p.indiaCircle.conjK};
 const result={i:i+1,t,K:k,impliedRelSpeed:1/k,avgV:v,prevV:u,cand};t+=a.D;return result;
 });
 const score={};for(const key of Object.keys(rows[0].cand)){let valid=rows.slice(1).filter(x=>x.cand[key]!==null&&Number.isFinite(x.cand[key]));score[key]={finite:valid.length,total:n-1,MAE:mean(valid.map(x=>abs(x.cand[key]-x.K))),MAPE:mean(valid.map(x=>abs(x.cand[key]/x.K-1))),max:valid.length?Math.max(...valid.map(x=>abs(x.cand[key]/x.K-1))):null};}
 const mirror=[];for(let i=1;i<n/2;i++){const a=rows[i],b=rows[n-i];mirror.push({a:a.i,b:b.i,Kdiff:a.K-b.K,tMirrorResidual:a.t+b.t-p.Dsum});}
 out[name]={n,score,rows,mirror,firstK:p.rows[0].K,phaseK:1/abs(1-p.q),Kmin:Math.min(...rows.map(x=>x.K)),Kmax:Math.max(...rows.map(x=>x.K)),mirrorKMAE:mean(mirror.map(x=>abs(x.Kdiff)))};
}
const base=names.flatMap(n=>out[n].rows.slice(1));const common=base.filter(r=>Object.values(r.cand).every(x=>x!==null&&Number.isFinite(x)));const aggregate={count:Object.values(out).reduce((s,x)=>s+x.n,0),base:base.length,common:common.length,score:{}};
for(const key of Object.keys(base[0].cand))aggregate.score[key]={MAE:mean(common.map(r=>abs(r.K-r.cand[key]))),MAPE:mean(common.map(r=>abs(r.cand[key]/r.K-1)))};
const m=names.flatMap(n=>out[n].mirror);aggregate.mirror={pairs:m.length,exact:m.filter(x=>abs(x.Kdiff)<1e-12).length,maxTimeResidual:Math.max(...m.map(x=>abs(x.tMirrorResidual)))};
return {out,aggregate};
}
const input=process.argv[2]||'实验/历推P459_五星八表逐段结果_chatgpt.json';
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(input,'utf8'))),null,2));
