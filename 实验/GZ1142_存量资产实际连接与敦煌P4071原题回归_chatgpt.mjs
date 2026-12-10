export function assemble({leaf,j37,roles,lodge}){
 const p1=leaf.plates.find(p=>p.plate==="01").fields,p2=leaf.plates.find(p=>p.plate==="02").fields,p3=leaf.plates.find(p=>p.plate==="03").fields;
 const bodyNames={"太阳":"日","月亮":"月","水星":"水","金星":"金","火星":"火","木星":"木","土星":"土"},alias={"天秤":"秤","摩羯":"摩","室女":"女","宝瓶":"瓶"};
 const physical=j37.split("\n").filter(l=>/^\| (太阳|月亮|水星|金星|火星|木星|土星) \|/.test(l)).map(l=>{let f=l.split("|").map(x=>x.trim());return{body:bodyNames[f[1]],longitude:Number(f[2]),label:alias[f[3]],printed:f[4],source:"J37 stored modern comparison; not native input"}});
 const last=lodge.policies.find(x=>x.mode==="last"),first=lodge.policies.find(x=>x.mode==="first");
 const joined=lodge.obs.map(o=>{let s=last.score.find(x=>x.body===o.body),f=first.score.find(x=>x.body===o.body),a=physical.find(x=>x.body===o.body);return{body:o.body,sourceLodge:o.h,observedLabel:o.p,sourceRole:"照/改照; not asserted physical membership",sourceDegree:o.body==="罗"?p2.rahu.degree:o.body==="计"?p2.ketu.degree:null,degreeStatus:o.body==="罗"?"NOT_WRITTEN":o.body==="计"?"DIRECT_LEAF":"NOT_IMPORTED_IN_THIS_SLICE",candidate:s.covered?s.sets:null,candidateMatch:s.covered?s.hit:null,firstMatch:f.covered?f.hit:null,modern:a??null,modernMatch:a?a.label===o.p:null}});
 const fateRows=roles.rows.filter(r=>r.model!=="DOWNSTREAM_CODE_LEDGER").map(r=>({time:r.time,model:r.model,month:r.month,fate:r.m,body:r.b,fateMatch:r.m?.conditionalZodiac==="天蝎",jointConditional:r.score.both,bodyTargetStatus:"INTERPRETATION_NOT_DIRECTLY_CONFIRMED_BY_LEAF_ASSEMBLY"}));
 const viableOriginal=fateRows.filter(r=>r.time==="申"&&r.fateMatch).map(r=>r.model),viableAlternative=fateRows.filter(r=>r.time==="辰"&&r.fateMatch).map(r=>r.model);
 const status={sourceDate:p1.dateTokens,days:[{label:p1.dayLabel,value:p1.dayCount},{label:p1.secondLabel,value:p1.secondCount}],dayDifference:p1.dayCount-p1.secondCount,dayNight:[p1.daylight,p1.night],moon:{lodge:p1.moonLodge,label:p1.moonPalace},life:p3.adjacentLifePalaceContext,discVisible:p3.graphicDiscOnSurvivingPanel,bodyTarget:{value:roles.target.b,role:"CONDITIONAL_SECONDARY_INTERPRETATION"},nativeAstronomicalGenerator:"BLOCKED_NOT_RECONSTRUCTED"};
 const checks={eleven:joined.length===11,physicalSeven:joined.filter(x=>x.modern!==null).length===7,physicalSix:joined.filter(x=>x.modernMatch===true).length===6,moonRoleConflict:joined.find(x=>x.body==="月").modernMatch===false&&joined.find(x=>x.body==="月").candidateMatch===true,tenCovered:joined.filter(x=>x.candidateMatch!==null).length===10,tenConditional:joined.filter(x=>x.candidateMatch===true).length===10,firstFive:joined.filter(x=>x.firstMatch===true).length===5,missingKetu:joined.find(x=>x.body==="计").candidate===null,rahuDegreeUnknown:joined.find(x=>x.body==="罗").sourceDegree===null,originalShenPreserved:status.sourceDate[3]==="申時",originalCandidate:viableOriginal.length===1&&viableOriginal[0]==="DAY_LODGE_OPPOSITE",roleHold:status.bodyTarget.role==="CONDITIONAL_SECONDARY_INTERPRETATION"};
 return{scope:"REUSE_ASSEMBLY; stored outputs joined; no new ephemeris, no historical source upgrade",status,joined,fateRows,viableOriginal,viableAlternative,heldSameDocument:last.held,checks};
}
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
const paths={
  "leaf": "原始证据/GZ583_敦煌P4071原叶核字与位置字段分层_chatgpt.json",
  "j37": "凭证/历推J37_P4071七政黄经与申辰双时刻全球并列源证账_chatgpt.md",
  "roles": "原始证据/GZ592_敦煌命身联合与编码实际输出_chatgpt.json",
  "lodge": "原始证据/GZ1024_敦煌P4071整宿取宫与宿曜宫足末端选择及角色留出实际输出_chatgpt.json"
};
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){const input={};for(const [k,p] of Object.entries(paths)){let s=readFileSync(new URL('../'+p,import.meta.url),'utf8');input[k]=k==='j37'?s:JSON.parse(s);}const result=assemble(input);console.log(JSON.stringify(result,null,2));if(!Object.values(result.checks).every(Boolean))process.exitCode=1;}
