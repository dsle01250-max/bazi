import {readFileSync} from 'node:fs';
function run(old){
 const e="木火土金水",b="子丑寅卯辰巳午未申酉戌亥",B=Object.fromEntries([["寅卯","木"],["巳午","火"],["辰戌丑未","土"],["申酉","金"],["亥子","水"]].flatMap(([bs,x])=>[...bs].map(z=>[z,x]))),obs=Object.fromEntries([["亥子巳午","辰"],["申酉","戌"],["寅卯","丑"],["辰戌丑未","未"]].flatMap(([bs,x])=>[...bs].map(z=>[z,x]))),C=x=>e[(e.indexOf(x)+3)%5],S=x=>e[(e.indexOf(x)+1)%5],m={木:"未",火:"戌",土:"辰",金:"丑",水:"辰"},alt={...m,土:"戌"},yin={...m,土:"丑"},soil={辰:"未",未:"戌",戌:"丑",丑:"辰"};
 const rows=[...b].map(z=>{const h=B[z],o=C(h);return {z,h,o,observed:obs[z],waterEarth:m[o],fireEarth:alt[o],yinEarth:yin[o],directTomb:m[h],collapsedHost:m[C(h==="土"?"水":h)],preMerge:T(h),postMerge:T(o)}});
 function T(x){return x==="土"?"水":x;}
 const names=["waterEarth","fireEarth","yinEarth","directTomb","collapsedHost"];const hits=Object.fromEntries(names.map(k=>[k,rows.filter(x=>x[k]===x.observed).length]));
 const counts=[0,1,2].map(i=>({i,match:old.triple.filter(x=>x.vault[i]===obs[x.p[1]]).length,officerMatch:old.triple.filter(x=>x.officers[i]===C(B[x.p[1]])).length}));
 const fiber=Object.fromEntries([...new Set(Object.values(obs))].map(z=>[z,rows.filter(x=>x.observed===z).map(x=>x.z)]));
 const groups=Object.fromEntries([...e].map(h=>[h,{officer:C(h),vault:m[C(h)],afterGeneration:m[C(S(h))]}]));
 const variants=Object.entries(soil).map(([k,v])=>({soilSeason:k,soilTomb:v,waterBirthMatches:v==="辰"}));
 const three=old.triple.filter(x=>x.officers[0]!==x.officers[1]&&x.vault[0]===x.vault[1]).map(x=>x.p);
 const checks={twelve:hits.waterEarth===12,fire10:hits.fireEarth===10,yin10:hits.yinEarth===10,directNotSame:hits.directTomb<12,preMergeNotSame:hits.collapsedHost<12,branchProjection60:counts[1].match===60&&counts[1].officerMatch===60,othersNotFull:counts[0].match<60&&counts[2].match<60,fourFibers:Object.values(fiber).map(x=>x.length).sort().join()==="2,2,4,4",nonCongruence:groups.火.vault===groups.水.vault&&groups.火.afterGeneration!==groups.水.afterGeneration,seasonalOnlyOne:variants.filter(x=>x.waterBirthMatches).length===1,collisionWitness:three.length>0};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify({rows,hits,counts,fiber,groups,variants,three,checks}));
 return {scope:"Only branch->base element->controller->grave addresses; compare static tomb alternatives, not whole lifecycle or empirical predictions. GZ942 sixty triple rows read only; no regeneration.",rows,hits,counts,fiber,groups,variants,three,checks};
}
const old=JSON.parse(readFileSync(new URL("../原始证据/GZ942_天地官乡月序门控与真官双层制克实际输出_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
