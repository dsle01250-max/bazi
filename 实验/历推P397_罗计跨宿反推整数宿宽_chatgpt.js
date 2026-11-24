// P397 | Node.js, fixed P393 transcription; local edge constraints and cross-table tests.
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'历推P393_罗计全表逐月差分_chatgpt.js'),'utf8');
const raw=id=>JSON.parse(src.match(new RegExp('const '+id+'=(.*);'))[1]);
function experiment(R,K){
const names=[..."奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁"];
const ch=[17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10],g=[17,13,14,11,16,1,10,29,2,14,7,19,18,19,13,9,16,5,4,17,10,23,8,11,10,17,17,10];
const tang=[17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75,13,9.5,15.75,5,4.75,17,10.25,23.5,7.5,11.25,10,17.75,17.25,9.75];
const polar=[17.88,12.32,16.45,10.58,16.94,.37,9.30,30.69,2.73,13.32,6.33,17.56,19.80,18.77,12.92,9.70,16.22,5.51,5.68,18.41,9.65,23.83,6.93,11.11,9.01,16.04,18.09,9.11];
const mod=(x,c)=>(x%c+c)%c,wrap=(x,c)=>mod(x+c/2,c)-c/2,mean=x=>x.reduce((a,b)=>a+b,0)/x.length;
function parse(raw){let n=null,a=[];for(const line of raw.split("\n")){let cells=line.split(" "),bad=cells.length!==12;if(bad)a.push(...Array(12).fill(null));for(const token of cells){let [,h,d]=token.match(/^([^\d初]*)(初\d*|\d+)?$/)||[];if(h)n=({风:"箕",昂:"昴"}[h]||h);let v=d==="初"||d==="初1"?1:/^\d+$/.test(d||"")?+d:null;if(!bad)a.push(names.includes(n)&&v!==null?{n:names.indexOf(n),d:v,token}:null);}}return a;}
const dat={R:parse(R),K:parse(K)},rate={R:365*5/1116,K:365*7/743};
const local={};
for(const id of ["R","K"]){const a=dat[id],v=Array.from({length:28},()=>[]);let skipped=0;for(let i=1;i<a.length;i++){let p=a[i-1],q=a[i];if(!p||!q||p.n===q.n)continue;if(id==="R")[p,q]=[q,p];if(mod(q.n-p.n,28)!==1){skipped++;continue;}v[p.n].push({i,from:p.d,to:q.d,est:rate[id]+p.d-q.d});}local[id]={v,skipped};}
function infer(id){return local[id].v.map((arr,j)=>{const opts=Array.from({length:40},(_,i)=>i+1).map(w=>({w,ok:arr.filter(x=>[Math.floor(rate[id]),Math.ceil(rate[id])].includes(w+x.to-x.from)).length,loss:arr.reduce((s,x)=>s+Math.abs(w-x.est),0)})).sort((a,b)=>b.ok-a.ok||a.loss-b.loss||a.w-b.w);return {n:arr.length,w:arr.length?opts[0].w:null,ok:arr.length?opts[0].ok:0,ties:arr.length?opts.filter(o=>o.ok===opts[0].ok).map(o=>o.w):[],hist:Object.fromEntries([...new Set(arr.map(x=>x.from-x.to))].sort((a,b)=>a-b).map(x=>[x,arr.filter(y=>y.from-y.to===x).length]))};});}
const rInf=infer("R"),kInf=infer("K");
function localScore(id,w){let total=0,ok=0,err=[];for(let j=0;j<28;j++)for(const x of local[id].v[j]){const delta=w[j]+x.to-x.from;total++;if([Math.floor(rate[id]),Math.ceil(rate[id])].includes(delta))ok++;err.push(Math.abs(delta-rate[id]));}return {total,ok,mae:mean(err)};}
const observed=Object.fromEntries(Object.entries(dat).map(([id,a])=>[id,names.map((n,j)=>Math.max(0,...a.filter(z=>z?.n===j).map(z=>z.d)))]));
const candidates={Ch365:ch,G360:g,TangRound:tang.map(Math.round),TangCeil:tang.map(Math.ceil),PolarRound:polar.map(x=>Math.max(1,Math.round(x))),Rinferred:rInf.map((x,i)=>x.w??ch[i]),Kinferred:kInf.map((x,i)=>x.w??ch[i])};
function global(id,w){const a=dat[id],C=w.reduce((s,x)=>s+x,0),s=w.map((_,i)=>w.slice(0,i).reduce((s,x)=>s+x,0)),step=C*(id==="R"?5/1116:7/743),p0=s[a[0].n]+a[0].d,sign=id==="R"?-1:1;let n=0,joint=0,name=0,illegal=0,e=[];for(let i=0;i<a.length;i++){const z=a[i];if(!z)continue;const u=mod(Math.ceil(p0+sign*i*step-1e-9)-1,C),pn=s.findLastIndex(x=>x<=u),pd=u-s[pn]+1;n++;if(pn===z.n){name++;if(pd===z.d)joint++;}if(z.d>w[z.n])illegal++;e.push(Math.abs(wrap(u-(s[z.n]+z.d-1),C)));}return {n,joint,name,illegal,mae:mean(e)};}
return {names,observed,rows:names.map((n,i)=>({n,ch:ch[i],g:g[i],tang:tang[i],R:rInf[i],K:kInf[i]})),skipped:[local.R.skipped,local.K.skipped],wei:{R:local.R.v[2],K:local.K.v[2]},scores:Object.fromEntries(Object.entries(candidates).map(([key,w])=>[key,{w,sum:w.reduce((a,b)=>a+b,0),localR:localScore("R",w),localK:localScore("K",w),globalR:global("R",w),globalK:global("K",w)}]))};
}
console.log(JSON.stringify(experiment(raw('R'),raw('K')),null,2));
