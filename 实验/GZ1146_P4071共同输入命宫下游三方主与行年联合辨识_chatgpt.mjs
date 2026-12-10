import fs from 'node:fs';
function run(x){
const B="子丑寅卯辰巳午未申酉戌亥",mod=(a,n)=>(a%n+n)%n,sign=b=>mod(10-B.indexOf(b),12),trip=b=>x.tripDay[B.indexOf(b)%4],obs=x.observedAges;
const rows=x.rows.map(r=>{const s=sign(r.fate.branch),t=trip(r.fate.branch),pred=obs.map(([a])=>mod(s+a-1,12)),ageHits=pred.filter((p,i)=>p===obs[i][1]).length;return{time:r.time,model:r.model,month:r.month,fate:r.fate,body:r.body,trip:t,tripHit:t===x.observedTrip,agePred:pred,ageHits,fateHit:r.fateMatch,bodyHit:r.body===null?null:r.body.branch===x.status.bodyTarget.value.branch}});
const summarize=rr=>({total:rr.length,trip:rr.filter(r=>r.tripHit).length,age:rr.filter(r=>r.ageHits===obs.length).length,fate:rr.filter(r=>r.fateHit).length,tripAge:rr.filter(r=>r.tripHit&&r.ageHits===obs.length).length,allDirect:rr.filter(r=>r.tripHit&&r.ageHits===obs.length&&r.fateHit).length,plusConditionalBody:rr.filter(r=>r.tripHit&&r.ageHits===obs.length&&r.fateHit&&r.bodyHit===true).length,unknownBody:rr.filter(r=>r.fateHit&&r.bodyHit===null).length});
const summary=Object.fromEntries(["申","辰"].map(t=>[t,summarize(rows.filter(r=>r.time===t))]));
const roleGroups={};for(const r of rows){const k=[r.time,r.fate.branch].join(":");(roleGroups[k]??=[]).push({model:r.model,month:r.month,body:r.body?.branch??null});}
const anchorDomain=Array.from({length:12},(_,s)=>({s,trip:trip(B[mod(10-s,12)]),ageHits:obs.filter(([a,p])=>mod(s+a-1,12)===p).length}));
const freePhase=anchorDomain.flatMap(({s,trip})=>[-1,1].flatMap(dir=>Array.from({length:12},(_,offset)=>({s,trip,dir,offset,hit:obs.every(([a,p])=>mod(s+dir*(a-1)+offset,12)===p)})))).filter(r=>r.hit);
const leaveOne=obs.map((_,i)=>({omitted:obs[i][0],solutions:anchorDomain.filter(({s})=>obs.every(([a,p],j)=>i===j||mod(s+a-1,12)===p)).map(r=>r.s)}));
const check={rows18:rows.length===18,triplicityThreeAnchors:anchorDomain.filter(r=>r.trip===x.observedTrip).length===3,fixedAgeUnique:anchorDomain.filter(r=>r.ageHits===obs.length).length===1,sharedAnchor:rows.every(r=>r.fateHit===(r.ageHits===obs.length)),tripCannotDiscriminateBoth:rows.filter(r=>r.fateHit).every(r=>r.tripHit),originalOne:summary["申"].allDirect===1,alternativeSeven:summary["辰"].allDirect===7,freeOffset12:freePhase.length===12,freeOffsetTrip3:freePhase.filter(r=>r.trip===x.observedTrip).length===3,leaveOneSame:leaveOne.every(r=>r.solutions.length===1&&r.solutions[0]===7)};
return {rows,summary,roleGroups,anchorDomain,freePhase,leaveOne,checks:check};
}
const input=JSON.parse(fs.readFileSync(new URL('../原始证据/GZ1146_P4071共同输入命宫下游三方主与行年联合辨识输入_chatgpt.json',import.meta.url),'utf8'));const out=run(input);console.log(JSON.stringify(out,null,2));if(!Object.values(out.checks).every(Boolean))process.exitCode=1;
