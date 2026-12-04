import {readFileSync} from 'node:fs';
const load=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(full,tab){
const G="甲乙丙丁戊己庚辛壬癸",Z="子丑寅卯辰巳午未申酉戌亥",L=[2,4,5,7,5,7,8,10,11,1],X=[3,10,5,0,4,8,6,1,2,9,7,11],C=x=>(x+6)%12,key=(d,b)=>d+","+b,T=new Map(tab.all.filter(x=>x.k===0).map(x=>[key(x.d,x.b),x]));
const rows=full.rows.filter(x=>x.kind==="伏吟").map(x=>{
const {d,b}=x,p=d===1||d===9||d%2===0?L[d]:b,q=X[p]===p?(d%2===0||d===1?b:L[d]):X[p],raw=X[q],repeat=raw===p,self=raw===q,kind=d===9?"不虞":X[p]===p||repeat?"杜传":d%2===0?"自任":"自信";
const seq={pure:[p,X[p],X[X[p]]],selfOnly:[p,q,self?C(q):raw],cycleBreak:[p,q,self||repeat?C(q):raw],summarySwap:[p,q,self||repeat?C(q):raw]};if([3,5,7].includes(d)&&b===3)seq.summarySwap=[3,6,0];
const tx=T.get(key(d,b));return{d,b,day:G[d]+Z[b],kind,p,q,raw,self,repeat,seq,old:x.t,table:tx.norm,status:tx.status};
});
const same=(a,b)=>a.join(",")===b.join(","),forms=Object.keys(rows[0].seq),stats=Object.fromEntries(forms.map(k=>[k,{old:rows.filter(x=>same(x.seq[k],x.old)).length,clearTable:rows.filter(x=>x.status!=="OCR"&&x.seq[k].map(i=>Z[i]).join("")===x.table).length}]));
const counts=rows.reduce((o,x)=>(o[x.kind]=(o[x.kind]||0)+1,o),{}),three=rows.filter(x=>x.repeat&&!x.self),selfFirst=rows.filter(x=>X[x.p]===x.p),selfMid=rows.filter(x=>x.self),dist=Object.fromEntries(forms.map(k=>[k,new Set(rows.map(x=>x.seq[k].join(","))).size]));
const localEdges=[["卯→子",X[3]===0,C(3)===0],["子→午",X[0]===6,C(0)===6],["卯→午",X[3]===6,C(3)===6],["午→子",X[6]===0,C(6)===0]];
const commute=Array.from({length:12},(_,x)=>({x:Z[x],XC:Z[X[C(x)]],CX:Z[C(X[x])],same:X[C(x)]===C(X[x])}));
const assertions={n60:rows.length===60,old60:stats.cycleBreak.old===60,three:three.length===3&&three.every(x=>[3,5,7].includes(x.d)&&x.b===3),summary57:stats.summarySwap.old===57,counts:counts.不虞===6&&counts.自任===24&&counts.自信===9&&counts.杜传===21,clear55:stats.cycleBreak.clearTable===55};
if(Object.values(assertions).some(x=>!x))throw Error(JSON.stringify({stats,counts,three,assertions}));
return {scope:"60 frozen fuyin addresses, no new 720 enumeration. Compare punishment/clash operators and class labels; source printed summary order vs detail, no divination prediction.",X,clash:Array.from({length:12},(_,x)=>C(x)),counts,stats,dist,three,selfFirst:selfFirst.length,selfMid:selfMid.length,localEdges,commute,rows,assertions}
}
console.log(JSON.stringify(run(load('实验/历推GZ279_实际输出_chatgpt.json'),load('实验/历推GZ284_实际输出_chatgpt.json')),null,2));
