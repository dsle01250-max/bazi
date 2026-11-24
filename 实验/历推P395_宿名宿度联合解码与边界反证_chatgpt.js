// P395: exact label and degree joint check; Node.js, P393 input unchanged.
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'历推P393_罗计全表逐月差分_chatgpt.js'),'utf8');
const raw=id=>JSON.parse(src.match(new RegExp('const '+id+'=(.*);'))[1]);
function run(R,K){
const names="奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁".split("");
const ch=[17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10],g=[17,13,14,11,16,1,10,29,2,14,7,19,18,19,13,9,16,5,4,17,10,23,8,11,10,17,17,10];
const mod=(x,c)=>(x%c+c)%c,wrap=(x,c)=>mod(x+c/2,c)-c/2;
function parse(raw){let n=null,a=[];for(const [y,line] of raw.split("\n").entries()){let cells=line.split(" "),bad=cells.length!==12;if(bad)a.push(...Array.from({length:12},(_,m)=>({i:y*12+m,n:-1,d:null,raw:"ROW_AMBIGUOUS"})));for(const [m,cell] of cells.entries()){let [,h,d]=cell.match(/^([^\d初]*)(初\d*|\d+)?$/)||[];if(h)n=({风:"箕",昂:"昴"}[h]||h);let v=d==="初"?"初":d==="初1"?1:/^\d+$/.test(d||"")?+d:null;if(!bad)a.push({i:y*12+m,n:names.indexOf(n),d:v,raw:cell});}}return a;}
let out={};
for(const [id,raw,sgn,period,turns,annual] of [["R",R,-1,1116,5,58/3],["K",K,1,743,7,40.7]]){
const a=parse(raw),N=a.length, valid=a.filter(z=>z.n>=0&&z.d!==null);
const stats={total:N,valid:valid.length,chu:valid.filter(z=>z.d==="初").length,yi:valid.filter(z=>z.d===1).length,anomalies:{},models:[]};
for(const [name,w] of [["Ch365",ch],["G360",g]]){
const C=w.reduce((s,x)=>s+x,0),starts=w.map((_,i)=>w.slice(0,i).reduce((s,x)=>s+x,0));
const schemes=[["one-right",1,0,"ceil"],["one-left",1,0,"floor"],["one-center",1,.5,"floor"],["zero-floor",0,0,"floor"],["zero-nearest",0,0,"round"],["zero-ceil",0,0,"ceil"]];
for(const [scheme,base,center,q] of schemes){
const v=z=>z.d==="初"?base:z.d;
const isLegal=z=>v(z)>=base&&v(z)<w[z.n]+base;
const legal=valid.filter(isLegal);
stats.anomalies[name+"-base"+base]=valid.filter(z=>!isLegal(z)).map(z=>[1+Math.floor(z.i/12),z.i%12+1,names[z.n],z.d,w[z.n]]);
for(const [rate,step] of [["cycle",C*turns/period],["annual360Scaled",annual*C/360/12]]){
const p0=starts[a[0].n]+v(a[0])-base+center+(scheme==="one-right"?1:0);
function decode(p){let u=q==="ceil"?Math.ceil(p-1e-9):q==="round"?Math.floor(p+.5+1e-9):Math.floor(p+1e-9);if(scheme==="one-right")u--;u=mod(u,C);const n=starts.findLastIndex(x=>x<=u);return {n,d:u-starts[n]+base,u};}
const rows=valid.map(z=>{const pr=decode(p0+sgn*step*z.i);return {i:z.i,legal:isLegal(z),name:pr.n===z.n,exact:pr.n===z.n&&pr.d===v(z),coord:Math.abs(wrap(pr.u-(starts[z.n]+v(z)-base),C)),chu:z.d==="初",edge:v(z)===base||v(z)===w[z.n]+base-1};});
const stat=rs=>({n:rs.length,name:rs.filter(z=>z.name).length,joint:rs.filter(z=>z.exact).length,coordExact:rs.filter(z=>z.coord===0).length,MAE:rs.reduce((s,z)=>s+z.coord,0)/rs.length});
stats.models.push({name,scheme,rate,step,all:stat(rows),first:stat(rows.filter(z=>z.i<N/2)),second:stat(rows.filter(z=>z.i>=N/2)),legal:stat(rows.filter(z=>z.legal)),edges:stat(rows.filter(z=>z.edge)),chu:stat(rows.filter(z=>z.chu))});
}
}
}
stats.firstWinner=[...stats.models].sort((a,b)=>b.first.joint-a.first.joint||a.first.MAE-b.first.MAE)[0];
stats.fullWinner=[...stats.models].sort((a,b)=>b.all.joint-a.all.joint||a.all.MAE-b.all.MAE)[0];
stats.anomalyCounts=Object.fromEntries(Object.entries(stats.anomalies).map(([k,v])=>[k,v.length]));
out[id]=stats;
}
return out;
}
console.log(JSON.stringify(run(raw('R'),raw('K')),null,2));
