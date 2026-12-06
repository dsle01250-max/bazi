import fs from "node:fs";
function experiment(prior){
 const checks=[],ck=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(n,m)=>(n%m+m)%m,R=Math.PI/180,D=86400;
 const c={epochYear:1723,targetYear:1797,year:365.24233442,qi:32.12254,sunRate:3548.3290897,perigeeYear:62.9975,perigeeDay:.17248,A:10000000,B:9998571.85,offset:169000,perigee0:8+7/60+32/3600+22/216000,eps:23+29/60,epsOld:23+29/60+30/3600};
 const jdn=(y,m,d)=>Date.UTC(y,m-1,d)/86400000+2440588;
 const epochJDN=jdn(1722,12,22),n=c.targetYear-c.epochYear,acc=n*c.year+c.qi,frac=mod(acc,1),offsetDays=Math.floor(acc)-Math.floor(c.qi),targetJDN=epochJDN+offsetDays;
 ck("epoch day is Bing Shen and next winter anchor is Jia Zi",mod(epochJDN+49,60)===32&&mod(targetJDN+49,60)===0&&targetJDN===2377391&&n===74);
 const w=c.sunRate/3600,p=c.perigee0+n*c.perigeeYear/3600,e=c.offset/c.A,b=c.B/c.A;
 ck("ellipse axes and eccentricity agree to printed precision",Math.abs(Math.sqrt(1-e*e)*c.A-c.B)<.01);
 ck("year and daily mean motion reciprocal to printed precision",Math.abs(c.year*c.sunRate-1296000)<.001);
 const diff=(x,y)=>mod(x-y+180,360)-180;
 function angles(m){let M=m*R;const boundary=2*Math.atan2(e*Math.sin(M),1-e*Math.cos(M))/R,shape=diff(Math.atan2(Math.sin(M)/b,Math.cos(M))/R,m);return {boundary,shape,C:boundary+shape}}
 function position(t){let L=(t-frac)*w,P=p+(t-1)*c.perigeeDay/3600,M=L-P;return {t,L,P,M,...angles(M),real:L+angles(M).C}}
 const dayRows=Array.from({length:33},(_,i)=>position(i-1));
 const max=Array.from({length:36000},(_,i)=>angles(i/100).C).reduce((a,b)=>Math.max(a,b),0);
 ck("maximum equation agrees with stated 1d56m13s within one arcsecond",Math.abs(max*3600-6973)<1);
 ck("signed equation symmetry and zero at apses",[0,30,89,90,120,180].every(m=>Math.abs(angles(m).C+angles(-m).C)<1e-10));
 function asc(goal,eps){let L=(goal+270)*R,ra=Math.atan2(Math.cos(eps*R)*Math.sin(L),Math.cos(L))/R;return diff(goal+270,ra)*240}
 const stem=[..."甲乙丙丁戊己庚辛壬癸"],branch=[..."子丑寅卯辰巳午未申酉戌亥"];
 function label(t){let total=Math.round(t*D),d=Math.floor(total/D),sec=mod(total,D),h=mod(Math.floor((sec+3600)/7200),12);return {total,d,sec,h,date:new Date((targetJDN-2440588+d)*D*1000).toISOString().slice(0,10),dayPillar:stem[mod(d,10)]+branch[mod(d,12)],hourPillar:stem[mod(2*d+h,10)]+branch[h]}}
 const rows=[0,15,30].map((goal,i)=>{const x=dayRows.find((r,j)=>r.real<=goal&&dayRows[j+1]?.real>=goal),y=position(x.t+1);let t=x.t+(goal-x.real)/(y.real-x.real),lo=x.t,hi=y.t;for(let j=0;j<55;j++){let mid=(lo+hi)/2;if(position(mid).real<goal)lo=mid;else hi=mid}let root=(lo+hi)/2;let eq=-x.C*240,as=asc(goal,c.eps),oldAs=asc(goal,c.epsOld),use=t+(eq+as)/D,useOld=t+(eq+oldAs)/D,useRoot=root+(-position(root).C*240+as)/D;let modern=prior.clocks[i].clocks[2];return {name:prior.clocks[i].name,goal,x,y,mean:label(t),use:label(use),useOld:label(useOld),continuous:label(root),continuousUse:label(useRoot),eq,as,oldAs,rootResidual:position(root).real-goal,interpDeltaSec:(t-root)*D,modern,delta:label(use).total-modern.t,margin:label(use).sec-9*3600}});
 ck("native daily brackets and continuous roots valid",rows.every(r=>r.x.real<=r.goal&&r.y.real>=r.goal&&Math.abs(r.rootResidual)<1e-10));
 ck("native interpolation differs from continuous root less than five seconds",rows.every(r=>Math.abs(r.interpDeltaSec)<5));
 ck("native and modern illustrative LAT all same day and hour labels",rows.every(r=>r.use.dayPillar===r.modern.dayPillar&&r.use.hourPillar===r.modern.hourPillar));
 ck("winter historical use remains below 9 by less than 3 minutes",rows[0].margin<0&&rows[0].margin> -180);
 ck("native corrected times differ from modern under 10 minutes",rows.every(r=>Math.abs(r.delta)<600));
 const wrongYear=mod((n-1)*c.year+c.qi,60);
 ck("one-year epoch misassignment changes winter stem-day remainder",Math.floor(wrongYear)!==Math.floor(mod(acc,60)));
 return {scope:"Historical printed constants from Houbian vol4; lower book daily linear interpolation and same-day equation-of-center time correction, revised obliquity 23d29m per Houbian vol1, old 23d29m30s sensitivity. Full precision trigonometry instead of historical table rounding; physical epoch date selected from preceding civil winter by sexagenary day anchor, not a verified dated calendar folio. Modern GZ804 LAT illustrative 116.4E only; residual is diagnostic not independent observational error. Continuous root and use at root are diagnostics not original method. No historical almanac verification.",checks,c,epochJDN,targetJDN,n,acc,frac,offsetDays,yearRoot:(1-frac)*c.sunRate,perigeeYearRoot:p,wrongYear,max,dayRows,rows};
}
const a=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ804_嘉庆甲子冬至三定气与三时制及局界误差实际输出_chatgpt.json","utf8"));
console.log(JSON.stringify(experiment(a),null,2));
