import {readFileSync} from "node:fs";
function run(rows,stem){
 const checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)},ranks=["王","相","休","囚","死"],table={春:["木","火","水","金","土"],夏:["火","土","木","水","金"],土:["土","金","火","木","水"],秋:["金","水","土","火","木"],冬:["水","木","金","土","火"]};
 const data=rows.map(x=>{const a=table[x.season],b=x.deity==="土"?table.土:a;return {...x,fixedRank:ranks[a.indexOf(x.deity)],activeRank:ranks[b.indexOf(x.deity)],fixedVector:a,activeVector:b,rankChanges:a.filter((z,i)=>z!==b[i]).length}});
 const group=(fn)=>Object.values(data.reduce((a,x)=>{(a[fn(x)]??=[]).push(x.i);return a},{})), keys={seasonMain:group(x=>x.season+"/"+x.projectedLabel),seasonFixedRank:group(x=>x.season+"/"+x.fixedRank),seasonActiveRank:group(x=>x.season+"/"+x.activeRank),seasonMainFixedRank:group(x=>x.season+"/"+x.projectedLabel+"/"+x.fixedRank),seasonMainActiveRank:group(x=>x.season+"/"+x.projectedLabel+"/"+x.activeRank)};
 const perm=(a)=>a.length===0?[[]]:a.flatMap((v,i)=>perm(a.filter((_,j)=>i!==j)).map(p=>[v,...p]));
 const scores=perm(ranks).map(p=>({p,hit:data.filter(x=>p[x.q]===x.fixedRank).length})),max=Math.max(...scores.map(s=>s.hit));
 const soil=data.filter(x=>x.deity==="土"),summary=Object.fromEntries(Object.entries(keys).map(([k,v])=>[k,{distinct:v.length,maxFiber:Math.max(...v.map(a=>a.length)),collisions:v.filter(a=>a.length>1)}]));
 ok("20 rows",data.length===20);
 ok("five unique ranks in each positional season",keys.seasonFixedRank.length===20);
 ok("season main loses 12 addresses",keys.seasonMain.length===8);
 ok("active rank alone collides",keys.seasonActiveRank.length===16&&keys.seasonActiveRank.filter(a=>a.length===2).length===4);
 ok("joint fixed and active reversible",keys.seasonMainFixedRank.length===20&&keys.seasonMainActiveRank.length===20);
 ok("full vector differs at all five positions on four soil gates",soil.every(x=>x.rankChanges===5)&&data.reduce((s,x)=>s+x.rankChanges,0)===20);
 ok("global fixed re-label max",scores.length===120&&max===5);
 ok("reuse day stem mismatch",stem.stemBounds.tailMin===2&&stem.stemBounds.tailMax===4&&stem.literalStems.every(x=>x.wu===9&&x.ji===9));
 return {scope:"GZ740 frozen artificial 20 address rows; native Wuxing dayi positional rankings as independent relative role encoder. Active soil rank is diagnostic alternate evaluation, not inferred historical use. No real chronology or hidden variable in received Zhoubi demonstrated.",checks,table,rankNames:ranks,data,keys,summary,globalPermutations:scores,maxGlobalMatches:max,soil:soil.map(x=>({season:x.season,day:x.name,fixed:x.fixedRank,active:x.activeRank,rankChanges:x.rankChanges})),totalVectorChanges:20,stemReuse:{bounds:stem.stemBounds,phases:stem.literalStems}};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(read("原始证据/GZ740_周髀二十蔀双坐标与季土转置及主气信息损失实际输出_chatgpt.json").rows,read("原始证据/GZ620_中气双九与季末土旺实际输出_chatgpt.json")),null,2));
