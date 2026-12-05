import {readFileSync} from "node:fs";
function experiment(a,b){
 const z="子丑寅卯辰巳午未申酉戌亥",tones=["土","火","水","金","木"],f=[0,1,1,2,3,4,0,1,1,2,3,4].map(x=>tones[x]);let checks=0;const ck=(v)=>{if(!v)throw Error("check "+checks);checks++};
 const rows=a.sex;ck(rows.length===60);let matrix=tones.map(()=>tones.map(()=>0)),byBranch=Array.from({length:12},()=>Array(5).fill(0));let triples=Array(5).fill(0),pairs=Array(5).fill(0),polarity=Array(5).fill(0),dateMatch=[];
 for(const row of rows){let d=tones.indexOf(row.element),j=z.indexOf(row.pillar[1]);ck(d>=0&&j===row.i%12);matrix[d][tones.indexOf(f[j])]++;byBranch[j][d]++;if(row.element===f[j])dateMatch.push(row.pillar);
 for(let s=0;s<12;s++)for(let v=0;v<12;v++)for(let e=0;e<12;e++){if(f[s]===row.element&&f[v]===row.element&&e===0)pairs[d]++;if(f[s]===row.element&&f[v]===row.element&&f[e]===row.element){triples[d]++;if((s<6)===(v<6)&&(v<6)===(e<6))polarity[d]++}}}
 ck(byBranch.every(x=>x.every(y=>y===1)));ck(dateMatch.length===12);ck(triples.reduce((a,b)=>a+b,0)===1152);ck(triples[1]===768);ck(pairs[1]===192);ck(polarity[1]===192);
 const date=b.months.find(x=>x.name==="正");let index=rows.findIndex(x=>x.pillar===date.pillar);const day=rows[(index+16)%60];ck(day.pillar==="戊午");ck(day.element==="火");ck(f[day.i%12]==="土");ck(b.feb17==="戊子");const s=8,v=2,e=1;ck([s,v,e].every(i=>f[i]==="火"));const step=(e-s+12)%12;ck(step===5);
 const j=b.models.find(x=>x.name==="jing").rows;const active=(t)=>j.find(x=>x.a<=t&&t<x.b)?.n;const off=date.offset+16;let dayHex=[active(off*80),active(off*80+79)];ck(dayHex.every(x=>x==="需"));
 const rank=[1,3,5,7,9],branchWeights=f.map(x=>rank[tones.indexOf(x)]);ck(branchWeights.reduce((a,b)=>a+b,0)===56);
 return {scope:"Frozen GZ614 day-nayin and GZ716 dates. Wind branch table from Fengjiao shu, later textual reconstruction. Uniform Cartesian counts are address counts, not historical frequency or weather validation.",checks,tones,branchTable:z.split("").map((branch,i)=>({branch,tone:f[i],half:i<6?"阳":"阴",weight:branchWeights[i]})),matrix,byBranch,dateMatch,pairs,triples,polarity,totalAddresses:60*12**3,actual:{day:day.pillar,dateOffset:off,dayTone:day.element,dayBranchTone:f[day.i%12],start:z[s],direction:z[v],stop:z[e],startToStopBranchSteps:step,halfLabels:[s,v,e].map(i=>i<6?"阳":"阴"),dayHex,second17:b.feb17},weights:{dayNayin:rows.reduce((s,x)=>s+x.n,0),branch:56}};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(load("原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json"),load("原始证据/GZ716_郎顗具名历日四分术与双卦民日读出实际输出_chatgpt.json")),null,2));
