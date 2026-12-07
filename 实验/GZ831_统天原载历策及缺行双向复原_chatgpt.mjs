import fs from 'node:fs';
const o=JSON.parse(fs.readFileSync(new URL('../原始证据/GZ831_统天赤道等宫与纪元宿内比例及连续转换实际输出_chatgpt.json',import.meta.url),'utf8'));
const step=2*15.2191,arr=o.stats.neighborRedSteps;
const v={source:"宋史四库卷84 L306–309 历策15.2191，倍之为30.4382",step,normalizedSteps:arr,exact:arr.filter(v=>Math.abs(v-step)<1e-9).length,exceptions:arr.map((v,i)=>({i,v,delta:v-step})).filter(v=>Math.abs(v.delta)>1e-9),missingSiFromWu:o.rows[7].redAbs+step-o.inputs.r.slice(0,18).reduce((s,v)=>s+v,0),missingSiFromChen:o.rows[9].redAbs-step-o.inputs.r.slice(0,18).reduce((s,v)=>s+v,0),checks:[arr.length===10,arr.filter(v=>Math.abs(v-step)<1e-9).length===9]};
if(!v.checks.every(Boolean))throw Error('step');console.log(JSON.stringify(v,null,2));
