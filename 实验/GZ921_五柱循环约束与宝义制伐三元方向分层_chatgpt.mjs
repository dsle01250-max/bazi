import fs from 'node:fs';
// Usage: node <script> <GZ614 output>
function run(n){
const E="木火土金水",G="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",core="水土木木土火火土金金土水",mod=(x,n)=>(x%n+n)%n,labels=["同","宝","制","伐","义"];
const P=n.sex.map(x=>x.pillar),N=new Map(n.sex.map(x=>[x.pillar,x.element]));
const axes=["年","胎","月","日","时"],cycle=[["胎","年"],["年","月"],["月","日"],["日","时"],["时","胎"]];
const permutations=a=>a.length===0?[[]]:a.flatMap((x,i)=>permutations(a.filter((_,j)=>i!==j)).map(v=>[x,...v]));
const orders=permutations(axes),hist={},allOrders=[];for(const order of orders){let reversed=cycle.filter(([a,b])=>order.indexOf(a)>order.indexOf(b));let k=reversed.length;hist[k]=(hist[k]||0)+1;allOrders.push({order,reversed});}
const ranks=[{name:"岁胎月日时",order:axes},{name:"胎年月日时",order:["胎","年","月","日","时"]},{name:"年日月时胎",order:["年","日","月","时","胎"]},{name:"年最后且主事分递减的诊断序",order:["时","日","月","胎","年"]}].map(x=>({...x,reversed:cycle.filter(([a,b])=>x.order.indexOf(a)>x.order.indexOf(b))}));
const lookup=(p,k)=>k==="干"?E[Math.floor(G.indexOf(p[0])/2)]:k==="支"?core[B.indexOf(p[1])]:N.get(p);
const rel=(a,b)=>labels[mod(E.indexOf(b)-E.indexOf(a),5)];
const source=[{name:"辛酉三奇",p:{年:"辛酉",月:"甲午",日:"戊寅",时:"庚申"}},{name:"庚子本气",p:{年:"庚子",胎:"丁丑",月:"丙戌",日:"庚辰",时:"癸未"}}];
const cases=source.map(x=>{let p={...x.p},explicit=!!p.胎;let f=P[mod(P.indexOf(p.月)-9,60)];if(!explicit)p.胎=f;
let elements=Object.fromEntries(axes.map(a=>[a,Object.fromEntries(["干","支","纳音"].map(k=>[k,lookup(p[a],k)]))]));
let edges=cycle.map(([a,b])=>({a,b,...Object.fromEntries(["干","支","纳音"].map(k=>[k,rel(elements[a][k],elements[b][k])]))}));
let adjacent=Object.fromEntries(["干","支","纳音"].map(k=>[k,edges.filter(x=>x[k]==="伐").map(x=>x.b+"克"+x.a)]));
let sets=Object.fromEntries(["干","支","纳音"].map(k=>[k,[...new Set(axes.map(a=>elements[a][k]))]]));
let union=[...new Set(Object.values(elements).flatMap(x=>Object.values(x)))],fourUnion=[...new Set(["年","月","日","时"].flatMap(x=>Object.values(elements[x])))];
return {name:x.name,p,explicitFetal:explicit,fetalProxy:f,elements,edges,adjacent,sets,union,fourUnion,allThreeAgree:edges.filter(x=>x.干===x.支&&x.支===x.纳音).length,monthHourLegal:[mod(12*(P.indexOf(p.年)%5)+2+mod(B.indexOf(p.月[1])-2,12),60)===P.indexOf(p.月),mod(12*(P.indexOf(p.日)%5)+B.indexOf(p.时[1]),60)===P.indexOf(p.时)]};
});
const weight={胎:2,月:6,日:8,时:10};let four=["胎","月","日","时"];let orderedPairs=four.flatMap((a,i)=>four.slice(i+1).map(b=>({a,b,weightHigher:weight[a]>weight[b]?a:b,orderHigher:a})));
let asserts=[];function check(k,v){if(!v)throw Error(k);asserts.push(k);}
check("cycleNoLinear",!hist[0]&&!hist[5]);check("cycleHist",hist[1]===5&&hist[2]===55&&hist[3]===55&&hist[4]===5);check("rankTotal",Object.values(hist).reduce((a,b)=>a+b,0)===120);
check("fourWeightReverse",orderedPairs.every(x=>x.weightHigher!==x.orderHigher));check("sourceThree",cases[0].p.月[0]+cases[0].p.日[0]+cases[0].p.时[0]==="甲戊庚");check("fiveUnion",cases[0].union.length===5);check("fourUnionNoWater",!cases[0].fourUnion.includes("水")&&cases[0].fourUnion.length===4);check("allThreeNo",cases.every(x=>x.allThreeAgree===0));check("reverseLabel",E.split("").every(a=>E.split("").every(b=>({同:"同",宝:"义",义:"宝",制:"伐",伐:"制"})[rel(a,b)]===rel(b,a))));check("twoOriginal",cases.length===2);check("sourcePositiveContradictsUniversalProhibition",cases.every(x=>x.adjacent.纳音.length>0));check("nominalDun",cases.every(x=>x.monthHourLegal.every(Boolean)));
return {scope:"Cycle directed prohibition graph, not asserted ranking; comparing linear orders diagnostically. Labels given a chosen ordered pair, not native rank assignment. Original textual cases not empirical birth outcomes. Fetal proxy only where absent. Source main qi weights not a universal rank.",cycle,hist,allOrders,ranks,cases,weights:weight,orderedPairs,assertions:asserts};
}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));
