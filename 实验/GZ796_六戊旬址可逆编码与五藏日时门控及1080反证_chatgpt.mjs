import fs from "node:fs";
function experiment(wu,hours){
 const checks=[],check=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 const mod=(n,m)=>(n%m+m)%m,stem="甲乙丙丁戊己庚辛壬癸",branch="子丑寅卯辰巳午未申酉戌亥",G="木火土金水",org="肝心脾肺肾";
 const BE=[4,2,0,0,2,1,1,2,3,3,2,4];
 const gates=[["春",0,2,5,1,3],["夏",1,4,7,2,4],["季夏",2,6,8,3,0],["秋",3,8,11,4,1],["冬",4,0,2,0,2]].map(([season,s,g,b,target,enemy])=>{
 const match=hours.filter(r=>r.g===g&&r.z===b);if(match.length!==6)throw Error("old hour fields");
 const H=[...new Set(match.map(r=>r.cg))],T=[...new Set(match.map(r=>r.tg))];
 return {season,s,g,b,target,enemy,dayStem:stem[g],hourBranch:branch[b],seasonElement:G[s],targetElement:G[target],enemyElement:G[enemy],targetOrgan:org[target],enemyOrgan:org[enemy],protectedOrgan:org[s],H:H.map(x=>stem[x]+branch[b]),T:T.map(x=>stem[x]+branch[b]),hourStemMatchesTarget:Math.floor(H[0]/2)===target,stemChoices:Array.from({length:5},(_,i)=>stem[2*i+b%2]+branch[b]),sixDates:match.map(r=>r.day)}
 });
 check("five target elements are child, controlling enemy of season",gates.every(r=>r.target===mod(r.s+1,5)&&r.enemy===mod(r.s+3,5)&&mod(r.target+2,5)===r.enemy&&mod(r.enemy+2,5)===r.s));
 check("all day stems yang of target and hour branches same target element",gates.every(r=>r.g===2*r.target&&BE[r.b]===r.target));
 check("frozen Chinese hour results",gates.map(r=>r.H[0]).join()==="癸巳,己未,甲申,辛亥,丙寅");
 check("only one Chinese hour stem matches target element",gates.filter(r=>r.hourStemMatchesTarget).length===1);
 check("five legal hour stem possibilities per gate",gates.every(r=>r.stemChoices.length===5));
 const rows=Array.from({length:60},(_,i)=>{let x=Math.floor(i/10),offset=i%10,direction=wu[x].branch;return {i,x,offset,g:i%10,z:i%12,direction,decoded:10*wu.findIndex(r=>r.branch===direction)+i%10}});
 const count=keys=>new Set(rows.map(r=>keys.map(k=>r[k]).join(","))).size;
 const keyCounts=[["direction"],["direction","g"],["direction","z"],["direction","offset"]].map(keys=>({keys,count:count(keys)}));
 check("direction six states, direction plus stem or branch reversible",keyCounts.map(r=>r.count).join()==="6,60,60,60"&&rows.every(r=>r.decoded===r.i));
 check("direction is daily branch only on Wu days",rows.filter(r=>r.direction===r.z).every(r=>r.offset===4)&&rows.filter(r=>r.direction===r.z).length===6);
 const models=[{id:"five72",segments:[[0,72,0],[72,72,1],[144,72,2],[216,72,3],[288,72,4]]},{id:"summer18",segments:[[0,90,0],[90,72,1],[162,18,2],[180,90,3],[270,90,4]]},{id:"fourTails18",segments:[...Array.from({length:4},(_,i)=>[[90*i,72,[0,1,3,4][i]],[90*i+72,18,2]]).flat()]},{id:"five90_overlap",segments:[[0,90,0],[90,90,1],[90,90,2],[180,90,3],[270,90,4]]}];
 const phaseResults=models.map(m=>{let cases=Array.from({length:10},(_,p)=>{let count=[0,0,0,0,0];for(const [start,len,k] of m.segments){for(let d=start;d<start+len;d++)if(mod(d+p,10)===gates[k].g)count[k]++}return {p,count,total:count.reduce((a,b)=>a+b,0),units:count.map(c=>120*c)}});return {...m,cases,min:Math.min(...cases.map(c=>c.total)),max:Math.max(...cases.map(c=>c.total)),allNine:cases.filter(c=>c.count.every(n=>n===9)).length}});
 check("disjoint tested annual partitions never all five nine",phaseResults.slice(0,3).every(r=>r.allNine===0));
 check("overlapping 90 windows all nine under any phase",phaseResults[3].allNine===10);
 check("each nine occurrences needs81 contiguous days; five disjoint min405",5*(8*10+1)===405);
 return {scope:"Textual symbolic gates only, not practice/health advice. Seasons nominal; 1080 counting hypotheses not original calendar reconstruction. Hour stems reused from GZ790 Chinese/Tibetan outputs, not observed historical stems. z is aligned physical branch, t is Tibetan relative ordinal; initial use of t failed and corrected.",checks,gates,rows,keyCounts,phaseResults,alternatives:{independentPerGate:5**5,bijection:120,minimumContiguousDays:405}};
}
const wu=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ795_三厨经言数倍率与五方功能换位及六戊旬址实际输出_chatgpt.json","utf8")).wu;
const hours=JSON.parse(fs.readFileSync(process.argv[3]||"原始证据/GZ790_六子三钥匙中间计数互逆与藏汉月日时生成反证实际输出_chatgpt.json","utf8")).hours;
console.log(JSON.stringify(experiment(wu,hours),null,2));
