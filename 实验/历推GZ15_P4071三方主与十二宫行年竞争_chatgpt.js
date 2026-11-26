function gz15(){
const mod=(x,n)=>(x%n+n)%n,range=n=>Array.from({length:n},(_,i)=>i),B="子丑寅卯辰巳午未申酉戌亥", Z=["白羊","金牛","双子","巨蟹","狮子","处女","天秤","天蝎","射手","摩羯","水瓶","双鱼"],A=["火","孛","木","金","土","月","水","炁","计","罗"],roles=["禄","暗","福","耗","荫","贵","刑","印","囚","权"],J=["罗","土","水","金","日","火","计","月","木"];
const C=[["土水木","水土木"],["金月火","月金火"],["日木土","木日土"],["金火月","火金月"]],D=[["日木土","木日土"],["金月火","月金火"],["土水木","水土木"],["金火月","火金月"]];
const trip=(b,night=0)=>C[mod(b,4)][night],z=b=>mod(10-b,12),b=s=>mod(10-s,12),obs="金火月";
let comparisons=range(12).flatMap(i=>range(2).map(n=>({branch:B[i],sign:Z[z(i)],night:n,chinese:trip(i,n),dorotheus:D[z(i)%4][n]})));
let inputs=[["年支",2],["月支",10],["日支",5],["时支",8],["命宫房",3],["原载太阳天秤",4],["原载太阴处女",5],["真实月摩羯",1],["条件上升水瓶",0],["条件上升双鱼",11],["条件上升白羊",10]];
let branches=inputs.map(([name,i])=>({name,branch:B[i],day:trip(i),night:trip(i,1),matchesDay:trip(i)===obs}));
let ancient=[[42,0],[43,1],[44,2],[45,3],[46,4],[47,5]];
let prof=ancient.map(([a,sign])=>({age:a,obs:Z[sign],forward:Z[mod(7+a-1,12)],back:Z[mod(7-a+1,12)],year0:Z[mod(7+a,12)],ruler:J[mod(a-1,9)]}));
let states=new Set(),pToJ=new Map();for(let a=1;a<=36;a++){let s=mod(7+a-1,12),j=J[mod(a-1,9)];states.add(s+":"+j);if(!pToJ.has(s))pToJ.set(s,new Set());pToJ.get(s).add(j)}
let stems=[["年干庚",6],["月干丙",2],["日干己",5],["时干壬（五鼠遁）",8]].map(([label,i])=>({label,star:A[i]}));
return {comparisons:comparisons.length,triplicityExact:comparisons.filter(x=>x.chinese===x.dorotheus).length,orderedStates:new Set(comparisons.map(x=>x.chinese)).size,unorderedStates:new Set(comparisons.map(x=>x.chinese.split("").sort().join(""))).size,branches,matchingDayBranch:range(12).filter(i=>trip(i)===obs).map(i=>B[i]),stems,stemIntersection:stems.filter(x=>obs.includes(x.star)).length,yearGengRole:obs.split("").map(s=>({s,r:roles[mod(A.indexOf(s)-6,10)]})),profections:prof,forward:prof.filter(x=>x.obs===x.forward).length,back:prof.filter(x=>x.obs===x.back).length,zeroBased:prof.filter(x=>x.obs===x.year0).length,combinedStates:states.size,ageStarsPerPalace:[...new Set([...pToJ.values()].map(x=>x.size))],possibleStarts:[...range(12)].filter(s=>ancient.every(([a,v])=>mod(s+a-1,12)===v)).map(s=>Z[s]),note:"934 etc not tested; ages 42–47 from Ge 2025 transcription; no modern physical rerun"};
}
console.log(JSON.stringify(gz15(),null,2));
