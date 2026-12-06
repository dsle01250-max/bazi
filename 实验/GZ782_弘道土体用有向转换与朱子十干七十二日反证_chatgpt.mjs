// GZ782 frozen GZ781/GZ780 minimal input
function run(input){
 const checks=[],ck=(k,v)=>{if(!v)throw Error(k);checks.push(k)},mod=(v,n)=>(v%n+n)%n;
 // Text-explicit edges for gen, chen and xu; kun -> metal inferred from half-year governance/four-cycle; fire -> kun explicit.
 const edges=[{from:"木",via:"辰",to:"火",status:"explicit L449–451/495"},{from:"火",via:"未",to:"金",status:"火→坤 explicit L451–457; 坤→金 inferred L459/478 and ordinary seasonal succession"},{from:"金",via:"戌",to:"水",status:"explicit L495"},{from:"水",via:"丑",to:"木",status:"水→艮→木 explicit L449; 丑 as anchor association L466/468, not identical"}];
 const actual=new Set(edges.map(e=>e.from+e.to));
 const partitions=[[],["anchor"],["governing"],["role"],["anchor","governing"],["anchor","role"],["governing","role"],["soil"]];
 const projections=partitions.map(fields=>{
 const key=e=>{const row=input.rows.find(x=>x.soil===e.via);return fields.map(k=>row[k]).join("/")||"土"};
 const joined=edges.flatMap(a=>edges.filter(b=>key(a)===key(b)).map(b=>a.from+b.to));
 const all=[...new Set(joined)].sort(),falseEdges=all.filter(x=>!actual.has(x));
 return {fields,keys:new Set(edges.map(key)).size,edges:all,spurious:falseEdges};
 });
 ck("four typed seasonal edges",actual.size===4);
 ck("one central category permits 16 connections including 12 spurious",projections[0].edges.length===16&&projections[0].spurious.length===12);
 ck("single binary field allows 8 connections including 4 spurious",projections.slice(1,4).every(x=>x.edges.length===8&&x.spurious.length===4));
 ck("two independent bits or full soil address exactly preserve edges",projections.slice(4).every(x=>x.edges.length===4&&x.spurious.length===0));
 const target=Array.from({length:360},(_,d)=>d%90>=72);
 const stem=Array.from({length:10},(_,offset)=>{
 const rows=target.map((v,d)=>({d,target:v,stem:"甲乙丙丁戊己庚辛壬癸"[mod(d+offset,10)],pred:[4,5].includes(mod(d+offset,10))}));
 const overlap=rows.filter(x=>x.target&&x.pred).length;
 return {offset,pred:rows.filter(x=>x.pred).length,overlap,fp:72-overlap,fn:72-overlap,seasonOverlap:Array.from({length:4},(_,i)=>rows.slice(i*90,i*90+90).filter(x=>x.target&&x.pred).length)};
 });
 ck("all ten stem phases have equal 72-day total",stem.every(x=>x.pred===72));
 ck("best overlap 16, worst 8",Math.max(...stem.map(x=>x.overlap))===16&&Math.min(...stem.map(x=>x.overlap))===8);
 ck("each phase repeats same count every season",stem.every(x=>new Set(x.seasonOverlap).size===1));
 const boundary=[0,90,180,270].map((t,i)=>({boundary:t,from:["水","木","火","金"][i],to:["木","火","金","水"][i],via:["丑","辰","未","戌"][i],halfYearChange:i%2===0,soilDays:Array.from({length:18},(_,k)=>mod(t-18+k,360))}));
 ck("two principal half-year gates cover 36 of the 72 seasonal soil dates",boundary.filter(x=>x.halfYearChange).flatMap(x=>x.soilDays).length===36&&boundary.flatMap(x=>x.soilDays).every(d=>target[d]));
 // role comparisons, distinct predicates not historical equations.
 const roles=[{source:"翼玄4 L38",generation:["水"],use:["火"]},{source:"弘道 L449/451/476/497–502",generation:["水","火"],use:null,coResidenceRequired:["水"],coResidenceOptional:["火"]}];
 ck("generation relation not identical to co-residence in Yi Seo",roles[1].generation.length===2&&roles[1].coResidenceRequired.length===1);
 return {scope:"Conditional graph joins, not historical causal physics or proof of a hidden calendar. Four-season cycle uses one explicitly labeled inferred Kun-to-metal edge and association of gen/kun with chou/wei, not identity. Nominal year 360 starts spring; stem date selector is only one interpretation of Zhu Xi's ten-stem count, not his documented method. Half-year soil dates are a conditional application of 18-day windows, not in Yi Seo.",checks,edges,projections,stem,boundary,roles,oldCandidates:input.oldCandidates};
}
const input={"rows":[{"phase":"木","ss":"甲乙","bs":"寅卯","soil":"辰","sourceStages":["冠带","临官"],"grave":"水","stem":"戊","anchor":0,"governing":0,"role":0},{"phase":"火","ss":"丙丁","bs":"巳午","soil":"未","sourceStages":["冠带","临官"],"grave":"木","stem":"己","anchor":1,"governing":0,"role":1},{"phase":"金","ss":"庚辛","bs":"申酉","soil":"戌","sourceStages":["冠带","临官"],"grave":"火","stem":"戊","anchor":1,"governing":1,"role":0},{"phase":"水","ss":"壬癸","bs":"亥子","soil":"丑","sourceStages":["冠带","临官"],"grave":"金","stem":"己","anchor":0,"governing":1,"role":1}],"oldCandidates":"588"};
console.log(JSON.stringify(run(input),null,2));
