// GZ860 independent research. Replay from repository root.
import fs from 'node:fs';
function experiment(j){
 const Z=[..."子丑寅卯辰巳午未申酉戌亥"],E=[..."木火土金水"],el=[4,2,0,0,2,1,1,2,3,3,2,4],N=Z.map((_,i)=>i);
 const H=[[1,7],[2,3],[8,9],[8,9],[2,3],[11,0],[11,0],[2,3],[5,6],[5,6],[2,3],[1,7]].map(a=>a.sort((a,b)=>a-b));
 const D=z=>(z+6)%12, full=z=>N.filter(t=>(el[t]-el[z]+5)%5===3),norm=a=>[...new Set(a)].sort((a,b)=>a-b),eq=(a,b)=>JSON.stringify(norm(a))===JSON.stringify(norm(b));
 const rows=N.map(z=>{let x=[z];for(let n=0;n<5;n++)x=norm(x.flatMap(t=>H[t]));return {z:Z[z],element:E[el[z]],yearMonth:H[z].map(t=>Z[t]),allController:full(z).map(t=>Z[t]),omitted:full(z).filter(t=>!H[z].includes(t)).map(t=>Z[t]),day:Z[D(z)],dayInYearMonth:H[z].includes(D(z)),dayElementRelation:(el[D(z)]-el[z]+5)%5,HD:H[D(z)].map(t=>Z[t]),DH:norm(H[z].map(D)).map(t=>Z[t]),commute:eq(H[D(z)],H[z].map(D)),fifth:x.map(t=>Z[t]),selfAfterFive:x.includes(z)}});
 const hEdges=H.flatMap((a,z)=>a.map(t=>[z,t])),fEdges=N.flatMap(z=>full(z).map(t=>[z,t])),dEdges=N.map(z=>[z,D(z)]);
 const pairRows=j.rows.filter(x=>x.i%2===0).map(a=>{const b=j.rows[a.i+1];return {a:a.pillar,b:b.pillar,fields:Object.fromEntries(["w","body","s","wind","soul"].map(k=>[k,a[k]===b[k]]))}});
 const counts=Object.fromEntries(["w","body","s","wind","soul"].map(k=>[k,pairRows.filter(x=>x.fields[k]).length]));
 const same=[];for(let i=0;i<60;i++)for(let k=i+1;k<60;k++)if(j.rows[i].w===j.rows[k].w&&j.rows[i].body===j.rows[k].body)same.push({i,k,a:j.rows[i].pillar,b:j.rows[k].pillar,adjacent:i%2===0&&k===i+1});
 const overlap=rows.filter(x=>x.dayInYearMonth).length,reciprocal=hEdges.filter(([z,t])=>H[t].includes(z)).length;
 const checks={old60:j.rows.length===60&&j.rows.every((r,i)=>r.i===i),sourceH:hEdges.length===24&&H.every(a=>a.length===2),allController:hEdges.every(([z,t])=>full(z).includes(t))&&fEdges.length===28,onlySoilOmission:rows.filter(x=>x.omitted.length).map(x=>x.z).join()==="子,亥"&&rows.filter(x=>x.omitted.length).every(x=>x.omitted.join()==="辰,戌"),dayOpposite:dEdges.length===12&&N.every(z=>D(D(z))===z&&D(z)!==z),fourOverlap:overlap===4,nonReciprocal:reciprocal===0,nonCommute:rows.every(x=>!x.commute),fifthReturnsTen:rows.filter(x=>x.selfAfterFive).length===10,adjacentInvariant:pairRows.length===30&&counts.w===30&&counts.body===30&&counts.s===10&&counts.wind===0&&counts.soul===10,projectionNotSufficient:same.length===90&&same.filter(x=>!x.adjacent).length===60};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
 return {scope:"White Beryl ff237b–238a textual branch address rules; five-step composition and H/D noncommutation are formal tests, not prescribed historical procedures. GZ789 frozen 60 nominal year labels; adjacent paired years only, not actual marriage samples.",rows,hEdges,fEdges,dEdges,overlap,reciprocal,pairRows,counts,same,checks};
}
console.log(JSON.stringify(experiment(JSON.parse(fs.readFileSync('原始证据/GZ789_藏历身五行三钥匙与纳音同构及命合异合同实际输出_chatgpt.json','utf8'))),null,2));
