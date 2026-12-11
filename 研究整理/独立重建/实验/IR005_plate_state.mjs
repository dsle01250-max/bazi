import {readFileSync} from 'node:fs';
function run(x){
const ring=x.mirrored.map(r=>r.p),mod=k=>(k%8+8)%8,shift=(p,k)=>ring[mod(ring.indexOf(p)+k)];
const fields=['open','skyBing','earthBing','ren','relative','raw'];
const rows=[];for(let s=0;s<8;s++)for(let g=0;g<8;g++)for(const mode of ['outer','centerHosted']){
const row={s,g,mode,relative:mod(g-s),raw:mode==='outer'?shift(3,s):5};
for(const p of x.placements){const k=p.kind==='gate'?g:p.kind==='star'?s:0;row[{'开门':'open','天丙':'skyBing','地丙':'earthBing','天任':'ren'}[p.field]]=shift(p.from,k)}
rows.push(row)}
function groups(fs){const m=new Map;for(const r of rows){const k=JSON.stringify(fs.map(f=>r[f]));if(!m.has(k))m.set(k,[]);m.get(k).push(r)}return m}
function stats(fs){const m=groups(fs);return {fields:fs,keys:m.size,max:Math.max(...[...m.values()].map(a=>a.length)),ambiguous:[...m.values()].filter(a=>a.length>1).length,uniquePhysical:[...m.values()].filter(a=>new Set(a.map(r=>r.s+','+r.g)).size===1).length}}
const tests=[['relative'],['open'],['skyBing','ren'],['open','skyBing','earthBing','ren'],['open','relative'],['skyBing','relative'],['open','skyBing','raw'],fields].map(stats);
const min=[];for(let n=0;n<=fields.length;n++)for(let k=0;k<2**fields.length;k++){const f=fields.filter((_,i)=>k>>i&1);if(f.length!==n||min.some(a=>a.every(q=>f.includes(q))))continue;if(groups(f).size===rows.length)min.push(f)}
const actual=rows.filter(r=>x.placements.every(p=>r[{'开门':'open','天丙':'skyBing','地丙':'earthBing','天任':'ren'}[p.field]]===p.p));
const raw3=actual.filter(r=>r.raw===x.cases[3].src.v);
const interventions=[];for(let s=0;s<8;s++)for(let g=0;g<8;g++){interventions.push({s,g,commonRelativeUnchanged:mod(g+1-s-1)===mod(g-s),starOnlyChanges:mod(g-s-1)!==mod(g-s),gateOnlyChanges:mod(g+1-s)!==mod(g-s)})}
const checks=[rows.length===128,tests[0].keys===8,tests[0].max===16,tests[2].keys===8,tests[3].keys===64,tests[3].max===2,tests[4].keys===64,tests[6].keys===128,actual.length===2,raw3.length===1,actual.every(r=>r.s===0&&r.g===2),interventions.every(r=>r.commonRelativeUnchanged&&r.starOnlyChanges&&r.gateOnlyChanges)];
if(checks.some(v=>!v))throw Error(JSON.stringify(checks));return {scope:'synthetic ring configurations and alternative raw addresses, not 128 valid historical layouts',ring,tests,min,actual,raw3,interventions,assertions:checks.length};
}
const x=JSON.parse(readFileSync("原始证据/GZ802_景祐三层式盘附录年代与丙寅日双盘复装及神盘反向实际输出_chatgpt.json",'utf8'));console.log(JSON.stringify(run(x),null,2));
