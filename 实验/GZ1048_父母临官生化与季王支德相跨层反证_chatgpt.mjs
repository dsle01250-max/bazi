import fs from "node:fs";
function exp(life,old){
const E=["木","火","土","金","水"],B=life.months,mod=(x,n)=>(x%n+n)%n,bi=b=>B.indexOf(b),phase=b=>["木","木","土","火","火","土","金","金","土","水","水","土"][bi(b)],at=(p,b)=>life.stage[mod(bi(b)-life.lifeStart[p],12)],rel=(p,q)=>["王","相","囚","死","休"][mod(E.indexOf(p)-E.indexOf(q),5)];
let checks=0;const ck=(v,m)=>{if(!v)throw Error(m);checks++};
const rows=Object.keys(life.lifeStart).flatMap(p=>B.map(b=>({p,b,phase:phase(b),life:at(p,b),season:rel(p,phase(b))})));
const by={};for(const r of rows){const k=r.season;by[k]??={};by[k][r.life]=(by[k][r.life]??0)+1;}
const counts={lifeClinical:rows.filter(r=>r.life==="临官").length,seasonWang:rows.filter(r=>r.season==="王").length,seasonXiang:rows.filter(r=>r.season==="相").length,clinicalWang:rows.filter(r=>r.life==="临官"&&r.season==="王").length,clinicalXiang:rows.filter(r=>r.life==="临官"&&r.season==="相").length,shengSeasonXiang:rows.filter(r=>r.life==="长生"&&r.season==="相").length};
const parents=Object.keys(life.lifeStart).map(p=>{const b=B[life.lifeStart[p]],parent=E[mod(E.indexOf(p)-1,5)];return {p,b,parent,season:rel(parent,phase(b)),life:parent==="土"?null:at(parent,b),soil:parent==="土"?life.four.map(s=>({key:s.key,stage:s.months[bi(b)].stage})):null};});
const de=old.rows.filter(r=>r.label==="相").map(r=>({branch:r.branch,p:r.husband,target:r.target,life:at(r.husband,r.target),season:rel(r.husband,phase(r.target))}));
ck(rows.length===48,"coverage");ck(counts.lifeClinical===4&&counts.clinicalWang===4&&counts.clinicalXiang===0,"clinical");ck(counts.seasonWang===8,"wang");ck(counts.seasonXiang===10,"xiang");ck(parents.filter(x=>x.life==="临官").length===3,"parent");ck(parents.filter(x=>x.season==="王").length===3,"parent seasonal");ck(parents.find(x=>x.p==="金").soil.every(x=>x.stage!=="临官"),"local soil exception");ck(de.every(r=>r.life==="临官"&&r.season==="王"),"de role");ck(Object.values(by).reduce((a,b)=>a+Object.values(b).reduce((x,y)=>x+y,0),0)===48,"fiber");
return {scope:"12 nominal branch-phase addresses, not actual 72+18 seasonal boundaries. Seasonal reference uses branch body phase as diagnostic; not time-dependent calendrical model.",rows,by,counts,parents,de,checks}
}
const read=p=>JSON.parse(fs.readFileSync(p,"utf8"));
console.log(JSON.stringify(exp(read(process.argv[2]??"原始证据/GZ634_四土生命周期与主客门控实际输出_chatgpt.json"),read(process.argv[3]??"原始证据/GZ1047_支德夫星生死逆取址与分土角色反证实际输出_chatgpt.json")),null,2));
