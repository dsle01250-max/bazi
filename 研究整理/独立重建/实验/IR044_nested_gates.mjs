// IR044: source example addresses and conditional clock comparison.
// Dates transcribed from HKO 1987 PDF page 1; midnight civil-day boundaries, not true conjunctions.
const dates=['1987-05-27','1987-06-26','1987-07-26','1987-08-24','1987-09-23','1987-10-23'];
const names=[5,6,6,7,8,9], branch='子丑寅卯辰巳午未申酉戌亥', mod=(x,n)=>(x%n+n)%n, a=10;
const offset=dates.map(d=>(Date.parse(d)-Date.parse(dates[0]))/86400000);
const labels=names.map(m=>m-5);
const address=j=>branch[mod(a-j,12)];
const days=Array.from({length:offset.at(-1)},(_,d)=>{
 const i=offset.findLastIndex(x=>x<=d);
 return {day:d,monthLabel:labels[i],ordinal:i,clock28:Math.floor(d/28),clock30:Math.floor(d/30)};
});
const diff=(k,l)=>days.filter(x=>x[k]!==x[l]).length;
const gate=(obs,h)=>{let residual=obs.map((x,i)=>x-(i+1)*h),lo=Math.min(...residual),hi=Math.max(...residual);return {h,observed:obs,residual,minimaxShift:(hi+lo)/2,minimaxError:(hi-lo)/2};};
const ordGates=offset.slice(1,5),labelGates=offset.filter((x,i)=>i>0&&labels[i]!==labels[i-1]);
const rows=offset.map((d,i)=>({date:dates[i],day:d,label:names[i],leap:i===2,labelAddress:address(labels[i]),ordinalAddress:address(i),clock28Address:address(Math.floor(d/28)),clock30Address:address(Math.floor(d/30))}));
const weights=[4,5,3,3,15], roles=['Asc','Jupiter','Moon','Mars','Sun'],ends=weights.map((_,i)=>weights.slice(0,i+1).reduce((x,y)=>x+y,0));
const bounds=Array.from({length:12},(_,i)=>(i+1)*2.5);
const events=ends.slice(0,-1).map((x,i)=>({arc:x,nominalDay:12*x,from:roles[i],to:roles[i+1],onEqualMonthBoundary:bounds.includes(x),month:Math.floor(x/2.5)+1,absoluteLongitude:200+x}));
const months=bounds.map((b,i)=>({month:i+1,arc:[b-2.5,b],roles:roles.filter((_,j)=>Math.max(b-2.5,j?ends[j-1]:0)<Math.min(b,ends[j]))}));
const mismatches={labelVsOrdinal:diff('monthLabel','ordinal'),ordinalVs28:diff('ordinal','clock28'),ordinalVs30:diff('ordinal','clock30'),labelVs28:diff('monthLabel','clock28'),labelVs30:diff('monthLabel','clock30')};
const checks={sourceDates:offset.join()==='0,30,60,89,119,149',labelRepeat:rows[1].labelAddress===rows[2].labelAddress,ordinalAdvance:rows[1].ordinalAddress!==rows[2].ordinalAddress,ordinaryBeforeLeap:days.slice(0,60).every(x=>x.monthLabel===x.ordinal),postLeap:days.slice(60).every(x=>x.ordinal===x.monthLabel+1),greek28Daily:28/(7/3)===12,greek30Daily:30/2.5===12,greekCycles:28*12===336&&30*12===360,ordinal28Shift:gate(ordGates,28).minimaxError===2.5,ordinal30Shift:gate(ordGates,30).minimaxError===0.5,labelLongGap:labelGates[1]-labelGates[0]===59,arabicCloses:ends.at(-1)===30,arabicPrefix:ends[3]===15,arabicIntersection:events.filter(x=>x.onEqualMonthBoundary).length===1,arabicMixed:months.filter(x=>x.roles.length>1).map(x=>x.month).join()==='2,4,5'};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
console.log(JSON.stringify({dates,offset,rows,mismatches,gates:[gate(ordGates,28),gate(ordGates,30),gate(labelGates,28),gate(labelGates,30)],greek:{monthlyDays:[28,30],dailyDays:[7/3,2.5],twelveMonths:[336,360],conditionalYear365Remainder:[29,5]},arabic:{weights,roles,ends,events,months,sourceStartLongitude:200,endpointLongitude:230,editorClaimEndpointLongitude:215},checks},null,2));
