// GZ446: exact integer mean conjunction, local table interpolation proxy; NOT a full historical true-conjunction engine.
function run(){
 const mod=(x,n)=>(x%n+n)%n,S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",name=j=>S[mod(j,10)]+B[mod(j,12)],jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083},gz=j=>mod(j+49,60),day=(v,D,base)=>({index:mod(Math.floor(v/D)+base,60),name:name(Math.floor(v/D)+base),r:mod(v,D),hour:mod(v,D)*24/D});
 const cal=[{name:"纪元",ref:1106,n:28613466,D:7290,Y:2662626,P:215278,base:15,T:2008730990},{name:"开禧",ref:1207,n:7848183,D:16900,Y:6172608,P:499067,base:0,T:4656725396}];
 const defs=[[cal[0],1135,1134,[[0,11,18],[1,12,17]]],[cal[1],1211,1210,[[0,11,18],[1,12,18],[2,1,17]]]];
 let r=[];for(const [c,y,wy,ds] of defs){let n=c.n+y-c.ref,Q=n*c.Y,z=Q-Q%c.P,q=day(Q,c.D,c.base),near=jdn(wy,12,15),j=near+mod(q.index-gz(near)+30,60)-30;
 if(!Number.isSafeInteger(Q)||!Number.isSafeInteger(z))throw Error("integer range");
 const months=ds.map(([i,m,d])=>{let p=z+i*c.P,v=day(p,c.D,c.base),rel=j+Math.floor(p/c.D)-Math.floor(Q/c.D),target=jdn(m===1?wy+1:wy,m,d),u=mod(p-Q,c.Y)/c.D,tr=Number(BigInt(p)*10000n%BigInt(c.T))/10000/c.D,seg=Math.floor(u/(c.Y/c.D/24)),f=u/(c.Y/c.D/24)-seg;
 let solar=null,lunar=null;
 if(c.name==="纪元"){let a=[0,385,708,965,1153,1269,1309,1269,1153,965,708,385,0,-385,-708,-965,-1153,-1269,-1309,-1269,-1153,-965,-708,-385,0];solar=a[seg]+f*(a[seg+1]-a[seg]);if(i===0)lunar=-2939-60*(tr-6)/(6478/7290);if(i===1)lunar=-2906+229*(tr-8);}
 if(c.name==="开禧"&&i===2){solar=1693+f*(2265-1693);lunar=6902-303*(tr-21);}
 let corrected=null;if(solar!==null&&lunar!==null){let x=v.r+solar+lunar,k=Math.floor(x/c.D),rem=mod(x,c.D),advance=rem>=c.D*.75?1:0;corrected={solar,lunar,unnormalized:x,carry:k,remainder:rem,hour:rem*24/c.D,normalized10000:rem*10000/c.D,margin:rem-c.D*.75,jdn:rel+k,day:name(v.index+k),advance,calendarJDN:rel+k+advance,calendarDay:name(v.index+k+advance),match:rel+k+advance===target};}
 return {i,m,d,...v,jdn:rel,target,meanDayDifference:rel-target,inQi:u,turn:tr,seg,f,corrected}});
 r.push({cal:c.name,y,wy,n,D:c.D,Y:c.Y,P:c.P,yearDays:c.Y/c.D,monthDays:c.P/c.D,q,winterJDN:j,run:Q%c.P,months});
 }
 const n=28613495,cy=213018017,sui=7937,rev=mod(n*sui,cy),offset=(cy-rev)/5832/100;const w=mod(50.5+offset,cy/5832/100);
 const report={raw:[7680,7180],threshold:7500,D:7290,normalizedCandidate:[7680,7180].map(x=>x*7290/10000),normalizedHours:[7680,7180].map(x=>x*24/10000),officialThreshold:7290*.75};
 const a=r[0].months[0].corrected,b=r[0].months[1].corrected,c=r[1].months[2].corrected;
 const result={r,report,winterRA:{n,rev,offset,cycle:cy/5832/100,fromDou:w},diagnostics:{threeDateMatches:[a,b,c].filter(x=>x.match).length,decemberNearThresholdMinutes:b.margin*1440/7290,decemberReportCandidateDifferenceMinutes:(report.normalizedCandidate[0]-b.remainder)*1440/7290,modernDifferenceMinutes:[(a.hour-3.652271)*60,(b.hour-18.49349)*60,(c.hour-24+1.358349)*60],winterBeforeFirstMidnightDays:r[0].winterJDN-r[0].months[0].target+r[0].q.hour/24}};
 if(result.diagnostics.threeDateMatches!==3||a.advance!==0||b.carry!==-1||b.advance!==0||c.advance!==1||Math.abs(w-2.311225994512995)>1e-8)throw Error("regression");
 return result;
}
console.log(JSON.stringify(run(),null,2));
