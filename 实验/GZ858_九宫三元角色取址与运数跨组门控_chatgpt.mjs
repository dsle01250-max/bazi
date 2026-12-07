// GZ858 independent research. Replay from repository root with node.
import fs from 'node:fs';
function experiment(old){
 const grids={4:[3,8,1,2,4,6,7,9,5],9:[8,4,6,7,9,2,3,5,1],2:[1,6,8,9,2,4,5,7,3],3:[2,7,9,1,3,5,6,8,4],5:[4,9,2,3,5,7,8,1,6],7:[6,2,4,5,7,9,1,3,8],8:[7,3,5,6,8,1,2,4,9],1:[9,5,7,8,1,3,4,6,2],6:[5,1,3,4,6,8,9,2,7]};
 const add=(a,d)=>1+((a-1+d)%9+9)%9,mod=(a,n)=>(a%n+n)%n,refs=[50,59,56,53],lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
 const gridChecks=Object.entries(grids).map(([s,a])=>{const b=Number(s),sums=lines.map(l=>l.reduce((z,i)=>z+a[i],0));return {b,grid:a,sums,mod9:sums.map(x=>mod(x,9)),translate:a.every((n,i)=>n===add(grids[5][i],b-5)),v:a[2],p:a[6]}});
 const E=Object.fromEntries(old.rows.slice(0,9).map(x=>[x.mewa,x.telement]));
 const rows=old.rows.map(x=>{let q=Math.floor(x.i/60),k=refs[x.k%4],w=old.rows[q*60+k],b=x.mewa,v=add(b,-3),p=add(b,3),f=add(w.mewa,-3);return {year:x.year,k:x.k,q,b,v,p,f,refYear:w.year,el:[b,v,p,f].map(n=>E[n])}});
 const count=fn=>new Set(rows.map(fn)).size;
 const keys={b:count(x=>x.b),bvp:count(x=>[x.b,x.v,x.p].join()),f:count(x=>x.f),bf:count(x=>[x.b,x.f].join()),bvpf:count(x=>[x.b,x.v,x.p,x.f].join()),elBVP:count(x=>x.el.slice(0,3).join()),elAll:count(x=>x.el.join()),kAndF:count(x=>[x.k,x.f].join())};
 const dist=Object.fromEntries([...new Set(rows.map(x=>x.f))].sort().map(n=>[n,rows.filter(x=>x.f===n).length]));
 const byq=[0,1,2].map(q=>[0,1,2,3].map(g=>rows.find(x=>x.q===q&&x.k%4===g).f));
 const examples=[{year:1958,b:6,v:3,p:9},{year:1866,b:8,v:5,p:2},{year:1926,b:2,v:8,p:5},{year:1984,b:7,f:8},{year:1989,b:2,v:8,p:5,f:8},{year:1950,b:5,v:2,p:8,f:2}].map(e=>{let z=rows.find(x=>x.year===e.year);return {expected:e,actual:z,match:Object.keys(e).every(k=>z[k]===e[k]),mismatch:Object.keys(e).filter(k=>z[k]!==e[k])}});
 const fAlt=[1950,1984,1989].map(y=>{let x=rows.find(z=>z.year===y),k=refs[x.k%4],d=k-x.k,pre=y+(d>0?d-60:d),post=y+(d<0?d+60:d),read=n=>add(old.rows[mod(n-old.rows[0].year,180)].mewa,-3);return {year:y,sameBlock:x.f,previousYear:pre,previous:read(pre),followingYear:post,following:read(post),twoEarlierYear:pre-60,twoEarlier:read(pre-60)}});
 const same=rows.filter(x=>x.v===x.f).length,allDistinct=rows.filter(x=>new Set([x.b,x.v,x.p,x.f]).size===4).length;
 const checks={source180:old.rows.length===180&&old.rows.every((x,i)=>x.i===i&&x.k===i%60),nineGrids:gridChecks.every(x=>x.translate),integerMagicOnly5:gridChecks.filter(x=>new Set(x.sums).size===1).map(x=>x.b).join()==="5",modularMagic:gridChecks.every(x=>new Set(x.mod9).size===1),fixedRoles:gridChecks.every(x=>x.v===add(x.b,-3)&&x.p===add(x.b,3)),threeDistinct:rows.every(x=>new Set([x.b,x.v,x.p]).size===3),phase:rows.slice(0,120).every((x,i)=>["b","v","p","f"].every(k=>rows[i+60][k]===add(x[k],3))),keyCounts:keys.b===9&&keys.bvp===9&&keys.bvpf===27&&keys.elBVP===9&&keys.elAll===27&&keys.kAndF===180,windRange:Object.keys(dist).join()==="2,5,8"&&Object.values(dist).every(n=>n===60),examples:examples.filter(x=>x.match).length===5&&examples[5].mismatch.join()==="f",counterexample:fAlt.every(x=>x.previous===5&&x.following===8&&x.twoEarlier===2),distinct:same===18&&allDistinct===120};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
 return {scope:"GZ788 frozen nominal 180-year labels, Cornu nine diagrams and three fixed role offsets; fortune same wood-rat 60-block candidate, explicit 1950 counterexample retained. Not a full chart or actual year-boundary validation.",grids:gridChecks,refs,rows,keys,dist,byq,examples,fAlt,same,allDistinct,checks};
}
const old=JSON.parse(fs.readFileSync('原始证据/GZ788_藏历梅瓦180年与纳音生肖可逆编码实际输出_chatgpt.json','utf8'));
console.log(JSON.stringify(experiment(old),null,2));
