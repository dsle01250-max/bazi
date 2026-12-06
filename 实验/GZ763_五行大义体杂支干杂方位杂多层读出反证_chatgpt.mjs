import {readFileSync} from 'node:fs';
function run(old,counters){
 const checks=[],ok=(name,v)=>{if(!v)throw Error(name);checks.push(name)},elements=[..."木火土金水"],stems=[..."甲乙丙丁戊己庚辛壬癸"];
 // Source L34 explicitly names the partner element; no fitting.
 const mixedStem=[["乙","金"],["丁","水"],["己","木"],["辛","火"],["癸","土"]].map(([stem,guest])=>{let i=stems.indexOf(stem),partner=stems[(i+5)%10],e=elements[Math.floor(((i+5)%10)/2)];return{stem,guest,partner,computed:e}});
 ok("five explicitly named yin-stem guests from five-combination partner",mixedStem.every(x=>x.guest===x.computed));
 // L35: pregnancy / purity / residual qi; L38: spatial roles, L40: trine roles, L11: lifecycle.
 const pregnancy=["火","土","水","木"],middle=[["水","死"],["木","死"],["木","胎"],["火","胎"]];
 const life={木:{生:"亥",王:"卯",死:"午",葬:"未",胎:"酉"},火:{生:"寅",王:"午",死:"酉",葬:"戌",胎:"子"},金:{生:"巳",王:"酉",死:"子",葬:"丑",胎:"卯"},水:{生:"申",王:"子",死:"卯",葬:"辰",胎:"午"}};
 // L38 literal spatial cells, order: first stem, second stem, first branch, central branch, last branch.
 const spatial=[["東","木","金","火","水","土"],["南","火","水","金","木","土"],["西","金","火","水","木","土"],["北","水","土","木","火","金"]].map(([dir,...v])=>({dir,v,birth:v[2],middle:v[3],last:v[4],bag:[...v].sort().join("")}));
 ok("all four spatial rows contain all five distinct elements",spatial.every(x=>new Set(x.v).size===5)&&new Set(spatial.map(x=>x.bag)).size===1);
 ok("ordered spatial rows are distinct although bags are identical",new Set(spatial.map(x=>x.v.join(""))).size===4);
 const branches=old.addresses.map(x=>{
  const sourceMain=x.r===2?"土":x.season, pregnancyGuest=x.r===0?pregnancy[x.q]:null, residual=x.r===2?x.season:null,pure=x.r===1,
  dir=spatial[x.q], spatialGuest=x.r===0?dir.birth:x.r===1?middle[x.q][0]:x.q===3?"金":null,
  spatialRole=x.r===0?"生":x.r===1?middle[x.q][1]:x.q===3?"死":null,
  trineRole=["生","王","葬"][x.r];
  return {...x,sourceMain,pregnancyGuest,residual,pure,spatialGuest,spatialRole,trineRole,lifeMatch:life[x.trine][trineRole]===x.branch,spatialLifeMatch:spatialRole?life[spatialGuest][spatialRole]===x.branch:null};
 });
 const births=branches.filter(x=>x.r===0),middles=branches.filter(x=>x.r===1),graves=branches.filter(x=>x.r===2);
 ok("four pregnancy assignments differ from birth assignments at Si only",births.filter(x=>x.pregnancyGuest!==x.spatialGuest).map(x=>x.branch).join()==="巳");
 ok("four pure primary branches also have a distinct foreign spatial role",middles.every(x=>x.pure&&x.spatialGuest!==x.sourceMain&&x.spatialLifeMatch));
 ok("four earth residual qi elements differ from trine grave elements",graves.every(x=>x.sourceMain==="土"&&x.residual!==x.trine));
 ok("twelve frozen trine addresses match life-table birth peak burial",branches.every(x=>x.lifeMatch));
 const explicit=branches.filter(x=>x.spatialRole);
 ok("eight of nine L38 literal stages match L11, Chou dead vs buried remains",explicit.length===9&&explicit.filter(x=>!x.spatialLifeMatch).map(x=>x.branch).join()==="丑"&&life["金"].葬==="丑");
 // L40 土: retain labels exactly (no interpolation).
 const soilStates=[["辰","死"],["未","王"],["戌","壯"],["丑","衰"]].map(([branch,state])=>({branch,state,residual:branches.find(x=>x.branch===branch).residual,trine:branches.find(x=>x.branch===branch).trine}));
 const originCounts=Object.fromEntries(elements.map(e=>[e,counters.counters.tokens.filter(t=>t.origin===e).length]));
 ok("GZ613 original origin budgets distinct from L38 spatial roles",Object.values(originCounts).every(n=>n===9)&&spatial.every(x=>x.v.length===5));
 // Directed textual inclusion assertions from Kyoto L30-31; do not generalize into physics.
 const positive=[["土","木"],["土","火"],["土","金"],["土","水"],["木","水"],["木","火"],["金","水"],["金","火"]];
 const negative=[["木","金"],["金","木"],["水","火"],["火","水"],["水","金"],["水","木"],["火","金"]];
 const physical=elements.flatMap(host=>elements.filter(e=>e!==host).map(guest=>({host,guest,status:positive.some(x=>x[0]===host&&x[1]===guest)?"asserted-containing":negative.some(x=>x[0]===host&&x[1]===guest)?"asserted-not-containing":"unassigned"})));
 ok("functional universal relation does not imply concrete inclusion",physical.filter(x=>x.status==="asserted-not-containing").length===7&&physical.filter(x=>x.status==="asserted-containing").length===8&&physical.filter(x=>x.status==="unassigned").length===5);
 return {scope:"Typed comparison of Wuxing Dayi Kyoto vol2 L11,30–40; Shidian and miko electronic witnesses corroborate L38/40, not independent ancient manuscripts. L40 grave called dead vs L11 burial retained; L31 textual inclusion is historical theory, not physical fact. L35 pregnancy, purity, residual and L38 spatial lifecycle are not interchangeable. GZ749 frozen address comparison and GZ613 origin budgets read only. Not a native day generator or propagation proof.",checks,mixedStem,spatial,branches,soilStates,originCounts,physical,functionalPairs:25,physicalCounts:{positive:8,negative:7,unassigned:5},bagDistinct:1,orderedDistinct:4};
}
const a=JSON.parse(readFileSync(new URL("../原始证据/GZ749_用户四生四墓土枢纽与跨文明三合四元素双坐标实际输出_chatgpt.json",import.meta.url),'utf8'));
const b=JSON.parse(readFileSync(new URL("../原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(run(a,b),null,2));
