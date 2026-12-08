import fs from 'node:fs';
function run(old){
const E=["木","火","土","金","水"],m=x=>(x%5+5)%5,d=(a,b)=>m(E.indexOf(b)-E.indexOf(a)),sig=(s,e,t)=>[d(s,e),d(s,t),d(t,e),d(t,s)],checks=[],check=(x,n)=>{if(!x)throw Error(n);checks.push(n)};
const src=[
{id:"L238 财化鬼",s:"水",e:"土",t:"火",active:"mediator",static:"enemy",effect:"财生鬼"},
{id:"L238 鬼化助气",s:"水",e:"土",t:"金",active:"enemy",static:"mediator",effect:"鬼经中介生身"},
{id:"L238 木运损气",s:"水",e:"土",t:"木",active:"mediator",static:"enemy",effect:"虽有救仍损气",extra:"多土"},
{id:"六壬人年水",s:"金",e:"火",t:"水",active:"mediator",static:"enemy",effect:"有救无咎",extra:"发用金临火、人年上水"},
{id:"L246 金制甲救戊",s:"土",e:"木",t:"金",active:"mediator",static:"enemy",effect:"有救",extra:"金可在四柱或大运"}
].map(x=>({...x,signature:sig(x.s,x.e,x.t),edge:[d(x.e,x.s),d(x.t,x.e),d(x.e,x.t),d(x.t,x.s)],directActive:d(x.active==="enemy"?x.e:x.t,x.s),oldMatches:old.saved.filter(y=>y.signature.join()===sig(x.s,x.e,x.t).join()).map(y=>y.p+" "+y.kind)}));
const rotations=src.slice(0,3).flatMap(x=>E.map((_,k)=>{const r=a=>E[m(E.indexOf(a)+k)];return {id:x.id,k,s:r(x.s),e:r(x.e),t:r(x.t),active:x.active,signature:sig(r(x.s),r(x.e),r(x.t))}}));
const modes=[];for(let stem=0;stem<2;stem++)for(let branch=0;branch<2;branch++)modes.push({stem,branch,branchPhase:branch,stemPhase:!!(stem||branch),stemFallback:!branch&&!!stem});
check(src[0].signature.join()==="3,2,1,3","wealth feeds enemy separate from old rescue patterns");
check(src[0].oldMatches.length===0,"new signature absent from seven frozen triangles");
check(src[1].signature.join()==="3,4,4,1"&&src[1].oldMatches.length===2,"nourishment reuses two frozen paths");
check(src[2].signature.join()===old.rescue.signature.join()&&src[2].oldMatches.length===5,"wood control matches old Liuren rescue");
check(src[2].signature.join()===src[3].signature.join()&&src[2].effect!==src[3].effect,"same triangle different explicit scope and outcome");
check(src[4].signature.join()===src[3].signature.join(),"year protection control triangle same signature");
check(src[0].directActive===3&&src[1].directActive===2&&src[2].directActive===4,"active role direct relations wealth enemy drainage");
check(rotations.every(x=>x.signature.join()===src.find(y=>y.id===x.id).signature.join()),"15 rotations preserve signatures only");
check(new Set(rotations.map(x=>[x.s,x.e,x.t,x.active].join())).size===15,"15 distinct typed paths");
check(modes.filter(x=>Boolean(x.branchPhase)!==x.stemPhase).length===1,"phase-specific stem inclusion changes one formal presence combination");
check(modes.filter(x=>x.stemFallback).length===1,"L248 fallback triggers on missing branch plus present stem");
check(modes.find(x=>x.stem===1&&x.branch===0).branchPhase===0&&modes.find(x=>x.stem===1&&x.branch===0).stemFallback,"scope collision not global contradiction");
return {round:"GZ979",scope:"Frozen GZ926 signatures; role-specific source examples and formal rotations, not historical attainability. Stem/branch booleans diagnose inclusion only, not final fortunes. L246 source availability separate. active/static are algebraic comparison labels; only the first three refer to actual natal vs luck provenance; Liuren and L246 have independent address types.",checks,src,rotations,modes};}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync("原始证据/GZ926_天官作用层与行年救助及前后五将对称实际输出_chatgpt.json",'utf8'))),null,2));
