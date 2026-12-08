function run(){
const check=(cond,label)=>{if(!cond)throw Error(label);checks.push(label)},checks=[];
const hours=5*12+3,scaleDays=hours*10,year=360,month=30;
const rows=[];for(let mask=0;mask<8192;mask++){
let lengths=Array.from({length:13},(_,i)=>(mask>>i)&1?29:30);
if(lengths.filter(x=>x===29).length!==6)continue;
let first12=lengths.slice(0,12).reduce((a,b)=>a+b,0),last=lengths[12],leap=lengths[4];
rows.push({mask,last,leap,first12,all: first12+last,sourceDateOffset:first12+6,exact360DayOfLast:361-first12,deleteLeapThenAdd6:first12+last-leap+6});
}
const counts=(key)=>rows.reduce((a,x)=>(a[x[key]]=(a[x[key]]||0)+1,a),{});
const cross=rows.reduce((a,x)=>(a[x.last+'/'+x.leap]=(a[x.last+'/'+x.leap]||0)+1,a),{});
check(hours===63&&scaleDays===630,'five days three double-hours =63 =630 nominal days');
check(Math.floor(scaleDays/year)===1&&(scaleDays%year)/month===9,'one nominal year nine months');
check(36*10===360&&35*10===350&&37*10===370,'zero and borrow differ by ten nominal days');
check(rows.length===1716,'all C(13,6) formal length vectors');
check(rows.every(x=>x.all===384),'13 months six short always 384');
check(rows.every(x=>x.first12===384-x.last),'calendar projection removes final month not leap month');
check(counts('sourceDateOffset')[360]===924&&counts('sourceDateOffset')[361]===792,'source December seven not invariant when last month short');
check(rows.every(x=>x.exact360DayOfLast===(x.last===30?7:6)),'exact 360 day endpoint day six or seven');
check(rows.filter(x=>x.deleteLeapThenAdd6===x.sourceDateOffset).length===792,'delete-leap numeric proxy agrees only equal lengths');
check(cross['29/29']===330&&cross['30/30']===462&&cross['29/30']===462&&cross['30/29']===462,'cross-table');
return {round:'GZ977',scope:'Synthetic 13 lunar-month vectors with six short months and leap-fourth at index 4; no astronomical realizability claim; first twelve physical months include leap, label December is final month; day-one zero offset.',checks,fold:{hours,scaleDays,nominalYear:year,nominalMonth:month,zeroBorrow:[350,360,370]},total:rows.length,counts:{last:counts('last'),sourceDateOffset:counts('sourceDateOffset'),exact360DayOfLast:counts('exact360DayOfLast'),deleteLeapThenAdd6:counts('deleteLeapThenAdd6')},cross,examples:[rows.find(x=>x.last===29&&x.leap===30),rows.find(x=>x.last===30&&x.leap===29)],rows};
}
console.log(JSON.stringify(run(),null,2));
