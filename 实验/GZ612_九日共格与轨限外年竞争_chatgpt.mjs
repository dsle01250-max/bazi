import {readFileSync} from 'node:fs';
const load=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(m,old){
const mod=(x,n)=>(x%n+n)%n,els=["木","火","金","水","土"],post=["艮","震","巽","离","坤","兑","乾","坎"],cnt=(rows,fn)=>rows.reduce((o,x)=>(o[fn(x)]=(o[fn(x)]||0)+1,o),{}),R=n=>n<=36?0:1;
function ringTest(rings){let rotations=Array.from({length:8},(_,o)=>({o,match:rings.flatMap(r=>r.map((n,i)=>+(R(n)===(mod(i-o,8)<4?0:1)))).reduce((x,y)=>x+y,0)}));return {rotations,best:Math.max(...rotations.map(x=>x.match)),perRing:rings.map(r=>Math.max(...Array.from({length:8},(_,o)=>r.filter((n,i)=>R(n)===(mod(i-o,8)<4?0:1)).length)))}}
const ding=ringTest(m.ding.rings),yang=ringTest(m.yang.rings);
let rows=m.ding.rings.flatMap((r,j)=>r.map((n,i)=>({n,p:m.ding.labels[j],slot:i,q:Math.floor((n-1)/9),k:1+mod(n-1,8),half:R(n)})));
const readouts=Array.from({length:256},(_,mask)=>mask).filter(x=>x.toString(2).replace(/0/g,"").length===4).map(mask=>({mask,k:Array.from({length:8},(_,i)=>i+1).filter(k=>mask&(1<<(k-1))),match:rows.filter(x=>x.half===((mask&(1<<(x.k-1)))?0:1)).length}));const max=Math.max(...readouts.map(x=>x.match));const slotK=Array.from({length:8},(_,i)=>cnt(rows.filter(x=>x.slot===i),x=>x.k));
const native={ding,yang,residueBest:max,residueBestMasks:readouts.filter(x=>x.match===max),slotK,firstFourResidues:readouts.find(x=>x.mask===15),fixedSlotVsResidue:rows.filter(x=>x.half===(x.k<=4?0:1)).length};
const lattice=Array.from({length:40},(_,i)=>{let s=Math.floor(i/10),z=i%10;return{i,days:[9*i+1,9*i+9],section:Math.floor(i/5),q:i%5,trigram:post[Math.floor(i/5)],season:s,half:z<4?"阳":z<8?"阴":"土",element:z<8?els[s]:"土"}});const occurrence={};for(let x of lattice)x.rank=(occurrence[x.element]??=0,occurrence[x.element]++);
const matrix=Array.from({length:8},(_,i)=>els.map(e=>lattice.filter(x=>x.section===i&&x.element===e).length));
const bestRead=(k,v)=>{let group={};for(let x of lattice){let a=group[k(x)]??={};a[v(x)]=(a[v(x)]||0)+1}return Object.values(group).reduce((s,x)=>s+Math.max(...Object.values(x)),0)};
const transpose={sectionOnly:bestRead(x=>x.section,x=>x.element),positionOnly:bestRead(x=>x.q,x=>x.element),phaseOnly:bestRead(x=>x.q,x=>x.half),sectionToHalf:bestRead(x=>x.section,x=>x.half),rankOnly:bestRead(x=>x.rank,x=>x.element),keys:new Set(lattice.map(x=>x.element+"/"+x.rank)).size,plainTranspose:lattice.filter(x=>els[x.q]===x.element).length,commonEdges:[...new Set(lattice.filter(x=>x.i%5===0&&x.i%10===0).map(x=>x.i))],matrix};
const Z="子丑寅卯辰巳午未申酉戌亥",F=(y,b)=>mod(2*y+2+mod(b-2,12),10),H=(y,b)=>mod(2*y+b,10),V=new Map;
for(const [st,b,step,mask] of [[0,0,2,7],[8,0,2,7],[1,7,-2,0],[9,7,-2,0],[6,0,2,1],[7,1,-2,6],[4,2,2,2],[5,3,-2,5],[2,4,2,4],[3,5,-2,3]])for(let j=0;j<6;j++)V.set(st*12+mod(b+step*j,12),(mask>>(j%3))&1);
let variants=old.najia.results.map(x=>{let t=[...x.actual.t].map(n=>Z.indexOf(n)),f=t.map(b=>V.get(F(x.y,b)*12+b)),h=t.map(b=>V.get(H(x.y,b)*12+b));return{kind:x.kind,y:x.y,d:x.d,b:x.b,k:x.k,t:x.actual.t,old:f,variant:h,oldOK:f.join()===x.actual.u.join(),changed:f.join()!==h.join(),stemDiff:t.map(b=>F(x.y,b)!==H(x.y,b))}});
let stats={};for(let x of variants){let s=stats[x.kind]??={n:0,changed:0,stemChanged:0};s.n++;s.changed+=x.changed;s.stemChanged+=x.stemDiff.some(Boolean)}
const assertions={ding72:ding.best===72,ring72:rows.length===72,mod8each:m.ding.rings.every(r=>new Set(r.map(n=>mod(n-1,8))).size===8),residue40:max===40,lattice40:lattice.length===40&&Object.values(occurrence).every(n=>n===8),keys40:transpose.keys===40,old1070:variants.length===1070&&variants.every(x=>x.oldOK),diffExists:variants.some(x=>x.changed)};
if(Object.values(assertions).some(x=>!x))throw Error(JSON.stringify({assertions,native,transpose,stats}));
return{scope:"Stored Ding/Yang rings and conditional ideal 360-day model, not historical date reading; post-heaven 45-day order starts Lichun; element-rank reindexing constructive not historical mapping. GZ611 stored special transmissions only; alternative outer year H per text vs F per worked example; not new historic chart.",native,lattice,transpose,najia:{stats,n:variants.length,changed:variants.filter(x=>x.changed).length,stemChanged:variants.filter(x=>x.stemDiff.some(Boolean)).length,variants},assertions}
}
console.log(JSON.stringify(run(load('实验/历推GZ309_实际输出_chatgpt.json'),load('原始证据/GZ611_特殊三传与幻图72_18实际输出_chatgpt.json')),null,2));
