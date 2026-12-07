import fs from 'node:fs';
const paths=[
  "原始证据/GZ885_武经总要伏吟别责异文与贵人双层方向实际输出_chatgpt.json",
  "原始证据/GZ610_伏吟刑冲实际输出_chatgpt.json"
];
function run(old,fu){
 const checks=[],ok=(v,s)=>{if(!v)throw Error(s);checks.push(s)},R="子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬",B="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n;
 const gt="丙丙丙庚庚庚壬壬壬甲甲甲",gh="乙乙庚丁丁壬辛辛甲巽癸丙",gt2="丙丙丙庚庚庚壬壬壬申申申";
 const gates=Array.from(B,(d,i)=>({d,t:gt[i],h:gh[i],t2:gt2[i],sep:mod(R.indexOf(gh[i])-R.indexOf(gt[i]),24),sep2:mod(R.indexOf(gh[i])-R.indexOf(gt2[i]),24)}));
 const fixed=Array.from(R,(address,i)=>({address,i,diagonal:mod(i-21,24)<12,branch:mod(i-22,24)<12,even:i%2===0}));
 const stemPairs=old.anchors.map(a=>{const pairs=old.compare.filter(x=>x.stem===a.s&&!x.night).map(x=>{const y=old.compare.find(z=>z.stem===a.s&&z.night&&z.k===x.k);return {k:x.k,day:x.ground,night:y.ground,directionChanged:x.groundDir!==y.groundDir,anchorDistance:mod(B.indexOf(y.anchor)-B.indexOf(x.anchor),12)}});return {stem:a.s,day:a.day,night:a.night,distance:pairs[0].anchorDistance,directionChanges:pairs.filter(x=>x.directionChanged).length,pairs}});
 const yi=fu.rows.filter(x=>x.d===1).map(x=>({day:x.day,jingyou:[x.p,fu.clash[x.p],fu.X[fu.clash[x.p]]].map(v=>B[v]).join(""),old:x.old.map(v=>B[v]).join("")}));
 const gui=fu.rows.filter(x=>x.d===9).map(x=>({day:x.day,jingyou:[x.p,fu.X[x.p],fu.X[fu.X[x.p]]].map(v=>B[v]).join(""),old:x.old.map(v=>B[v]).join("")}));
 const bie=old.special.map(x=>({day:x.day,k:x.k,jingyou:x.old,wuLiteral:x.earlyTail}));
 const dragon={positive:"亥子丑寅卯辰",negative:"酉申未午巳辰",common:"辰",reference:"戌",interpretation:"source lists both ending 辰; 魁/戌 not among the 12 listed entries; preserve overlap instead of forcing bijection"};
 const sum={gateT:new Set(gt).size,gateH:new Set(gh).size,pairs:new Set(gates.map(x=>x.t+x.h)).size,opposite:gates.filter(x=>x.sep===12).length,variantOpposite:gates.filter(x=>x.sep2===12).length,variantChanged:gates.filter(x=>x.t!==x.t2).length,fixedEvenMatches:fixed.filter(x=>x.even&&x.diagonal===x.branch).length,fixedOddMismatch:fixed.filter(x=>!x.even&&x.diagonal!==x.branch).map(x=>x.address),dayNightDirections:stemPairs.reduce((n,x)=>n+x.directionChanges,0),dayNightPairs:120,yiMatch:yi.filter(x=>x.jingyou===x.old).length,guiMatch:gui.filter(x=>x.jingyou===x.old).length,bieTailDifferent:bie.filter(x=>x.jingyou!==x.wuLiteral).length};
 ok(old.compare.length===240&&fu.rows.length===60,"frozen counts");ok(sum.gateT===4&&sum.gateH===9&&sum.pairs===9,"moving gates distinct cardinalities");ok(sum.variantChanged===3,"two electronic witnesses disagree at last group");ok(sum.opposite<12&&sum.variantOpposite<12,"not globally antipodal either reading");ok(sum.fixedEvenMatches===12&&sum.fixedOddMismatch.join("")==="巽乾","half-step boundary only distinguished on two odd addresses");ok(stemPairs.every(x=>x.directionChanges===2*Math.min(x.distance,12-x.distance)),"fixed half circle direction flip count");ok(sum.dayNightDirections===76,"day night selector changes direction 76 of 120");ok(sum.yiMatch===0&&sum.guiMatch===6&&sum.bieTailDifferent===9,"Jingyou confirms Yi exception Gui separate and Bieze tail difference");ok([...dragon.positive].filter(x=>dragon.negative.includes(x)).join("")==="辰"&&!dragon.positive.includes("戌")&&!dragon.negative.includes("戌"),"Dragon overlapping end and excluded reference");
 return {scope:"source-table comparison plus frozen slices; no re-generation of 240 layouts; no historical prediction or operational use",gates,fixed,stemPairs,yi,gui,bie,dragon,sum,checks};
}
console.log(JSON.stringify(run(...paths.map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
