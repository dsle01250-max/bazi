import {readFileSync} from 'node:fs';
function run(old){
const terms="雨水 春分 谷雨 小满 夏至 大暑 处暑 秋分 霜降 小雪 冬至 大寒".split(" "),Q=x=>old.q[(x+12)%12];
const models={geography:[-1,2,4,5,4,2,3,7,9,7,4,-1],military:[2,3,5,5,6,3,7,8,10,8,4,1],xuan:[-1,2,5,5,4,3,3,7,9,7,4,1],baoyou:[null,2,5,5,4,3,4,7,8,8,3,1]};
const rows=terms.map((term,i)=>({term,J:11-i,oldJ:(12-i)%12,hidden:Q(11-i)===Q((12-i)%12),offsets:Object.fromEntries(Object.entries(models).map(([k,v])=>[k,v[i]]))}));
const summaries=Object.fromEntries(Object.keys(models).map(k=>{let a=rows.filter(x=>x.offsets[k]!==null);return [k,{n:a.length,signed:a.reduce((s,x)=>s+x.offsets[k],0),abs:a.reduce((s,x)=>s+Math.abs(x.offsets[k]),0),hidden:a.filter(x=>x.hidden).reduce((s,x)=>s+Math.abs(x.offsets[k]),0),visible:a.filter(x=>!x.hidden).reduce((s,x)=>s+Math.abs(x.offsets[k]),0)}]}));
const cmp=Object.fromEntries(["geography","military","xuan"].map(k=>{let a=rows.filter(x=>x.offsets.baoyou!==null).map(x=>({term:x.term,hidden:x.hidden,d:x.offsets.baoyou-x.offsets[k]}));return [k,{n:a.length,exact:a.filter(x=>x.d===0).length,mae:a.reduce((s,x)=>s+Math.abs(x.d),0)/a.length,max:Math.max(...a.map(x=>Math.abs(x.d))),residuals:a}]}));
const monthLengths=[30,29,30,29,29,30,29,29,30,30,30,29],ord=(m,d)=>monthLengths.slice(0,m-1).reduce((a,b)=>a+b,0)+d;
const anchors=[{term:"谷雨",q:[3,18],start:[3,23],page:8,time:"卯正三刻"},{term:"处暑",q:[7,22],start:[7,26],page:16,time:"申正三刻"}].map(x=>({...x,d:ord(...x.start)-ord(...x.q)}));
const tests={year:monthLengths.reduce((a,b)=>a+b,0)===354,hidden:rows.filter(x=>x.hidden).map(x=>x.term).join()==="春分,夏至,秋分,冬至",counts:summaries.baoyou.n===11&&summaries.baoyou.abs===50,partition:Object.values(summaries).every(x=>x.abs===x.hidden+x.visible),anchors:anchors.every(x=>x.d===rows.find(r=>r.term===x.term).offsets.baoyou),negative:models.geography.filter(x=>x<0).length===2&&models.xuan.filter(x=>x<0).length===1,comparisons:cmp.geography.exact===4&&cmp.military.exact===5&&cmp.xuan.exact===7,mid:rows.filter(x=>x.offsets.baoyou!==null).every(x=>x.offsets.baoyou>0)};
for(const [k,v] of Object.entries(tests))if(!v)throw Error(k);
return {models,rows,summaries,cmp,anchors,monthLengths,tests};
}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ1000_三生五鬼共享空间锚与变爻提升及月将双投影实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
