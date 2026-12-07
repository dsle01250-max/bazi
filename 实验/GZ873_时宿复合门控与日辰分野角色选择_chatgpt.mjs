// GZ873 standalone; frozen GZ872 3b85d87ac2ddce041e187ac527c393683586367b
import {readFileSync} from 'node:fs';
function experiment(d){
const pair=(a,b)=>[a,b].sort().join("+"),combo={"Agni+Vayu":"mix:Agni+Vayu","Indra+Varuna":"mix:Indra+Varuna"};
const gates=d.priority.map(r=>({...r,newOutput:r.result??combo[pair(r.time,r.star)]??null,kind:r.result?(r.time===r.star?"same":"timePriority"):combo[pair(r.time,r.star)]?"mixed":"unknown"}));
const stems="甲乙丙丁戊己庚辛壬癸".split(""),branches="子丑寅卯辰巳午未申酉戌亥".split("");
const S=["齐","海外/东夷","楚","江淮/南蛮/海岱","韩/魏/中州/河/济","韩/魏","秦","华山以西/西夷","燕/赵/魏","常山以北/北夷/燕/赵"].map(x=>x.split("/"));
const B=["周","翟/魏/辽东","楚/赵","郑","晋/邯郸/赵","卫","秦","中山/梁/宋","齐/晋/魏","鲁","赵/吴/越","燕/代"].map(x=>x.split("/"));
const KS=["齐","东海","楚","南蛮","魏","韩","秦","西夷","燕","北夷"],KB=["周","翟","赵","郑","晋","卫","秦","中山","齐","鲁","赵","燕"];
const m=["周","徐","荆","郑","晋","卫","秦","宋","齐","鲁","吴/越","燕/赵"].map(x=>x.split("/"));
const read=(kind,x)=>kind==="stem"?S[stems.indexOf(x)]:B[branches.indexOf(x)];
const literalExample=[{role:"年干",kind:"stem",x:"丙",printed:["楚"]},{role:"年支",kind:"branch",x:"辰",printed:["晋"]},{role:"月",kind:"branch",x:"申",printed:["晋","魏"]},{role:"日干",kind:"stem",x:"丁",printed:["江淮","南蛮"]},{role:"日支",kind:"branch",x:"卯",printed:["郑"]},{role:"时",kind:"branch",x:"午",printed:["秦"]},{role:"地",kind:"branch",x:"未",printed:["中山","梁","宋"]}].map(r=>({...r,full:read(r.kind,r.x)}));
const unique=a=>[...new Set(a)];
const table=[...stems.map((x,i)=>({x,kind:"stem",a:S[i],b:KS[i]})),...branches.map((x,i)=>({x,kind:"branch",a:B[i],b:KB[i]}))].map(r=>({...r,contained:r.a.includes(r.b),same:r.a.length===1&&r.a[0]===r.b}));
const months=m.map((a,i)=>({month:i+1,branch:branches[(i+2)%12],monthSet:a,branchSet:B[(i+2)%12],intersection:a.filter(x=>B[(i+2)%12].includes(x))}));
const stats={gateKinds:Object.fromEntries(["same","timePriority","mixed","unknown"].map(k=>[k,gates.filter(r=>r.kind===k).length])),known:gates.filter(r=>r.newOutput!==null).length,sourceSubset:table.filter(r=>r.contained).length,sourceExact:table.filter(r=>r.same).length,examplePrinted:unique(literalExample.flatMap(r=>r.printed)),exampleFull:unique(literalExample.flatMap(r=>r.full)),monthOverlap:months.filter(r=>r.intersection.length).length,monthExact:months.filter(r=>r.monthSet.length===r.branchSet.length&&r.monthSet.every(x=>r.branchSet.includes(x))).length};
const checks={known12:stats.known===12,kind4444:Object.values(stats.gateKinds).every(x=>x===4),old8Preserved:gates.filter(r=>r.result).length===8&&gates.every(r=>!r.result||r.result===r.newOutput),mixedSym:gates.filter(r=>r.kind==="mixed").every(r=>gates.find(s=>s.time===r.star&&s.star===r.time).newOutput===r.newOutput),unknown4:gates.filter(r=>r.newOutput===null).length===4,all22:table.length===22,subset21:stats.sourceSubset===21,exact8:stats.sourceExact===8,exampleSubset:literalExample.every(r=>r.printed.every(x=>r.full.includes(x))),example10:stats.examplePrinted.length===10,example14:stats.exampleFull.length===14,monthsNoOverlap:stats.monthOverlap===0};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"BS mixed output according to Kern/Iyer, time priority conditional commentary reading. Chinese regional literal tokens, not equivalence of historical geography. Month comparison holds 寅-first nominal branch only; no epoch alignment. Textual historical omen rules, not scientific prediction.",gates,table,months,literalExample,stats,checks}
}
console.log(JSON.stringify(experiment(JSON.parse(readFileSync(new URL('../原始证据/GZ872_四神宿群与四方隅土及双输入门控实际输出_chatgpt.json',import.meta.url),'utf8'))),null,2));
