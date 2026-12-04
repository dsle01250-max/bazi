import {readFileSync} from 'node:fs';
function run(old,calendar,soil){
 const R=[16,28,38,46,54,62,70,78,86,93,100,108,116,124,132,140,148,156,166,178,196,208,218,226,234,242,250,258,266,273,280,288,296,304,312,320,328,336,346,358],mod=(a,b)=>((a%b)+b)%b;
 const rank=R.map(x=>x-1),gaps=R.map((x,i)=>(R[(i+1)%40]+(i===39?360:0))-x),hist={};gaps.forEach(x=>hist[x]=(hist[x]||0)+1);
 const phase=Array.from({length:9},(_,p)=>({p,match:rank.filter(r=>r%9===p).length,mae:rank.reduce((sum,r)=>sum+Math.min(mod(r-p,9),mod(p-r,9)),0)/40}));
 const geometry={hist,phase,half:rank.filter(r=>rank.includes(mod(r+180,360))).length,season:[0,1,2,3].map(s=>rank.filter(r=>Math.floor(r/90)===s).length),byLichun:[0,1,2,3].map(s=>rank.filter(r=>Math.floor(mod(r-45,360)/90)===s).length)};
 const month=[30,30,29,30,30,29],day=(m,d)=>month.slice(0,m-7).reduce((a,b)=>a+b,0)+d-1;
 const qi=[[7,8,15],[7,23,16],[8,8,17],[8,23,18],[9,8,19],[9,24,20],[10,10,21],[10,25,22],[11,10,23],[11,26,24],[12,11,25],[12,26,26]].map(([m,d,k])=>({d:day(m,d),k}));
 // Table 6 raw values from p17, matching table 3 address chronologically; not independent holdout from aggregate.
 const obs=[
 [7,8,226,"卯02","酉35",56,44],[7,16,234,"卯03","酉34",55,45],[7,24,242,"卯05","酉32",54,46],[8,2,250,"卯11","酉30",53,47],[8,10,258,"卯13","酉24",52,48],[8,18,266,"卯15","酉32",51,49],[8,25,273,"卯正","酉正",50,50],[9,2,280,"卯22","酉15",49,51],[9,10,288,"卯24","酉13",48,52],[9,19,296,"卯30","酉11",47,53],[9,27,304,"卯32","酉05",46,54],[10,6,312,"卯34","酉03",45,55],[10,14,320,"卯35","酉02",44,56],[10,22,328,"卯41","酉01",43,57],[10,30,336,"辰01","申40",42,58],[11,10,346,"辰02","申35",40,59],[11,23,358,"辰?2","申34",40,60],[12,11,16,"辰02","申35",41,59],[12,23,28,"辰01","申40",42,58]];
 const target=Object.fromEntries(obs.map(([m,d,t,r,s,l,n])=>[t,{r,s,l,n}]));target[266].s="酉22";target[346].l=41;target[358].r="辰02"; // published aggregate, accept no-half variant
 const omit=[[7,1],[9,11],[11,21]].map(x=>day(...x)),ext=[[7,3],[9,6],[11,10]].map(x=>day(...x)),base=day(7,8);
 const rows=obs.map(([m,d,t,r,s,l,n])=>{let x=day(m,d),a=qi.filter(q=>q.d<=x).at(-1),local=mod(15*a.k+x-a.d-omit.filter(o=>o>=a.d&&o<x).length,360)+1,rawLocal=mod(15*a.k+x-a.d,360)+1,raw=mod(225+x-base,360)+1,correct=mod(225+x-base-omit.filter(o=>o>=base&&o<x).length,360)+1,both=mod(225+x-base-omit.filter(o=>o>=base&&o<x).length+ext.filter(o=>o>=base&&o<x).length,360)+1;return {m,d,t,r,s,l,n,local,rawLocal,raw,correct,both,target:target[t]}});
 const scores=Object.fromEntries(["local","rawLocal","raw","correct","both"].map(k=>[k,rows.filter(r=>r[k]===r.t).length]));
 const fields=Object.fromEntries(["r","s","l","n"].map(k=>[k,rows.filter(r=>r[k]===r.target[k]).length]));
 const {Y,U}=calendar.constants,hou=5*U+611*8+7,gua=6*U+734*8+2,chen=12*U+1468*8+4;
 const divs=Array.from({length:40},(_,i)=>{let d=i*9;return {d,hou:d%5===0,gua:d%6===0,halfGua:d%3===0,earthBoundary:d%18===0}});
 const n={hou:divs.filter(x=>x.hou).length,gua:divs.filter(x=>x.gua).length,either:divs.filter(x=>x.hou||x.gua).length,both:divs.filter(x=>x.hou&&x.gua).length,halfGua:divs.filter(x=>x.halfGua).length};
 const oldSoil=soil.segments.map(x=>({season:x.season,start:x.oldStart,end:x.oldEnd+1,guaStart:x.oldStart%6===0,guaEnd:(x.oldEnd+1)%6===0,mid:(x.oldStart+9)%6}));
 const assertions={prior8:old.variants[0].scores[0]===8,forty:rank.length===40&&new Set(rank).size===40&&gaps.reduce((a,b)=>a+b,0)===360,nonuniform:hist[9]===undefined&&Math.max(...phase.map(x=>x.match))===8,half:geometry.half===40,dates19:scores.local===19&&scores.correct===19,negative:scores.rawLocal===17&&scores.raw===9&&scores.both===8,fieldRaw:fields.r===18&&fields.s===18&&fields.l===18&&fields.n===19,constants:hou*72===Y*8&&gua*60===Y*8&&chen*30===Y*8,nineBoundary:n.hou===8&&n.gua===20&&n.either===24&&n.both===4&&n.halfGua===40,soil:oldSoil.every(x=>x.guaStart&&x.guaEnd&&x.mid===3)};
 return {scope:"Table 3 aggregate addresses transcribed from historical calendar research, table 6 raw 998 rows are part of that same corpus; within-source reconstruction not independent holdout. No historical 9-day magic bridge implied. Winter-solstice rank 0 for sunrise table, Lichun rank 0 for GZ620 soil. The shift is 45 effective ranks; phase-optimization diagnostic only.",R,rank,gaps,geometry,month,qi,omit,ext,rows,scores,fields,constants:{Y,U,hou,gua,chen,halfGua:gua/2},divs,n,oldSoil,assertions};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const out=run(read('../原始证据/GZ629_具注历没日留出与零余实际输出_chatgpt.json'),read('../原始证据/GZ628_宣明没日原术与日界实际输出_chatgpt.json'),read('../原始证据/GZ620_中气双九与季末土旺实际输出_chatgpt.json'));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
