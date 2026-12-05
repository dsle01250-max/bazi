import {readFileSync} from "node:fs";
function experiment(a,b,c){
 const z="子丑寅卯辰巳午未申酉戌亥",t="甲乙丙丁戊己庚辛壬癸",mod=(x,n)=>(x%n+n)%n,p=n=>t[mod(n,10)]+z[mod(n,12)],idx=x=>Array.from({length:60},(_,i)=>p(i)).indexOf(x),hist=v=>v.reduce((h,n)=>(h[n]=(h[n]||0)+1,h),{}),gcd=(a,b)=>b?gcd(b,a%b):a;
 let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++};
 // Received text; separate candidate-pentad and explicit starting-number annotation. Null means no numerical annotation in read passage.
 const anchors=[
 ["随","庚寅","己丑",28,null,"1181–1206"],["坎","癸未","壬午",36,null,"1232–1259"],["节","己丑","戊子",28,28,"1288–1312"],["屯","庚寅","己丑",36,null,"1345–1369"],["既济","辛卯","庚寅",28,null,"1400–1424"],["丰","癸巳","壬辰",28,28,"1523–1552"],["益","己酉","戊申",28,28,"2734–2759"],["颐","丙辰","乙卯",36,28,"2901–2932"],["蛊","乙卯","庚寅",28,28,"2950–2981"],["蒙","丁巳","丙辰",36,28,"3280–3305"],["归妹","己巳","戊辰",38,38,"3906–3934"]];
 const native=anchors.map(([name,start,end,count,annotation,lines])=>{let s=idx(start),e=idx(end),f=a.rows.find(r=>r.name===name);ck(s>=0&&e>=0&&!!f);return {name,start,end,s,e,inclusive:mod(e-s,60)+1,count,annotation,lines,correctedStart:f.accumStart,correctedCount:f.count,correctedStartMatches:f.accumStart===start,rawCountMatches:f.count===count,annotationMatches:annotation===null?null:f.count===annotation,expectedEnd:p(s-1)}});
 ck(native.filter(x=>x.inclusive===60).length===10);ck(native.find(x=>x.name==="蛊").inclusive===36);
 ck(native.filter(x=>x.count!==x.annotation&&x.annotation!==null).length===2);
 const sameAnchor=[];for(let i=0;i<native.length;i++)for(let j=i+1;j<native.length;j++){let x=native[i],y=native[j];if(x.start===y.start&&x.end===y.end&&x.count!==y.count)sameAnchor.push({names:[x.name,y.name],start:x.start,end:x.end,counts:[x.count,y.count]})}ck(sameAnchor.some(x=>x.names.join()==="随,屯"));
 const steps=[1,28,36,38].map(step=>{let period=60/gcd(step,60),orbit=Array.from({length:period},(_,i)=>mod(step*i,60));ck(new Set(orbit).size===period);return {step,period,branches:new Set(orbit.map(i=>i%12)).size,lines:new Set(orbit.map(i=>i%6)).size,orbit,cosets:gcd(step,60)}});
 const models=a.rows.map(r=>{let seed=idx(r.accumStart),w=r.count,period=60/gcd(w,60),orbit=Array.from({length:period},(_,i)=>mod(seed+w*i,60)),oneShift=mod(seed+w,60),threshold=Array.from({length:w},(_,i)=>mod(seed+i,60));ck(orbit.every(x=>x%4===seed%4));return {name:r.name,seed,w,orbit,period,orbitBranchCount:new Set(orbit.map(x=>x%12)).size,oneShift,threshold,offsetChangesParity:seed%2!==oneShift%2,soilOrbit:orbit.filter(x=>"丑辰未戌".includes(z[x%12])).length,soilThreshold:threshold.filter(x=>"丑辰未戌".includes(z[x%12])).length}});
 ck(models.every(x=>x.period<60&&x.offsetChangesParity===false));ck(models.every(x=>x.threshold.length===x.w));ck(steps[1].period===15&&steps[2].period===5&&steps[3].period===30);
 const allByWeight=Object.fromEntries([28,36].map(w=>[w,{rows:models.filter(x=>x.w===w).length,orbits:hist(models.filter(x=>x.w===w).map(x=>x.soilOrbit)),threshold:hist(models.filter(x=>x.w===w).map(x=>x.soilThreshold))}]));
 return {scope:"Explicit received text excerpts, frozen corrected GZ730 seed and candidate numbers. Hypothetical modulo step and one-time offset only, not recovered original forecasting algorithm; no historical civil dates.",checks,native,sameAnchor,steps,models,allByWeight,seedMatches:native.filter(x=>x.correctedStartMatches).length,countMatches:native.filter(x=>x.rawCountMatches).length,oldGZ731PairHist:b.pairHist,najiaKeys:Object.keys(c.raw)};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ730_京氏建候积算六位与世爻双坐标反证实际输出_chatgpt.json","原始证据/GZ731_建候张缩四象模四约束与九十筹残量反证实际输出_chatgpt.json","原始证据/GZ710_纳甲四十八实爻十二虚位与九十筹加权反证实际输出_chatgpt.json"].map(load)),null,2));
