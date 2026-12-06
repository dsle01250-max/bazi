import {readFileSync} from 'node:fs';
function run(a,b){
 const mod=(n,m)=>((n%m)+m)%m, day=s=>Date.parse(s+"T00:00:00Z")/86400000, check=[], assert=(name,ok)=>{if(!ok)throw Error(name);check.push(name)};
 const dates=[["1838-05-21","4/28","己巳","conditionalOutside"],["1838-07-20","5/29","己巳","historicalStart"],["1838-07-23","6/3","壬申","historicalPeriodReport"],["1838-07-24","6/4","癸酉","historicalPeriodReport"],["1838-07-25","6/5","甲戌","historicalPeriodReport"],["1838-07-26","6/6","乙亥","historicalPeriodReport"],["1838-09-18","7/30","己巳","conditionalOutside"]];
 const rows=dates.map(([date,lunar,pillar,role])=>{const jdn=day(date)+2440588,d=mod(jdn+49,60),x=a.out.find(x=>x.i===d),g=b.grid.find(g=>g.d===d);return {date,lunar,pillar,role,jdn,d,n:x.n,element:x.computed,target:x.target,grid:[g.t,g.r,g.c,g.p],fine:g.fine,relativeDays:day(date)-day("1838-07-20"),derivedPillar:x.pillar,derivedElement:g.e}});
 assert("all transcribed pillars equal JDN and frozen GZ754",rows.every(x=>x.pillar===x.derivedPillar));
 assert("GZ757 grid readout matches GZ754",rows.every(x=>x.element===x.derivedElement));
 assert("published conversion JDN",rows[1].jdn===2392576);
 const historical=rows.filter(x=>x.role.startsWith("historical"));
 assert("historical start not nayin soil",historical[0].element!=="土");
 assert("historical period report has no nayin soil dates",historical.every(x=>x.element!=="土"));
 const aliases=rows.filter(x=>x.pillar==="己巳");
 assert("same full relative coordinates at -60/0/+60",aliases.map(x=>x.relativeDays).join()==="-60,0,60"&&new Set(aliases.map(x=>JSON.stringify([x.d,x.n,x.target,x.grid,x.fine]))).size===1);
 const candidateWindows=[["1838-01-14","1838-02-10"],["1838-04-14","1838-05-10"],["1838-07-14","1838-08-12"],["1838-10-14","1838-11-12"]];
 const broad=aliases.map(x=>({date:x.date,inBroadSeasonWindow:candidateWindows.some(([s,e])=>x.date>=s&&x.date<e)}));
 assert("periodic-label collision under explicitly conditional broad seasonal windows",broad.map(x=>x.inBroadSeasonWindow).join()==="false,true,false");
 const vals=[1,3,5,7,9];let compatible=0;for(let mask=0;mask<32;mask++){if(aliases.every((x,i)=>Boolean(mask&(1<<vals.indexOf(x.n)))===broad[i].inBroadSeasonWindow))compatible++}
 assert("zero static coarse Boolean classifiers for conditional aliases",compatible===0);
 return {scope:"Historical start (Kaga diary anthology electronic text); period report (Handa town history printed p1064, screenshot); negative aliases only conditional broad seasonal envelopes, not verified historical calendar negatives. Gregorian date labels are civil days, not times; JDN integer convention. Windows are deliberately generous illustrative bounds, not reconstructed Kansei calendar.",checks:check,rows,historicalCoarse:[...new Set(historical.map(x=>x.n))],historicalNayinSoil:historical.filter(x=>x.element==="土").length,aliases:aliases.map(x=>x.date),candidateWindows,broad,compatibleCoarseClassifiers:compatible};
}
const a=JSON.parse(readFileSync(new URL("../原始证据/GZ754_翼玄隔八纳音与十二土锚顺数停止原术复原实际输出_chatgpt.json",import.meta.url),'utf8'));
const b=JSON.parse(readFileSync(new URL("../原始证据/GZ757_翼玄顺布矩阵隔八进位与秦乙丑列独立释文实际输出_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(run(a,b),null,2));
