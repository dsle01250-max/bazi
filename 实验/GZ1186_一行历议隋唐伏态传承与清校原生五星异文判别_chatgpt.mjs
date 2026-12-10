import {readFileSync} from 'node:fs';
function audit(x){
 const s=x.rows.find(r=>r.name==="土"),j=x.rows.find(r=>r.name==="木"),D=676,q=15+(2068+1/8)/9464;
 const delta=(62-6002)/D,mod=(v,m)=>(v%m+m)%m,C=365.26262679628064;
 const saturn=[{reading:6002,corrected:s.corrected,age:s.age,phase:s.phase},{reading:62,corrected:s.corrected+delta,age:s.age-delta,phase:mod(s.phase+delta,C)}].map(r=>({...r,secondHold:r.age>=221&&r.age<258}));
 const sum=(a,n)=>n*(2*a-(n-1))/2;
 const printed=19*D+209,jupiter=[171,176].map(a=>({initialRate:a,sum114:sum(a,114),printed,discrepancy:sum(a,114)-printed,phaseIfDailyRateUsed:mod(j.phase+(sum(a,114)-printed)/D,C)}));
 const mercury=[609,690].map(a=>({excess:a,tenDay:10*(D+a),printed:19*D+6,residual:10*(D+a)-(19*D+6)}));
 const saturnBoundary=[6002,62].map(a=>({reading:a,atBailu:a,deltaFromPriorNineDays:a-9*D,atShuangjiangApprox:a-133*3*q}));
 const checks={saturnStateInvariant:saturn.every(r=>r.secondHold),saturnDelta:Math.abs(delta+5940/676)<1e-12,jupiter171Closes:jupiter[0].discrepancy===0,jupiter176Fails:jupiter[1].discrepancy===570,mercury609Closes:mercury[0].residual===0,mercury690Fails:mercury[1].residual===810,priorNineDayClose:Math.abs(saturnBoundary[0].deltaFromPriorNineDays)<Math.abs(saturnBoundary[1].deltaFromPriorNineDays)};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {scope:"localized source-variant sensitivity; GZ1184 fixed event outputs reused; no new sky calculation; seasonal continuity is a conditional diagnostic, not proof of a reading",saturn,jupiter,mercury,saturnBoundary,checks};
}
console.log(JSON.stringify(audit(JSON.parse(readFileSync(process.argv[2]||"原始证据/GZ1184_戊寅657同日五星伏留初见与交食依赖复装实际输出_chatgpt.json",'utf8'))),null,2));
