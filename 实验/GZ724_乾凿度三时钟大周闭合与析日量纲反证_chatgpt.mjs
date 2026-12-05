import {readFileSync} from "node:fs";
function experiment(a,b,c){
 let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
 const xi=11520,years=32,months=384,dayNum=1461,dayDen=4,monNum=235,monDen=19;
 const periods={year:years,month:monDen*months/gcd(monNum,months),day:dayDen*xi/gcd(dayNum,dayDen*xi)};
 const grand=lcm(lcm(periods.year,periods.month),periods.day);ck(grand===291840);
 const age=grand,days=age*dayNum/dayDen,lunar=age*monNum/monDen,regular=age*12;
 const cycles={year:age/years,month:lunar/months,regularMonth:regular/months,day:days/xi};ck(cycles.year===9120&&cycles.month===9400&&cycles.day===9253);ck(lunar-regular===107520);ck(days===106594560);
 const sourceDay=106594568,variants=[sourceDay,days].map(n=>({n,quotient:Math.floor(n/xi),remainder:n%xi,delta:n-days}));ck(variants[0].remainder===8);
 const yearBlocks=[76,1520,4864,291840].map(y=>({years:y,days:y*dayNum/dayDen,months:y*monNum/monDen}));ck(yearBlocks[0].days===27759&&yearBlocks[1].days===555180&&yearBlocks[2].days===1776576);
 const total={yang:192*9*4,yin:192*6*4};ck(total.yang+total.yin===xi);
 const perYear=Array.from({length:13},(_,n)=>({yangLines:n,yinLines:12-n,xi:4*(9*n+6*(12-n))}));ck(perYear[6].xi===360);ck(perYear[0].xi===288&&perYear[12].xi===432);
 const short={years:32,xi:xi,physicalDays:32*dayNum/dayDen,drift:32*dayNum/dayDen-xi};ck(short.drift===168);
 const nominal=[{label:"年",units:360},{label:"季",units:90},{label:"非土",units:72},{label:"土",units:18},{label:"阴/阳候选",units:36},{label:"九筹",units:9}].map(x=>({...x,scaledTicks:x.units*487,den:480,scaledDays:x.units*487/480}));ck(nominal[3].scaledDays===18.2625);
 const phases=[];for(let p=0;p<480;p++){let win=[];for(let q=0;q<4;q++){let lo=90*q+72,hi=90*(q+1);let start=Math.floor((lo*487+p)/480),end=Math.floor((hi*487+p)/480);win.push({start,end,length:end-start});}phases.push({p,win,soil:win.reduce((s,x)=>s+x.length,0)});}
 const histogram=v=>v.reduce((h,x)=>(h[x]=(h[x]||0)+1,h),{});const phaseHist=histogram(phases.map(x=>x.soil)),seasonHist=histogram(phases.flatMap(x=>x.win.map(y=>y.length)));ck(phases.every(x=>x.win.every(y=>y.length===18||y.length===19)));ck(phases.reduce((s,x)=>s+x.soil,0)===480*73.05);
 const clock=[];for(let y=0;y<=32;y++)clock.push({year:y,nominalXi:y*360,physicalQuarterDays:y*1461,phaseQuarterDays:y*21,physicalDayClockRemainder:(y*1461)%(4*xi)});
 return {scope:"Exact arithmetic of received text, not historical dating or a newly recovered day allocation. Uniform 487/480 normalization is explicitly a competing hypothesis, not a native formula.",checks,periods,grand,days,lunar,regular,cycles,variants,yearBlocks,total,perYear,short,nominal,phaseHist,seasonHist,phases,clock,prior:{GZ723:a.budgets,GZ716Months:b.months.map(x=>({name:x.name,length:x.length})),GZ627Keys:Object.keys(c)}};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ723_三宫十五与太一数序双轮驻留反证实际输出_chatgpt.json","原始证据/GZ716_郎顗具名历日四分术与双卦民日读出实际输出_chatgpt.json","原始证据/GZ627_宣明没日有效计数与九日格实际输出_chatgpt.json"].map(load)),null,2));
