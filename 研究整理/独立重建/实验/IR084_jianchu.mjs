// IR084: run from IR tree with Node; frozen IR083 data, no calendar recomputation.
import fs from 'node:fs';
const data=JSON.parse(fs.readFileSync(new URL('../原始结果/IR083_absolute_crossyear.json',import.meta.url),'utf8'));
const result=(()=>{
const D=10000,Y=3652436,M=295306,Q0=117660,R0=144676,mod=(a,b)=>(a%b+b)%b;
const names="建除满平定执破危成收开闭",branches="子丑寅卯辰巳午未申酉戌亥";
const labels="收平成除破闭执开平成满危建执闭定收满成除破闭执开平",marked=[633,638,642,646,650,654];
const Q=n=>Q0+n*Y,day=n=>Math.floor(Q(n)/D),B=n=>Q(n)+152185-mod(R0+n*108764,M),lun=n=>(B(n+1)-B(n))/M,mod12=n=>mod(n,12);
const table=Array.from(labels,(label,n)=>({year:633+n,label,firstDay:day(n),delta:day(n+1)-day(n),solarLeap:day(n+1)-day(n)===366,marked:marked.includes(633+n),lunarMonths:lun(n),direct:names[mod12(day(n)-2)]}));
let v=names.indexOf(labels[0]),bad=v;
for(let n=0;n<table.length;n++){let r=table[n];r.recur=names[v];r.lunarRecur=names[bad];v=mod12(v+5+Number(r.marked));bad=mod12(bad+5+Number(lun(n)===13));}
const rows=[],byYear=[],boundaries=[];let z=names.indexOf(labels[0]),free=z;
for(let n=0;n<25;n++){let start=day(n),end=day(n+1),bounds=Array.from({length:12},(_,i)=>Math.floor((Q(n)+Math.round(i*Y/12))/D)),mismatch=0,freeMismatch=0,repeat=0;
 for(let d=start;d<end;d++){let m=bounds.findLastIndex(b=>b<=d);if(m<0)throw Error('month');let prior=z;if(d>day(0)){z=mod12(z+(bounds.includes(d)?0:1));free=mod12(free+1);}let direct=mod12(d-(m+2));if(z!==direct)mismatch++;if(free!==direct)freeMismatch++;if(bounds.includes(d)&&d>day(0)){repeat++;boundaries.push({d,year:n+633,month:m+1,prior:names[prior],state:names[z]});}if(d===start&&names[z]!==labels[n])throw Error('anchor');rows.push({d,year:n+633,month:m+1,branch:branches[mod12(d)],monthBranch:branches[mod12(m+2)],state:names[z],free:names[free]});}
 byYear.push({year:633+n,days:end-start,mismatch,freeMismatch,repeat});}
const j=(y,m,d)=>{let a=Math.floor((14-m)/12),z=y+4800-a,x=m+12*a-3;return d+Math.floor((153*x+2)/5)+365*z+Math.floor(z/4)-32083};
const dayMap=new Map(rows.map(r=>[data.epoch+r.d,r]));
const track=(mode)=>data.rows.map(r=>{let year=data.yearly.find(y=>y.year===r.year),leap=(mode==='annual'?year.annualOneTermCandidates:year.continuousOneTermCandidates)[0]??Infinity;return {start:j(...r[mode]),year:r.year,idx:r.index,month:r.index-(r.index>=leap?1:0),leap:r.index===leap};});
const a=track('annual'),c=track('continuous');let comparisons=[],monthMismatch=0,disagreement=0,leapMismatch=0,leapDays=0;
for(let d=a[0].start;d<Math.min(a.at(-1).start,c.at(-1).start);d++){let s=dayMap.get(d),u=a.findLast(x=>x.start<=d),w=c.findLast(x=>x.start<=d);if(!s||!u||!w)throw Error('coverage');let p=names[mod12(d-data.epoch-(u.month+1))],q=names[mod12(d-data.epoch-(w.month+1))];if(s.state!==p)monthMismatch++;if(p!==q)disagreement++;if(u.leap){leapDays++;if(s.state!==p)leapMismatch++;}if(p!==q)comparisons.push({jdn:d,solar:s.state,solarMonth:s.month,annualLunarMonth:u.month,continuousLunarMonth:w.month,annualLunarState:p,continuousLunarState:q});}
const summary={direct:table.filter(r=>r.direct===r.label).length,recur:table.filter(r=>r.recur===r.label).length,lunarRecur:table.filter(r=>r.lunarRecur===r.label).length,solarK:table.filter(r=>r.solarLeap===r.marked).length,lunarK:table.filter(r=>(r.lunarMonths===13)===r.marked).length,solarLeapYears:table.filter(r=>r.solarLeap).map(r=>r.year),lunarLeapYears:table.filter(r=>r.lunarMonths===13).map(r=>r.year),days:rows.length,dailyMismatch:byYear.reduce((s,r)=>s+r.mismatch,0),freeMismatch:byYear.reduce((s,r)=>s+r.freeMismatch,0),repeat:boundaries.length,lunarDays:a.at(-1).start-a[0].start,lunarMonthMismatch:monthMismatch,lunarTrackDifferences:disagreement,leapDays,leapMismatch};
if(summary.direct!==25||summary.recur!==25||summary.solarK!==25||summary.dailyMismatch!==0||summary.lunarTrackDifferences!==1)throw Error('invariants');
return {scope:'conditional inherited IR083 calendar; historical p186 table labels and marks transcribed; day-level algebraic equivalence not independent almanac validation',previousBlob:'757bbccccb01d5777a2cf4973a1dbc12bf6423e0',table,summary,byYear,comparisons,boundaries};

})();
console.log(JSON.stringify(result,null,2));
