import {readFileSync} from 'node:fs';
function audit(x){
const p=["木","火","土","金","水"],ix=p.map(v=>x.p.indexOf(v)),N=ix.map(i=>ix.map(j=>x.table[i][j])),mod=(n,k)=>(n%k+k)%k,role=["旺","相","死","囚","休"];
const rows=p.flatMap((a,i)=>p.flatMap((b,j)=>i===j?[]:[{a,b,offset:mod(j-i,5),role:role[mod(j-i,5)],N:N[i][j]}]));
const groups=[1,2,3,4].map(d=>({d,role:role[d],counts:Object.fromEntries([-1,0,1].map(n=>[n,rows.filter(r=>r.offset===d&&r.N===n).length]))}));
const pair=p.flatMap((a,i)=>p.flatMap((b,j)=>j>i?[{a,b,ab:N[i][j],ba:N[j][i]}]:[]));
const support=p.map((a,i)=>({a,n:N[i].filter(v=>v===1).length,z:N[i].filter(v=>v===0).length,e:N[i].filter(v=>v===-1).length}));
const comps=x.compound.filter(r=>p.includes(r.a)&&p.includes(r.b)),hist=Object.fromEntries([-2,-1,0,1,2].map(n=>[n,comps.filter(r=>r.c===n).length]));
const china=p.map((_,i)=>p.map((_,j)=>role[mod(j-i,5)]));
const states=rows.flatMap(r=>p.map((season,k)=>({a:r.a,b:r.b,season,relation:r.role,state:china[k][p.indexOf(r.b)],indianFixedRelativeHouse:comps.find(t=>t.a===r.a&&t.b===r.b&&t.d===1).c})));
const rescue=p.map((victim,j)=>{let attacker=mod(j-2,5),child=mod(j+1,5);return{victim,attacker:p[attacker],child:p[child],childRestrainsAttacker:mod(attacker-child,5)===2,indianChildToAttacker:N[child][attacker]}});
const bestRoleMap=groups.reduce((s,g)=>s+Math.max(...Object.values(g.counts)),0);
const checks={fixedIdentity:ix.every(i=>i>=0),offdiag20:rows.length===20,indianCounts:rows.filter(r=>r.N===1).length===7&&rows.filter(r=>r.N===-1).length===4,asym5:pair.filter(r=>r.ab!==r.ba).length===5,noUniformMap:bestRoleMap===13,seasonRows:china.every(r=>new Set(r).size===5),dynamic240:comps.length===240,perPairTwo:rows.every(r=>new Set(comps.filter(c=>c.a===r.a&&c.b===r.b).map(c=>c.c)).size===2),externalState:states.length===100&&rows.every(r=>{const s=states.filter(t=>t.a===r.a&&t.b===r.b);return new Set(s.map(t=>t.state)).size===5&&new Set(s.map(t=>t.indianFixedRelativeHouse)).size===1}),rescue5:rescue.every(r=>r.childRestrainsAttacker),degreeNonregular:new Set(support.map(s=>s.n)).size>1};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return{scope:"fixed physical planet identities; induced graph not whole seven-planet system; Chinese abstract relation/season role only, no quantified efficacy; Indian Satya main variant from GZ1198; synthetic independent context not historical ephemeris",p,N,rows,groups,pair,support,hist,bestRoleMap,china,states,rescue,checks};
}
const source=process.argv[2]||"原始证据/GZ1198_七曜友敌宫位生成与迟疾因果方向分离实际输出_chatgpt.json";
console.log(JSON.stringify({source,sourceBlob:"bb829c19f0f4642301c251704933150a1f513e2b",...audit(JSON.parse(readFileSync(source,'utf8')))},null,2));
