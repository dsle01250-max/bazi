// GZ910 V8 actual; frozen GZ909 case; independent Node not run.
function run(old){
 const B=[..."子丑寅卯辰巳午未申酉戌亥"],E=[..."木火土金水"],core=[..."水土木木土火火土金金土水"],G=["天乙","螣蛇","朱雀","六合","勾陳","青龍","天空","白虎","太常","玄武","太陰","天后"],mod=x=>(x%12+12)%12,idx=x=>B.indexOf(x);
 const cases=[
 {id:"p70–71 元首",month:1,day:"丙申",hour:"午",first:"卯",under:"戌",dayAnchor:"亥",nightAnchor:"酉",observed:[["卯","太常","父母"],["申","六合","妻財"],["丑","太陰","子孫"]]},
 {id:"p71–72 重審",month:3,day:"甲辰",hour:"午",first:"申",under:"巳",dayAnchor:"丑",nightAnchor:"未",observed:[["申","青龍","官鬼"],["亥","朱雀","父母"],["寅","天后","兄弟"]]},
 {id:"p72–73 知一",month:7,day:"甲戌",hour:"辰",first:"辰",under:"卯",dayAnchor:"丑",nightAnchor:"未",observed:[["辰","六合","妻財"],["巳","勾陳","子孫"],["午","青龍","子孫"]]}
 ];
 const getGeneral=(b,a,d)=>G[mod(d*(idx(b)-idx(a)))];
 const gate=(x,start=11)=>mod(x-start)<6?1:-1;
 const kin=(e,x)=>["兄弟","子孫","妻財","官鬼","父母"][(E.indexOf(x)-E.indexOf(e)+5)%5];
 const rows=cases.map(c=>{
   const r=mod(idx(c.first)-idx(c.under)),monthGeneral=B[mod(idx(c.hour)+r)],dayElement=[..."木木火火土土金金水水"][[..."甲乙丙丁戊己庚辛壬癸"].indexOf(c.day[0])];
   let trs=[0,1,2].map(k=>B[mod(idx(c.first)+k*r)]),rings=[];
   for(let a of B)for(let d of [1,-1]){if(c.observed.every(([b,g])=>getGeneral(b,a,d)===g))rings.push({a,d});}
   const ground=mod(idx(c.dayAnchor)-r),dir=gate(ground),skyDir=gate(idx(c.dayAnchor));
   return {...c,r,monthGeneral,trs,rings,ground:B[ground],dir,skyDir,groundHits:c.observed.filter(([b,g])=>getGeneral(b,c.dayAnchor,dir)===g).length,skyHits:c.observed.filter(([b,g])=>getGeneral(b,c.dayAnchor,skyDir)===g).length,kinHits:c.observed.filter(([b,g,k])=>kin(dayElement,core[idx(b)])===k).length,wrongFrameFirst:getGeneral(c.first,B[ground],dir),middleGeneral:getGeneral(trs[1],c.dayAnchor,dir)};
 });
 const fitGates=Array.from({length:12},(_,s)=>s).filter(s=>rows.every(c=>gate(idx(c.ground),s)===c.rings[0].d));
 const skyGates=Array.from({length:12},(_,s)=>s).filter(s=>rows.every(c=>gate(idx(c.dayAnchor),s)===c.rings[0].d));
 const o=old.example.observed,r=old.example.r;
 const variants=[["旦","丑"],["暮","未"]].map(([time,a])=>{const ground=B[mod(idx(a)-r)],d=gate(idx(ground));return {time,a,ground,d,first:getGeneral(o.first,a,d),middle:getGeneral(old.example.transmissions[1],a,d),last:getGeneral(o.last,a,d),wrongFrameFirst:getGeneral(o.first,ground,d)};});
 const heldoutGates=fitGates.map(s=>{let a="丑",ground=B[mod(idx(a)-r)],d=gate(idx(ground),s);return {start:B[s],d,first:getGeneral(o.first,a,d),last:getGeneral(o.last,a,d)};});
 const day=variants[0],standard=kin("木",core[idx(o.first)]),lowerMixed=old.example.lowerRole;
 const sums={ground:rows.reduce((a,c)=>a+c.groundHits,0),sky:rows.reduce((a,c)=>a+c.skyHits,0),kin:rows.reduce((a,c)=>a+c.kinHits,0),middleAsFirst:rows.filter(c=>c.middleGeneral===c.observed[0][1]).length,wrongFrameAsFirst:rows.filter(c=>c.wrongFrameFirst===c.observed[0][1]).length};
 const checks={threeCases:rows.length===3,transmissions:rows.every(c=>c.trs.join()===c.observed.map(x=>x[0]).join()),uniqueRing:rows.every(c=>c.rings.length===1),dayAnchor:rows.every(c=>c.rings[0].a===c.dayAnchor),groundNine:sums.ground===9,skyThree:sums.sky===3,groundGateCandidates:fitGates.length===2,skyGateImpossible:skyGates.length===0,heldoutStable:heldoutGates.every(x=>x.first==="天后"&&x.last==="玄武"),dayFirstNotOriginal:day.first!==o.firstGeneral,dayLastOriginal:day.last===o.lastGeneral,nightLastOriginal:variants[1].last===o.lastGeneral,nightFirstNotOriginal:variants[1].first!==o.firstGeneral,normalKinNine:sums.kin===9,distinctKinModes:standard==="兄弟"&&lowerMixed==="外孙",middleEqualsOriginal:day.middle===o.firstGeneral,wrongFrameEqualsOriginal:day.wrongFrameFirst===o.firstGeneral,wrongFrameAndMiddleEquivalent:rows.every(c=>c.wrongFrameFirst===c.middleGeneral)&&day.wrongFrameFirst===day.middle,notGlobalRepair:sums.middleAsFirst===0&&sums.wrongFrameAsFirst===0};
 for(const [k,v] of Object.entries(checks))if(!v)throw Error(k);
 return {scope:"Three source examples from the same manuscript; conditional day anchor and gate; no independent manuscript or historical date. The two alternative error explanations are mathematically indistinguishable here.",rows,sums,fitGates:fitGates.map(s=>B[s]),skyGates:skyGates.map(s=>B[s]),heldout:{observed:o,variants,heldoutGates,standard,lowerMixed},assertions:Object.keys(checks)};
}
console.log(JSON.stringify(run({"example":{"observed":{"month":1,"stem":"甲","dayBranch":"子","hour":"辰","first":"寅","firstUnder":"未","last":"辰","firstGeneral":"勾陳","lastGeneral":"玄武","kin":"外孙"},"r":7,"impliedMonthGeneral":"亥","lessons":[{"lower":"甲","upper":"酉","relation":"上克下","sameParity":false},{"lower":"酉","upper":"辰","relation":"无克","sameParity":true},{"lower":"子","upper":"未","relation":"上克下","sameParity":false},{"lower":"未","upper":"寅","relation":"上克下","sameParity":true}],"candidates":[{"lower":"未","upper":"寅","relation":"上克下","sameParity":true}],"transmissions":["寅","酉","辰"],"lowerRole":"外孙","upperRole":null,"lastRole":"姊妹"}}),null,2));
