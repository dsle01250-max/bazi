import fs from "node:fs";
function experiment(prior){
 const checks=[],ck=(n,b)=>{if(!b)throw Error(n);checks.push(n)},day=86400,mod=(n,m)=>(n%m+m)%m;
 const astro=[{name:"冬至",longitude:270,jd:2377390.5481788423,utSeconds:4163,day:0,eot:76.3219807458836},{name:"小寒",longitude:285,jd:2377405.2595400997,utSeconds:65624,day:14,eot:-351.62342878235904},{name:"大寒",longitude:300,jd:2377419.9899392123,utSeconds:42331,day:29,eot:-683.7440238164845}];
 const stem=[..."甲乙丙丁戊己庚辛壬癸"],branch=[..."子丑寅卯辰巳午未申酉戌亥"],yuan=d=>Math.floor(mod(d,15)/5);
 const clocks=astro.map(e=>({...e,clocks:[["UTC+8",28800],["116.4E LMT",27936],["116.4E LAT",27936+Math.round(e.eot)]].map(([name,offset])=>{let t=e.day*day+e.utSeconds+offset,d=Math.floor(t/day),sec=mod(t,day),h=mod(Math.floor((sec+3600)/7200),12);return {name,offset,t,d,sec,h,dayPillar:stem[mod(d,10)]+branch[mod(d,12)],hourPillar:stem[mod(2*d+h,10)]+branch[h],yuan:yuan(d)}})}));
 ck("old endpoints agree within one rounded second",Math.abs(clocks[0].clocks[0].t-prior.solar.start)<=1&&clocks[2].clocks[0].t===prior.solar.end);
 ck("modern longitude roots monotonic and 15 degrees",astro.every((e,i)=>i===0||e.jd>astro[i-1].jd&&e.longitude-astro[i-1].longitude===15));
 ck("clock labels dates all agree and winter hour differs",clocks.every(e=>new Set(e.clocks.map(r=>r.d)).size===1)&&clocks[0].clocks.map(r=>r.h).join()==="5,4,4");
 ck("EOT moves coordinates without shifting UT",clocks.every(e=>e.clocks.every(r=>r.t-r.offset===e.day*day+e.utSeconds)));
 const start=clocks[0].clocks[0].t,mid=clocks[1].clocks[0].t,end=clocks[2].clocks[0].t;
 function count(start,end){const out=[0,0,0];let t=start;while(t<end){let n=Math.min(end,(Math.floor(t/(5*day))+1)*5*day);out[yuan(Math.floor(t/day))]+=n-t;t=n}return out}
 const intervals=[[start,mid],[mid,end]].map(([s,e])=>({s,e,len:e-s,counts:count(s,e),loss:15*day-(e-s),deficit:count(s,e).map(v=>5*day-v)}));
 ck("each interval mass conserved",intervals.every(r=>r.counts.reduce((a,b)=>a+b,0)===r.len&&r.deficit.reduce((a,b)=>a+b,0)===r.loss));
 ck("two deficit vectors split previous result within one second",intervals.every(r=>r.deficit.every(v=>v>=0))&&prior.solar.loss.every((n,i)=>Math.abs(n-intervals.reduce((s,r)=>s+r.deficit[i],0))<=1));
 const fixedMean=365.2422*day/24;
 const boundModels=[{id:"定气",b:[start,mid,end]},{id:"十五日",b:[start,start+15*day,start+30*day]},{id:"同冬至锚等长平气",b:[start,start+fixedMean,start+2*fixedMean]},{id:"交节日午夜",b:[start,Math.floor(mid/day)*day,Math.floor(end/day)*day]},{id:"下一个五日符头",b:[start,Math.ceil(mid/(5*day))*5*day,Math.ceil(end/(5*day))*5*day]}].map(r=>({...r,delays:r.b.map((v,i)=>Math.round(v-[start,mid,end][i]))}));
 ck("15-day and mean are distinct and both late",boundModels[1].delays[1]>0&&boundModels[2].delays[1]>boundModels[1].delays[1]&&boundModels[2].delays[2]>boundModels[1].delays[2]);
 ck("next head at minor cold waits nearly five days",boundModels[4].b[1]===20*day&&boundModels[4].delays[1]===5*day-8024);
 const j=[[1,7,4],[2,8,5],[3,9,6]];
 const term=(t,b)=>t>=b[2]?2:t>=b[1]?1:0;
 const finish=Math.max(...boundModels.map(r=>r.b[2]))+1;
 const cuts=[start,finish,...boundModels.flatMap(r=>r.b.slice(1)),...Array.from({length:7},(_,i)=>(i+1)*5*day)].filter(v=>v>=start&&v<=finish).sort((a,b)=>a-b);
 const slices=cuts.slice(0,-1).filter((v,i)=>cuts[i+1]>v).map(v=>{let u=cuts.find(x=>x>v),y=yuan(Math.floor(v/day));return {s:v,e:u,y,terms:boundModels.map(r=>term(v,r.b)),ju:boundModels.map(r=>j[term(v,r.b)][y])}});
 const comparisons=boundModels.map((r,i)=>({id:r.id,termDifference:Math.round(slices.reduce((s,x)=>s+(x.terms[0]!==x.terms[i]?x.e-x.s:0),0)),juDifference:Math.round(slices.reduce((s,x)=>s+(x.ju[0]!==x.ju[i]?x.e-x.s:0),0))}));
 ck("adjacent winter term changes always change ju at same yuan in this window",comparisons.every(r=>r.termDifference===r.juDifference));
 ck("all comparisons equal nonoverlapping boundary displacement sum",comparisons.every((r,i)=>r.juDifference===Math.abs(boundModels[i].delays[1])+Math.abs(boundModels[i].delays[2])));
 return {scope:"Modern Moshier Swiss Ephemeris 2.10.03, apparent geocentric tropical longitude; UT roots computed in Python, rounded seconds used for downstream comparison. 116.4E illustrative only. LAT equation of time is model output, not Qing actual calendar. 365.2422/24 equal interval is a same-anchor counterfactual, not historical Pingqi reconstruction. Fixed-day/next-five-day rules are explicit conditional alternatives, not identification with all historical intercalation systems. Compare after fixed common winter solstice anchor only.",checks,clocks,intervals,boundModels,comparisons,slices};
}
const a=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ803_节气符头双门控与折补周期及嘉庆甲子冬至时界实际输出_chatgpt.json","utf8"));
console.log(JSON.stringify(experiment(a),null,2));
