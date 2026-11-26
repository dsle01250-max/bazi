function gz09(){
 const mod=(x,m)=>((x%m)+m)%m, E=["木","火","土","金","水"], A=["火","孛","木","金","土","月","水","炁","计","罗"], C=["土","木","火","日","金","水","月"], target=["土","金","水","木","火"], weekdays=["土","日","月","火","水","木","金"];
 const range=n=>Array.from({length:n},(_,i)=>i);
 const hour=(y,b)=>mod(2*y+b,10), month=(y,b)=>hour(y,b+(b<2?12:0));
 const f=y=>E[mod(y+2,5)], cls=x=>E[Math.floor(x/2)];
 let same=0, mismatches=[], rows=[];
 for(let y of range(10))for(let b of range(12)){if(hour(y,b)===month(y,b))same++;else mismatches.push([y,b]);}
 for(let y of range(5)){let pair=[A[y],A[y+5]], classical=pair.filter(s=>E.includes(s));rows.push({y,target:f(y),monthChen:month(y,4),hourChen:hour(y,4),A_pair:pair,classical,match:pair.includes(f(y)),physicalMatch:pair.some(s=>({"罗":"火","孛":"水","炁":"木","计":"土","月":"金"}[s]??s)===f(y))});}
 let candidates=range(12).filter(b=>range(10).every(y=>cls(hour(y,b))===f(y)));
 let monthCandidates=range(12).filter(b=>range(10).every(y=>cls(month(y,b))===f(y)));
 let daySeq=range(7).map(d=>C[(24*d)%7]);
 let dayStemMap=Array.from({length:60},()=>new Set()), hourMap=Array.from({length:60*12*2},()=>new Set()), pairs=Array.from({length:60*12},()=>new Set());
 for(let d=0;d<420;d++){dayStemMap[d%60].add(daySeq[d%7]);for(let b=0;b<12;b++)for(let k=0;k<2;k++){let h=2*b+k,star=C[(24*d+h)%7];hourMap[(d%60*12+b)*2+k].add(star);pairs[d%60*12+b].add(star)}}
 const lunar=[6,3,0,7,2,1], lunarPairs=range(3).map(i=>({pair:[lunar[i],lunar[i+3]],sameElement:cls(lunar[i])===cls(lunar[i+3]),fiveCombine:mod(lunar[i]-lunar[i+3],10)===5,stars:[A[lunar[i]],A[lunar[i+3]]]}));
 // nominal equal phase, day 30 is conjunction; no visibility prediction.
 const lunarGeometry=[3,8,15,16,23,30].map((d,i)=>({day:d,stem:lunar[i],elongation:mod(d*12,360),hourAngle:mod((i<3?90:-90)-d*12+180,360)-180}));
 let training=[], full=[];
 for(let a of [1,2,3,4])for(let b of range(5)){let pred=range(5).map(y=>E[mod(a*y+b,5)]);let train=pred.slice(0,3).filter((x,i)=>x===target[i]).length, test=pred.slice(3).filter((x,i)=>x===target[i+3]).length; if(train===3)training.push({a,b,holdout:test});full.push({a,b,matches:train+test});}
 return {rows,tenStemFiveCombineMatches:range(10).filter(y=>f(y)===target[y%5]).length,sameMonthHour:same,mismatchBranches:[...new Set(mismatches.map(x=>x[1]))],candidates,monthCandidates,A_literal_matches:rows.filter(r=>r.match).length,A_physical_conditional_matches:rows.filter(r=>r.physicalMatch).length,lunarPairs,lunarGeometry,kanLi:[{stem:4,source:"月",A:A[4]},{stem:5,source:"日",A:A[5]}],planetaryWeek:daySeq,weekdayMatches:daySeq.filter((s,i)=>s===weekdays[i]).length,dayStateCounts:[...new Set(dayStemMap.map(s=>s.size))],hourStateCounts:[...new Set(hourMap.map(s=>s.size))],pairStateCounts:[...new Set(pairs.map(s=>s.size))],distinctRulersPerAlignedDoubleHour:range(168).filter(h=>C[h%7]!==C[(h+1)%7]).length,training,fullBest:Math.max(...full.map(x=>x.matches)),periodDays:420};
}
console.log(JSON.stringify(gz09(),null,2));
