import fs from "node:fs";
function exp(de,life){
 const phases=["木","火","土","金","水"],z="子丑寅卯辰巳午未申酉戌亥",labels=["生","死","冠带","相","胎","冠带","相","沐浴","养","生","王","死"],mod=(x,n)=>(x%n+n)%n;let checks=0;const ck=(x,m)=>{if(!x)throw Error(m);checks++};
 const idx=b=>life.months.indexOf(b),at=(b,p)=>life.stage[mod(idx(b)-life.lifeStart[p],12)],find=(p,s)=>[...z].filter(b=>at(b,p)===s),norm=s=>s==="生"?"长生":s==="相"?"临官":s;
 const rows=de.deRows.map((r,i)=>{let h=phases[(phases.indexOf(r.phase)+3)%5],child=phases[(phases.indexOf(r.phase)+1)%5],label=labels[i];let exact=h==="土"?null:find(h,label==="生"?"长生":label),candidate=h==="土"?null:find(h,norm(label)),stage=h==="土"?null:at(r.branchDe,h);let soils=h==="土"?life.four.map(x=>({key:x.key,stage:x.months[idx(r.branchDe)].stage})):null;let season=h==="土"?null:de.deRows.find(x=>x.branch===r.branchDe).phase;return {branch:r.branch,phase:r.phase,husband:h,child,childSource:r.combinedPhase,target:r.branchDe,label,stage,exact,candidate,soils,season};});
 const n=rows.filter(r=>r.husband!=="土"),soil=rows.filter(r=>r.husband==="土");
 ck(n.length===10,"10");ck(rows.every(r=>r.child===r.childSource),"child frozen");
 ck(n.filter(r=>r.exact.includes(r.target)).length===8,"strict");
 ck(n.every(r=>r.candidate.length===1&&r.candidate[0]===r.target),"normalized inverse");
 ck(n.filter(r=>r.label==="相").every(r=>r.stage==="临官"&&r.season===r.husband),"season king");
 ck(soil.length===2,"soil");
 ck(soil.every(r=>!r.soils.some(x=>x.stage===r.label)),"four local soil fails");
 const special={birth:"巳",grave:"辰",directionalDeath:"辰",birthSource:"L13",deathSource:"L40"};
 ck(soil[0].target===special.birth&&soil[1].target===special.directionalDeath,"explicit cross-layer");
 const shifts=Array.from({length:12},(_,k)=>({k,match:n.filter(r=>r.candidate[0]===z[(z.indexOf(r.branch)+k)%12]).length}));ck(shifts.filter(x=>x.match===10).length===1&&shifts[5].match===10,"unique shift");
 return {rows,shifts,special,checks,summary:{nonSoilStrict:8,nonSoilNormalized:10,soilLocal:0,soilCrossLayer:2}};
}
const read=p=>JSON.parse(fs.readFileSync(p,"utf8"));
console.log(JSON.stringify(exp(read(process.argv[2]??"原始证据/GZ766_五行大义中央移支空亡与四德双向门控实际输出_chatgpt.json"),read(process.argv[3]??"原始证据/GZ634_四土生命周期与主客门控实际输出_chatgpt.json")),null,2));
