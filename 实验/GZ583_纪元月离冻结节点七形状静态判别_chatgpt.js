// Source-table shape diagnostic only. No production ephemeris.
function compare(raw){
const T=200873.099/7290,Q=T/4,A=5.5,MQ=92+7520562.75/81120000;
const m=x=>x*(201.09-x)/1976,s=x=>x*(11110000-28100*x-325*x*x)/1e8;
const candidates={sine:u=>Math.sin(Math.PI*u/2),quadratic:u=>2*u-u*u,cubic:u=>(3*u-u*u*u)/2,quarterCircular:u=>Math.sqrt(1-(1-u)**2),quartic:u=>u*(2-2*u*u+u*u*u),mingtian:u=>m(MQ*u)/m(MQ),shoushi:u=>s(84*u)/s(84)};
const nodes=raw.rows.map(x=>({t:x[0]-1,y:x[4]/100}));
const fold=t=>{let a=t%(2*Q),u=Math.min(a,2*Q-a)/Q;return [t>=2*Q?-1:1,u]};
const model=(f,t)=>{let [sign,u]=fold(t);return sign*A*f(u)};
const stats=xs=>({mae:xs.reduce((a,b)=>a+Math.abs(b),0)/xs.length,max:Math.max(...xs.map(Math.abs)),bias:xs.reduce((a,b)=>a+b,0)/xs.length});
let results=Object.entries(candidates).map(([name,f])=>({name,node:stats(nodes.map(n=>model(f,n.t)-n.y)),rate:stats(nodes.slice(0,-1).map((n,i)=>(model(f,n.t+1)-model(f,n.t))-(nodes[i+1].y-n.y))),firstHalf:stats(nodes.filter(n=>n.t>0&&n.t<2*Q).map(n=>model(f,n.t)-n.y)),secondHalf:stats(nodes.filter(n=>n.t>=2*Q).map(n=>model(f,n.t)-n.y)),day2:model(f,1)}));
const extra=[...nodes,{t:6478/7290+6,y:5.5},{t:5666/7290+13,y:0},{t:4854/7290+20,y:-5.5},{t:T,y:0}].sort((a,b)=>a.t-b.t);
const interp=t=>{for(let i=0;i<extra.length-1;i++){let a=extra[i],b=extra[i+1];if(t>=a.t&&t<=b.t)return a.y+(b.y-a.y)*(t-a.t)/(b.t-a.t)}return null};
const reflect=nodes.filter(n=>n.t>0&&n.t<Q).map(n=>({t:n.t,mirror:interp(2*Q-n.t)-n.y,half:interp(2*Q+n.t)+n.y,other:interp(T-n.t)+n.y}));
return {scope:"Exploratory comparison of fixed electronic table values only; no production calendar/ephemeris run, no fitting; historical shapes added after initial five; not a blind holdout",T,Q,A,mingtianQ:MQ,mingPeak:m(MQ),shouEnd:s(84),results,reflection:reflect,reflectionSummary:{mirror:stats(reflect.map(x=>x.mirror)),half:stats(reflect.map(x=>x.half)),other:stats(reflect.map(x=>x.other))},rows:nodes.map(n=>({...n,models:Object.fromEntries(Object.entries(candidates).map(([k,f])=>[k,model(f,n.t)]))}))}
}
if(typeof require!=="undefined"&&require.main===module){const fs=require("node:fs");console.log(JSON.stringify(compare(JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ583_纪元月离二十八行电子原表结构化_chatgpt.json","utf8"))),null,2));}
