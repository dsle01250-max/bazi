import fs from 'node:fs';
function experiment(old,g){
let checks=0;const ok=x=>{if(!x)throw Error("check "+(checks+1));checks++};const mod=(x,m)=>(x%m+m)%m;const phases=["水","火","木","金","土"];
// Exact integer ticks: 18 ticks/day. 5d=90, 4.5d=81, 360/81=80 ticks.
const models=[{name:"72候",n:72,step:90},{name:"81数4.5日",n:81,step:81},{name:"81数均分360",n:81,step:80},{name:"72数4.5日",n:72,step:81}].map(x=>{let boundaries=Array.from({length:x.n+1},(_,i)=>i*x.step);return {...x,totalTicks:x.n*x.step,common:boundaries.filter(t=>t<=6480&&t%90===0).map(t=>t/18),boundaries};});
ok(models.map(x=>x.totalTicks).join()==="6480,6561,6480,5832");ok(models[1].common.length===9);ok(models[2].common.length===10);ok(models[1].totalTicks-models[0].totalTicks===81);ok(models[3].totalTicks/18===324);
const rows=old.rows.map(x=>({...x,phase:phases[x.d%5],dayInHou:x.d%5+1,hou:Math.floor(x.d/5),f81:Math.floor(x.d*18/81),f81Scaled:Math.floor(x.d*18/80)}));
ok(rows.length===360);ok(rows.every(x=>x.soil===(g.days[x.d].macro==="土")));ok(phases.every(p=>rows.filter(x=>x.phase===p).length===72));ok(rows.filter(x=>x.phase==="土"&&x.soil).length===16);
const quarter=Array.from({length:4},(_,q)=>{let a=rows.slice(q*90,q*90+90);return{q,counts:phases.map(p=>a.filter(x=>x.phase===p).length),intersect:phases.map(p=>a.filter(x=>x.phase===p&&x.soil).length)}});ok(quarter.every(x=>x.counts.every(n=>n===18)&&x.intersect.join()==="3,3,4,4,4"));
const period5=Array.from({length:5},(_,p)=>{let a=rows.filter(x=>mod(x.d+p,5)===4);return{p,n:a.length,intersection:a.filter(x=>x.soil).length}});ok(period5.map(x=>x.intersection).join()==="16,16,16,12,12");
const groups=Array.from({length:9},(_,i)=>({g:i,hou:[8*i,8*i+7],fan:[9*i,9*i+8],boundary:40*i,deleteCandidates:9}));ok(groups[8].hou[1]===71&&groups[8].fan[1]===80);
const deletion=Array.from({length:9},(_,drop)=>{let selected=Array.from({length:81},(_,i)=>i).filter(i=>i%9!==drop);let a=selected.map((f,h)=>({h,f,deltaTicks:f*81-h*90}));return{drop,selected,a,maxAbsTicks:Math.max(...a.map(x=>Math.abs(x.deltaTicks))),meanAbsTicks:a.reduce((s,x)=>s+Math.abs(x.deltaTicks),0)/a.length}});ok(deletion.every(x=>x.selected.length===72));ok(new Set(deletion.map(x=>x.selected.join(","))).size===9);
// Distinguish the two temporal scales across all 72 5-day bins.
const cross=Array.from({length:72},(_,h)=>{let lo=h*90,hi=lo+90;let f=[];for(let k=Math.floor(lo/81);k*81<hi;k++)f.push({k,ticks:Math.min(hi,(k+1)*81)-Math.max(lo,k*81)});return{h,f}});ok(cross.every(x=>x.f.reduce((s,y)=>s+y.ticks,0)===90));ok(cross.every(x=>x.f.length>=2));const hist={};for(let x of cross)hist[x.f.length]=(hist[x.f.length]||0)+1;
return{scope:"Received Tushu Bian interpretation, no claim that 4.5d applies uniformly to all 81 historically; candidate scales only. 18 exact ticks per day. Five-day phases literal textual order, anchored to ideal Lichun for comparison, not historical dates. Deletion patterns hypothetical.",checks,models,rows,quarter,period5,groups,deletion,cross,hist};
}
console.log(JSON.stringify(experiment(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8'))))));
