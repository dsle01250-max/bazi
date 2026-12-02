// GZ508 graph audit. Node.js. Read sibling repo CSVs. No historical claims implied.
// Strict pass is intentionally limited to inherited formal status plus strictly ready inputs.
// Candidate readiness permits inherited hypotheses/proxies; does not pass original reconstruction.
const fs=require('fs'),path=require('path');
const base=path.resolve(__dirname,'..','问题树');
function rows(name){return fs.readFileSync(path.join(base,name),'utf8').trim().split(/\r?\n/).map(l=>[...l.matchAll(/"((?:[^"]|"")*)"/g)].map(x=>x[1].replaceAll('""','"')))}
const parents=rows('GZ507_全体系转换接口审计矩阵_chatgpt.csv').slice(1);
const leaves=rows('GZ508_106父节点原子候选拆解_v1_chatgpt.csv').slice(1);
const p=new Set(parents.map(r=>r[0]));if(p.size!==106||leaves.length!==290||new Set(leaves.map(r=>r[0])).size!==290||new Set(leaves.map(r=>r[1])).size!==106||leaves.some(r=>!p.has(r[1])||r.slice(2,6).some(x=>!x)))throw Error('leaf contract');
const ns=rows('GZ508_仪天主线及命宫藏干依赖图_chatgpt.csv').slice(1).map(r=>({id:r[0],area:r[1],deps:r[3]?r[3].split(';'):[],status:r[6]}));
const by=Object.fromEntries(ns.map(n=>[n.id,n]));const seen=new Set(),active=new Set(),order=[];
function visit(id){if(!by[id])throw Error('missing '+id);if(active.has(id))throw Error('cycle '+id);if(seen.has(id))return;active.add(id);for(let d of by[id].deps)visit(d);active.delete(id);seen.add(id);order.push(id)}
for(let n of ns)visit(n.id);
const strict=new Set(),candidate=new Set();for(let id of order){let n=by[id];if(n.status==='INHERITED_FORMAL'&&n.deps.every(d=>strict.has(d)))strict.add(id);if(['INHERITED_FORMAL','INHERITED_CANDIDATE','MODEL_PROXY'].includes(n.status)&&n.deps.every(d=>candidate.has(d)))candidate.add(id)}
function roots(id,accept){if(accept.has(id))return [];let r=by[id].deps.filter(d=>!accept.has(d)).flatMap(d=>roots(d,accept));return [...new Set(r.length?r:[id])]}
console.log({parents:p.size,leaves:leaves.length,nodes:ns.length,edges:ns.reduce((a,n)=>a+n.deps.length,0),strict:[...strict],candidate:[...candidate],frontier:['I46','M10','H07'].map(id=>[id,roots(id,candidate)])});
// Mutation negative controls: remove an upstream or insert a back edge; both must reject.
function check(graph){let visiting=new Set(),done=new Set();function v(id){if(!graph[id])throw Error('missing');if(visiting.has(id))throw Error('cycle');if(done.has(id))return;visiting.add(id);for(let d of graph[id].deps)v(d);visiting.delete(id);done.add(id)}for(let id in graph)v(id)}
for(let mode of ['missing','cycle']){const g=JSON.parse(JSON.stringify(by));if(mode==='missing')delete g.I01;else g.I01.deps.push('I46');let caught=false;try{check(g)}catch(e){caught=true}if(!caught)throw Error('negative control failed '+mode)}
console.log('negative controls passed');
