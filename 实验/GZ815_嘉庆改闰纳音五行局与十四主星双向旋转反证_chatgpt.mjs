import {readFileSync} from 'node:fs';
function study(a){
const mod=(x,n=12)=>((x%n)+n)%n,br="子丑寅卯辰巳午未申酉戌亥",st="甲乙丙丁戊己庚辛壬癸",ny="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水",bureau={水:2,木:3,金:4,土:5,火:6};
const pillars=Array.from({length:60},(_,k)=>st[k%10]+br[k%12]),elem=p=>ny[Math.floor(pillars.indexOf(p)/2)],taix=k=>"金木土火水"[mod(49-[k,k+1].map(x=>9-x%5+9-x%6).reduce((a,b)=>a+b,0),5)];
const nt=Array.from({length:30},(_,i)=>({pair:pillars[2*i]+pillars[2*i+1],table:ny[i],taix:taix(i*2)}));
const Z=(n,d)=>{let q=Math.ceil(d/n),r=n*q-d;return mod(1+q+(r%2?-r:r))};
const refs={2:{丑:[1,24,25],寅:[2,3,26,27],卯:[4,5,28,29],辰:[6,7,30],巳:[8,9],午:[10,11],未:[12,13],申:[14,15],酉:[16,17],戌:[18,19],亥:[20,21],子:[22,23]},3:{辰:[1,9,11],丑:[2,28],寅:[3,9],巳:[4,12,14],卯:[6,8],午:[7,15,17],未:[10,18,20],申:[13,21,23],酉:[16,24,26],戌:[19,27,29],亥:[22,30],子:[25]},4:{巳:[6,16,19,25],午:[10,20,23,29],未:[14,24,27],申:[18,28],辰:[2,12,15,21],酉:[22],卯:[8,11,17],戌:[26],寅:[4,7,13],丑:[3,9],子:[5],亥:[1]},5:{巳:[8,20,24],午:[1,13,25,29],未:[6,18,30],申:[11,23],辰:[3,15,19,27],酉:[16,28],卯:[10,14,22],戌:[21],寅:[5,9,17],丑:[4,12],子:[7],亥:[2,26]},6:{巳:[10,24,29],午:[2,16,30],未:[8,22],申:[14,28],辰:[4,18,23],酉:[1,20],卯:[12,17,27],戌:[7,26],寅:[6,11,21],丑:[5,15,25],子:[9,19],亥:[3,13]}};
let table=[];for(let n=2;n<=6;n++)for(let d=1;d<=30;d++){let raw=Object.entries(refs[n]).filter(([b,ds])=>ds.includes(d)).map(([b])=>b);table.push({n,d,raw,computed:br[Z(n,d)],match:raw.length===1&&raw[0]===br[Z(n,d)]})}
const names=["紫微","天机","太阳","武曲","天同","廉贞","天府","太阴","贪狼","巨门","天相","天梁","七杀","破军"];
function state(M,ys,d){let s=mod(2*(ys%5)+2+mod(M-2),10),p=st[s]+br[M],e=elem(p),n=bureau[e],z=Z(n,d),f=mod(4-z),stars=[0,-1,-3,-4,-5,-8].map(x=>mod(z+x)).concat([0,1,2,3,4,5,6,10].map(x=>mod(f+x)));return {M,p,e,n,z,f,stars}}
let rows=[],groups=[],samples=[];
for(const x of a.changed){let counts={total:0,ming:0,pillar:0,bureau:0,z:0,relative:0,notRigid:0,rotationWithMing:0,year:0,allAbsoluteSame:0};for(let d=1;d<=x.days;d++)for(let h=0;h<12;h++){let g=a.grid.find(q=>q.i===x.i&&q.h===h),ey=x.i>=16?0:9,ly=x.i>=15?0:9,E=state(g.E[0],ey,d),L=state(g.L[0],ly,d),delta=mod(L.M-E.M),dz=mod(L.z-E.z),df=mod(L.f-E.f),rel=E.stars.some((v,k)=>mod(v-E.M)!==mod(L.stars[k]-L.M));let flags={total:true,ming:!!delta,pillar:E.p!==L.p,bureau:E.n!==L.n,z:!!dz,relative:rel,notRigid:dz!==df,rotationWithMing:dz===delta&&df===delta,year:ey!==ly,allAbsoluteSame:!dz};for(let k in flags)counts[k]+=Number(flags[k]);rows.push({i:x.i,d,h,E,L,delta,dz,df,flags});}groups.push({i:x.i,...counts});}
const totals=Object.fromEntries(Object.keys(groups[0]).filter(k=>k!=="i").map(k=>[k,groups.reduce((n,g)=>n+g[k],0)]));
for(let x of a.samples){let row=rows.find(r=>r.i===x.i&&r.d===x.d&&r.h===6);samples.push({date:x.date,...row})}
const collisions={};for(let n=2;n<=6;n++)for(let d=1;d<=30;d++)(collisions[Z(n,d)]??=[]).push([n,d]);
const gates=Array.from({length:24},(_,i)=>{let l=i*15,B=mod(2+Math.floor(mod(l-315,360)/30)),J=mod(10-Math.floor(l/30));return {l,B:br[B],J:br[J],sum:mod(B+J),liuhe:mod(B+J)===1}});
const check=[ny.length===30,nt.every(x=>x.table===x.taix),table.filter(x=>x.match).length===147,rows.length===2496,totals.ming===2136,totals.year===360,rows.every(x=>mod(x.E.z+x.E.f)===4&&mod(x.L.z+x.L.f)===4),rows.every(x=>x.flags.notRigid===(x.dz!==0&&x.dz!==6)),rows.filter(x=>x.delta===1).every(x=>x.flags.relative),rows.every(x=>x.E.stars.length===14&&x.L.stars.length===14),samples[1].E.n===samples[1].L.n,totals.rotationWithMing===360,gates.every((x,i)=>x.sum===1+i%2),gates.filter(x=>x.liuhe).length===12];
if(!check.every(Boolean))throw Error(JSON.stringify({check,totals}));return {nt,table,names,groups,totals,samples,rows,collisions,gates,check};
}
const a=JSON.parse(readFileSync(new URL('../'+"原始证据/GZ814_万年书四十九节气日号与嘉庆改闰跨层排盘不变量实际输出_chatgpt.json",import.meta.url),'utf8'));console.log(JSON.stringify(study(a),null,2));
