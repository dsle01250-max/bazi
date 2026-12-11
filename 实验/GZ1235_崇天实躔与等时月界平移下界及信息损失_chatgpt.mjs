import {readFileSync} from 'node:fs';
function calculate(j){
 const Q=j.Q,Y=j.Y,mod=(x,n)=>((x%n)+n)%n;
 const results=Object.entries(j.models).map(([name,v])=>{
 const d=v.gates.map(g=>g.delay),s=[...d].sort((a,b)=>a-b),min=s[0],max=s[11],median=(s[5]+s[6])/2,midrange=(min+max)/2;
 const gates=d.map((x,k)=>({x:mod(k*2*Q+x,Y),label:mod(1-k,12)})).sort((a,b)=>a.x-b.x);
 const addr=(g,t)=>{let a=g.filter(b=>b.x<=t).at(-1)??g.at(-1);return a.label};
 function compare(shift){let p=d.map((x,k)=>({x:mod(k*2*Q+shift,Y),label:mod(1-k,12)})).sort((a,b)=>a.x-b.x);let e=[0,Y,...gates.map(b=>b.x),...p.map(b=>b.x)].sort((a,b)=>a-b);let mismatch=0,hist={};for(let i=1;i<e.length;i++){let w=e[i]-e[i-1];if(w<1e-10)continue;let t=(e[i]+e[i-1])/2,delta=mod(addr(gates,t)-addr(p,t),12);hist[delta]=(hist[delta]??0)+w;if(delta!==0)mismatch+=w;}return {shift,mismatch,percent:mismatch/Y*100,analytic:d.reduce((sum,x)=>sum+Math.abs(x-shift),0),hist}}
 const comparisons=[0,Q,median,midrange,-Q,s[5],s[6]].map(compare);let p=d.map((x,k)=>({x:k*2*Q,label:mod(1-k,12)}));const witness=[1,6].map(t=>({t,actual:addr(gates,t),proxy:addr(p,t),hour:4,actualM:mod(addr(gates,t)+3-4,12),proxyM:mod(addr(p,t)+3-4,12)}));
 return {name,delays:d,min,max,range:max-min,medianInterval:[s[5],s[6]],median,midrange,minimax:(max-min)/2,comparisons,gates,witness,checks:{all12:d.length===12,cycle:Math.abs(24*Q-Y)<1e-9,withinHalf:d.every(x=>Math.abs(x)<Q),nonuniform:max-min>9,exactMeasure:comparisons.every(x=>Math.abs(x.mismatch-x.analytic)<1e-8),medianOptimal:comparisons.every(x=>x.mismatch>=comparisons[2].mismatch-1e-8),medianPlateau:Math.abs(comparisons[5].mismatch-comparisons[6].mismatch)<1e-8,nonzeroMinimum:comparisons[2].mismatch>27,witnessSameProxy:witness[0].proxy===witness[1].proxy&&witness[0].actual!==witness[1].actual,witnessOutput:witness[0].proxyM===witness[1].proxyM&&witness[0].actualM!==witness[1].actualM}};
 });return {Q,Y,results}
}
const j=JSON.parse(readFileSync(new URL("../原始证据/GZ1230_崇天历十二次实躔月将与宋代土王策单位校验实际输出_chatgpt.json",import.meta.url),'utf8'));
const result=calculate(j);if(!result.results.every(a=>Object.values(a.checks).every(Boolean)))throw Error('failed checks');console.log(JSON.stringify(result,null,2));
