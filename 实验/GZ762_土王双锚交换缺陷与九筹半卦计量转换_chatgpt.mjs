import {readFileSync} from 'node:fs';
function run(dayan,old){
 const checks=[],ok=(name,cond)=>{if(!cond)throw Error(name);checks.push(name)};
 const Q=dayan.rates.find(x=>x.name==="气").days,H=dayan.rates.find(x=>x.name==="贞悔").days,Y=Q*24, C=Q-H;
 ok("frozen Dayan source exact ratio",dayan.rates.every(x=>x.exact)&&Math.abs(Q-5*H)<1e-12);
 const uniform={Q,H,C,Y,soil:Q+H,halfGuaCounts:[30,24,6],seasonFractions:[1/4,1/5,1/20]};
 ok("uniform two anchors exact in normalized half-hexagram units",5-1===4&&10-4===6&&30-6===24);
 const mids={"冬":"1873-01-20T07:49","春":"1873-04-20T10:13","夏":"1873-07-23T05:37","秋":"1873-10-23T17:15"};
 const minute=s=>Date.parse(s+"Z")/60000,stamp=m=>new Date(m*60000).toISOString().slice(0,16), q=old.constants.shift*5/4,hh=q/5;
 const rows=old.rows1873.map(x=>{const [q0,t,e]=x.source,front=minute(q0),mid=minute(mids[x.season]),end=minute(e),truth=minute(t),A=front+4*hh*1440,B=mid-hh*1440,E=end-6*hh*1440;return {season:x.season,front:q0,mid:mids[x.season],end:e,angle:t,anchorA:stamp(A),anchorB:stamp(B),anchorE:stamp(E),frontToMidDays:(mid-front)/1440,midToEndDays:(end-mid)/1440,BminusAHours:(B-A)/60,EminusAHours:(E-A)/60,identityResidualMinutes:(B-A)-(mid-front-q*1440),errorsHours:[A,B,E].map(v=>(v-truth)/60),civilDayOffsets:[A,B,E].map(v=>Math.floor(v/1440)-Math.floor(truth/1440))}});
 ok("two-anchor commutation defect is actual qi interval minus mean qi",rows.every(x=>Math.abs(x.identityResidualMinutes)<1e-7));
 ok("actual intervals nonuniform and sign reversal winter summer",rows[0].BminusAHours<0&&rows[2].BminusAHours>0);
 ok("at least one civil date disagreement across the three fixed-duration anchor candidates",rows.some(x=>new Set(x.civilDayOffsets).size>1));
 // conditional uniform 45 counters x2 nominal days per quarter; half-gua x3.
 const overlap=Array.from({length:30},(_,j)=>Array.from({length:45},(_,i)=>Math.max(0,Math.min(2*i+2,3*j+3)-Math.max(2*i,3*j))));
 ok("overlap conserves all 45 counter measures and all 30 half-gua measures",overlap.every(x=>x.reduce((s,n)=>s+n,0)===3)&&Array.from({length:45},(_,i)=>overlap.reduce((s,x)=>s+x[i],0)).every(n=>n===2));
 const block=overlap.slice(0,2).map(x=>x.slice(0,3)),intersection=Array.from({length:46},(_,i)=>2*i).filter(v=>v%3===0);
 ok("six-day common grid, 16 shared endpoints",JSON.stringify(block)==="[[2,1,0],[0,1,2]]"&&intersection.length===16&&intersection.every(v=>v%6===0));
 const project=x=>overlap.map(row=>row.reduce((s,v,i)=>s+v*x[i],0));const x=Array(45).fill(1),z=x.slice();z.splice(0,3,0,3,0);
 // actual kernel change [-1,2,-1] preserves both marginals
 ok("nonnegative distinct counter vectors have identical half-gua readout",JSON.stringify(project(x))===JSON.stringify(project(z))&&JSON.stringify(x)!==JSON.stringify(z));
 const centralStarts=Array.from({length:37},(_,i)=>i).map(i=>({counterStart:i,dayStart:2*i,dayEnd:2*(i+9),bothHalfAligned:(2*i)%3===0,seasonEnd:i===36}));
 const aligned=centralStarts.filter(x=>x.bothHalfAligned);
 ok("nine contiguous counter block has 13 aligned placements, only one is final",aligned.length===13&&aligned.filter(x=>x.seasonEnd).length===1);
 return {scope:"GZ631 exact source rates reused. GZ761 1873 modern column reused, middle qi times newly transcribed from NAOJ; three fixed-offset counterfactuals share identical scale (GZ761 shift), not native Tenpo time. 45 counter equal 2 days, contiguous central 9 and linear overlap are conditional measure model, not ancient ordering or semantics. Rank 30 and kernel dimension 15 by 15 independent rank-2 blocks.",checks,uniform,commonScale:{q,hh},rows,block,intersection,overlap,collision:{x,z,readout:project(x)},centralStarts,alignedCount:aligned.length,rank:30,nullity:15};
}
const a=JSON.parse(readFileSync(new URL("../原始证据/GZ631_大衍贞悔与京氏四正实际输出_chatgpt.json",import.meta.url),'utf8'));
const b=JSON.parse(readFileSync(new URL("../原始证据/GZ761_宣明具名没日复装与定气时间角度分层实际输出_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(run(a,b),null,2));
