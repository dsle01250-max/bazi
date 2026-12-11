import {readFileSync} from 'node:fs';
function analyze(x){
const fs=['T','M','P','A','B'], target={T:'申',M:'卯',P:'金火月',A:'0,1,2,3,4,5',B:'酉'};
const rows=x.rows.map((r,i)=>({id:i,time:r.time,model:r.model,month:r.month,T:r.time,M:r.fate.branch,P:r.trip,A:r.agePred.join(','),B:r.body?.branch??null}));
const subsets=fs=>Array.from({length:2**fs.length},(_,i)=>fs.filter((_,j)=>i>>j&1)).sort((a,b)=>a.length-b.length);
const survivors=(f,t=target,rs=rows)=>rs.filter(r=>f.every(k=>r[k]===null||r[k]===t[k])).map(r=>r.id);
const minimal=(fs,want)=>{const out=[];for(const f of subsets(fs)){if(out.some(a=>a.every(k=>f.includes(k))))continue;if(survivors(f).join()===want.join())out.push(f)}return out};
const direct=['T','M','P','A'], relaxed=['M','P','A'];
const selected=survivors(direct), broad=survivors(relaxed), conditional=survivors([...relaxed,'B']);
const signatureGroups=(fs,rs)=>{const g={};for(const r of rs){const k=JSON.stringify(fs.map(f=>r[f]));(g[k]??=[]).push(r.id)}return g};
const directGroups=signatureGroups(direct,rows), relaxedGroups=signatureGroups(relaxed,rows);
const disagreement=rows.map(r=>({id:r.id,model:r.model,time:r.time,mismatch:direct.filter(f=>r[f]!==target[f]),rootMismatch:['T','M'].filter(f=>r[f]!==target[f])}));
const bodyValues=[...new Set(rows.filter(r=>broad.includes(r.id)).map(r=>r.B).filter(v=>v!==null))];
const bodyScenarios=bodyValues.map(B=>({B,ids:survivors([...relaxed,'B'],{...target,B})}));
const pairs=[];for(let i=0;i<rows.length;i++)for(let j=i+1;j<rows.length;j++){const a=rows[i],b=rows[j];if(a.model===b.model&&a.time===b.time&&a.month===b.month)continue;const distinguish=fs.filter(f=>a[f]!==null&&b[f]!==null&&a[f]!==b[f]);if(!distinguish.length)pairs.push([i,j])}
const directMin=minimal(direct,selected), relaxedMin=minimal(relaxed,broad);
const result={rows,selected,broad,conditional,directMin,relaxedMin,directGroups,relaxedGroups,disagreement,bodyScenarios,indistinguishablePairs:pairs,leaveOne:direct.map(k=>({omitted:k,ids:survivors(direct.filter(f=>f!==k))})),conditionalStrict:rows.filter(r=>broad.includes(r.id)&&r.B===target.B).map(r=>r.id)};
const checks=[rows.length===18,selected.length===1,broad.length===8,conditional.length===5,result.conditionalStrict.length===3,directMin.some(a=>a.join()==='T,M'),relaxedMin.some(a=>a.join()==='M'),rows.every(a=>rows.every(b=>a.M!==b.M||(a.P===b.P&&a.A===b.A))),pairs.some(p=>p.join()==='9,10'),bodyScenarios.find(a=>a.B==='酉').ids.length===5];if(checks.some(x=>!x))throw Error(JSON.stringify({checks,result}));result.assertions=checks.length;return result;
}
const x=JSON.parse(readFileSync("原始证据/GZ1146_P4071共同输入命宫下游三方主与行年联合辨识实际输出_chatgpt.json",'utf8'));console.log(JSON.stringify(analyze(x),null,2));
