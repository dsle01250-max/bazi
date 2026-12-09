import {readFileSync} from 'node:fs';
function run(old){
const z="子丑寅卯辰巳午未申酉戌亥",mod=(x,m=12)=>(x%m+m)%m;
const uniq=a=>new Set(a).size;
const rows=old.rows.map((x,p)=>{
const R=[],HF=[],same=[],frame=[];
for(let t=0;t<12;t++){
const D=mod(p+t),F=mod(11-t),H=mod(10+t);
if([0,1].includes(mod(F-D)))R.push(t+1);
if([0,1].includes(mod(F-H)))HF.push(t+1);
if(D===H)same.push(t+1);
frame.push({t,D,F,H,DH:mod(D-H),FH:mod(F-H),FD:mod(F-D),reconstructed:mod((F-H)-(D-H))});
}
return {p:z[p],R,HF,same,frame,ordered:x.single+x.other,unordered:[x.single,x.other].sort().join(""),r:x.r,first:x.single,second:x.other};
});
const classes=Object.groupBy(rows,x=>x.unordered);
const yinwan=[3,4].map(p=>({p:z[p],r:rows[p].r,ordered:rows[p].ordered,days:rows[p].R}));
const monthly=Array.from({length:12},(_,k)=>({month:mod(10+k,12)+1,H:mod(k),F:mod(-k),meet:mod(2*k)===0}));
const tests={frame:rows.every(x=>x.frame.every(y=>y.FD===y.reconstructed)),same:rows.filter(x=>x.same.length).length===1&&rows[10].same.length===12,constant:rows.every(x=>uniq(x.frame.map(y=>y.DH))===1),HF:rows.every(x=>x.HF.join()==="1,7"),only2:rows.filter(x=>x.R.join()===x.HF.join()).length===2,oldGate:rows.every(x=>x.R.join()===[x.r,x.r+6].join()),unordered:uniq(rows.map(x=>x.unordered))===6&&Object.values(classes).every(x=>x.length===2),ordered:uniq(rows.map(x=>x.ordered))===7,withDay:uniq(rows.map(x=>x.unordered+":"+x.r))===12,yinwan:yinwan[0].ordered===yinwan[1].ordered&&yinwan[0].r===yinwan[1].r+1,monthly:monthly.filter(x=>x.meet).map(x=>x.month).join()==="11,5"};
for(const [k,v] of Object.entries(tests))if(!v)throw Error(k);
return {rows,classes:Object.fromEntries(Object.entries(classes).map(([k,v])=>[k,v.map(x=>({p:x.p,r:x.r,ordered:x.ordered}))])),yinwan,monthly,tests};
}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ994_秦汉反支双向相遇与四分历换节日界不可辨识实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
