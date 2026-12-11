function run(){
const mod=(x,n)=>(x%n+n)%n,C=["土","木","火","日","金","水","月"],host="火",bounds=[["火",7],["金",4],["水",8],["木",5],["土",6]];
function evalAt(min){let end=0;let b=bounds.find(([s,n])=>(end+=60*n)>min)[0];let m=C[mod(C.indexOf(host)+Math.floor(min/60),7)];return {min,degree:Math.floor(min/60),minute:min%60,H:host,B:b,D:m,distinct:new Set([host,b,m]).size}}
const a=evalAt(580),b=evalAt(1352),c=evalAt(640),d=evalAt(1000);
const china=[{t:2,H:"甲木",selector:"艮土"},{t:7,H:"甲木",selector:"丙火"},{t:12,H:"甲木",selector:"甲木"}].map(x=>({...x,hostGuestSame:x.H===x.selector}));
const checks={sourceNode:a.H==="火"&&a.B==="金"&&a.D==="金",sourceMars:b.H==="火"&&b.B==="木"&&b.D==="日",sameChartDistinctBounds:a.B!==b.B,sameChartDistinctDegrees:a.D!==b.D,oneRulerFails:b.distinct===3,BDoesNotDetermineD:a.B===c.B&&a.D!==c.D,DDoesNotDetermineB:a.D===d.D&&a.B!==d.B,degreeCycle:d.min-a.min===420,hostStable:[a,b,c,d].every(x=>x.H===host),chinaSelectorChanges:new Set(china.map(x=>x.selector)).size===3,chinaHostConstant:china.every(x=>x.H==="甲木")};
return {source:"GZ387 frozen Egyptian bounds, P.Berl.9825 table3 two original complete rows; 10°40′,16°40′ synthetic only",bounds,observed:{node:a,mars:b},counterfactual:{sameBound:c,sameDegreeLord:d},china:{scope:"《三命通会》首套5/5/20分日与醉醒子阳木主锚的条件并列，非同一作者规则或真实历日",rows:china},checks}}
const o=run();if(!Object.values(o.checks).every(Boolean))throw Error('check failed');console.log(JSON.stringify(o,null,2));
