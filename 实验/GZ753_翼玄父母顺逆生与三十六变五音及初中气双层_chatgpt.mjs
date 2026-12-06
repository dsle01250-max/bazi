import {readFileSync} from "node:fs";
function run(h,s,p){
const checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(x,n)=>(x%n+n)%n;
const E=["木","火","土","金","水"],father={木:"金",金:"火",火:"水",水:"土",土:"木"},mother={木:"火",火:"土",土:"金",金:"水",水:"木"},over={木:"土",土:"水",水:"火",火:"金",金:"木"};
ok("reverse generation is third output",E.every(x=>father[x]===mother[over[x]]&&father[x]===mother[mother[mother[x]]]));
const seq=Array.from({length:6},(_,k)=>{let n=mod(24+36*k,60),x=s.rows[n],a=p.days[n];return{k,n,pillar:x.pillar,qian:a.qian,branch:a.branch}});
ok("five anchor closed",seq.map(x=>x.pillar).join()==="戊子,甲子,庚子,丙子,壬子,戊子");
ok("five tones",seq.slice(0,5).map(x=>x.qian.role).join()==="宫,徵,商,羽,角"||seq.slice(0,5).map(x=>x.qian.role).join()==="宮,徵,商,羽,角");
const orbit=[];let seen=new Set();for(let d=0;d<60;d++){if(seen.has(d))continue;let x=d,a=[];do{a.push(x);seen.add(x);x=mod(x+36,60)}while(x!==d);orbit.push(a)}
ok("36 step 12 orbits",orbit.length===12&&orbit.every(a=>a.length===5&&new Set(a.map(x=>x%12)).size===1));
const names=["包","胎","养","生","浴","冠","官","王","衰","病","死","墓"];
const days=h.rows.map(x=>{let j=Math.floor((x.i%30)/5),m=x.m,old=mod(m-1,12);return {i:x.i,m,old,j,initial:j<3,newStage:names[j],oldStage:names[j+6],newUsed:true,oldUsed:j<3,clear:j<3,soil:x.human==="土",stem:x.stem}});
ok("72 unique slots",new Set(days.map(x=>[x.m,x.j].join())).size===72);
ok("old-new parallel",days.every(x=>x.oldStage===names[names.indexOf(x.newStage)+6]));
const groups=Array.from({length:72},(_,i)=>{let r=days.slice(i*5,i*5+5),count=r.filter(x=>x.soil).length,st={};for(let x of r)st[x.stem]=(st[x.stem]??0)+1;return {i,m:r[0].m,j:r[0].j,soil:count,stem:st}});
let ranked=groups.slice().sort((a,b)=>b.soil-a.soil||a.i-b.i),front=Array.from({length:73},(_,k)=>{let hit=ranked.slice(0,k).reduce((s,x)=>s+x.soil,0);return{k,days:5*k,hit,error:94+5*k-2*hit}});
const best=front.reduce((a,b)=>a.error<=b.error?a:b),stemBest=groups.reduce((a,b)=>a+Math.max(...Object.values(b.stem)),0);
ok("94 soil grid counterexample",best.error===10&&best.days===100&&best.hit===92);
const gate=days.filter(x=>x.initial),soil=days.filter(x=>x.soil),gateHit=gate.filter(x=>x.soil).length;
const pair=Array.from({length:4},(_,q)=>{let start=days.filter(x=>x.m===3*q&&x.j<3),end=days.filter(x=>x.m===3*q+2&&x.j>=3);return{q,head:start.filter(x=>x.soil).length,tail:end.filter(x=>x.soil).length}});
ok("initial gate not earth classifier",gate.length===180&&gateHit===34);
return{scope:"Yixuan 5-day hou, 60-day lifecycle and two overlapping monthly states mapped to frozen ideal 30-day months; no historical observed date or physical acoustic validation. 36-change residues modeled as +36 on sexagenary addresses, not elapsed days. Father generation graph algebraic decomposition; old/new usage follows textual gate, not earth classification. Soil upper bound arbitrary per-hou labels, not fitted native rule.",checks,seq,orbit,days,groups,front,best,stemBest,gateHit,soilCount:soil.length,pair};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(...["原始证据/GZ634_四土生命周期与主客门控实际输出_chatgpt.json","原始证据/GZ751_太玄干支别数三十址与纳音四数和合等价实际输出_chatgpt.json","原始证据/GZ743_五子日音双模型与京房六十律相生驻留双序实际输出_chatgpt.json"].map(read)),null,2));
