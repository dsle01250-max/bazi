import {readFileSync} from 'node:fs';
function run(input){
 const raw=[
 ["辰戌","壬","太角初 少徵 太宫 少商 太羽终"],["辰戌","戊","太徵 少宫 太商 少羽终 少角初"],["辰戌","甲","太宫 少商 太羽终 太角初 少徵"],["辰戌","庚","太商 少羽终 少角初 太徵 少宫"],["辰戌","丙","太羽终 太角初 少徵 太宫 少商"],
 ["卯酉","丁","少角初 太徵 少宫 太商 少羽终"],["卯酉","癸","少徵 太宫 少商 太羽终 太角初"],["卯酉","己","少宫 太商 少羽终 少角初 太徵"],["卯酉","乙","少商 太羽终 太角初 少徵 太宫"],["卯酉","辛","少羽终 少角初 太徵 少宫 太商"],
 ["寅申","壬","太角初 少徵 太宫 少商 太羽终"],["寅申","戊","太徵 少宫 太商 少羽终 少角初"],["寅申","甲","太宫 少商 太羽终 太角初 少徵"],["寅申","庚","太商 少羽终 少角初 太徵 少宫"],["寅申","丙","太羽终 太角初 少徵 太宫 少商"],
 ["丑未","丁","少角初 太徵 少宫 太商 少羽终"],["丑未","癸","少徵 太宫 少商 太羽终 太角初"],["丑未","己","少宫 太商 少羽终 少角初 太徵"],["丑未","乙","少商 太羽终 太角初 少徵 太宫"],["丑未","辛","少羽终 少角初 太徵 少宫 太商"],
 ["子午","壬","太角初 少徵 太宫 少商 太羽终"],["子午","戊","太徵 少宫 太商 少羽终 少角初"],["子午","甲","太宫 少商 太羽终 太角初 少徵"],["子午","庚","太商 少羽终 少角初 太徵 少宫"],["子午","丙","太羽终 太角初 少徵 太宫 少商"],
 ["巳亥","丁","少角初 太徵 少宫 太商 少羽终"],["巳亥","癸","少徵 太宫 少商 太羽终 太角初"],["巳亥","己","少宫 太商 少羽终 少角初 太徵"],["巳亥","乙","少商 太羽终 太角初 少徵 太宫"],["巳亥","辛","少羽终 少角初 太徵 少宫 太商"]];
 const E="木火土金水",note="角徵宫商羽",map=Object.fromEntries([...note].map((x,i)=>[x,E[i]]));
 const years=raw.flatMap(([branches,s,seq],i)=>[...branches].map(b=>{
 const y=input.years.find(x=>x.year===s+b),a=seq.split(" ").map(x=>({e:map[x[1]],tone:x[0],mark:x[2]||""})),main=[...E].map((e,j)=>({e,tone:y.main[j]}));
 const direct=y.direct.map(x=>({e:x[1],tone:x[2]})),minus=y.minus.map(x=>({e:x[1],tone:x[2]})),plus=y.plus.map(x=>({e:x[1],tone:x[2]})),r=E.indexOf(y.yearYun),rot=Array.from({length:5},(_,j)=>main[(r+j)%5]);
 const models={direct,minus,plus,rotatedMain:rot,fixedMain:main};
 const scores=Object.fromEntries(Object.entries(models).map(([k,v])=>[k,{elements:v.filter((x,i)=>x.e===a[i].e).length,joint:v.filter((x,i)=>x.e===a[i].e&&x.tone===a[i].tone).length}]));
 return {year:y.year,sourceRow:i,raw:a,models,scores,initial:a.findIndex(x=>x.mark==="初"),terminal:a.findIndex(x=>x.mark==="终")};
 }));
 const totals=Object.fromEntries(Object.keys(years[0].models).map(k=>[k,{elements:years.reduce((s,x)=>s+x.scores[k].elements,0),joint:years.reduce((s,x)=>s+x.scores[k].joint,0),whole:years.filter(x=>x.scores[k].joint===5).length}]));
 const disasterRaw=[["乙丑","乙未",7],["丁卯","丁酉",3],["己巳","己亥",5],["辛未","辛丑",1],["癸酉","癸卯",9],["乙亥","乙巳",7],["丁丑","丁未",3],["己卯","己酉",5],["辛巳","辛亥",1],["癸未","癸丑",9],["乙酉","乙卯",7],["丁亥","丁巳",3],["己丑","己未",5],["辛卯","辛酉",1],["癸巳","癸亥",9]];
 const luo={木:3,火:9,土:5,金:7,水:1},he={木:3,火:2,土:5,金:4,水:1};
 const disaster=disasterRaw.flatMap(([a,b,p])=>[a,b].map(year=>{let y=input.years.find(x=>x.year===year);return {year,element:y.yearYun,source:p,luo:luo[y.yearYun],he:he[y.yearYun],tone:y.expectedTone}}));
 const dscore={luo:disaster.filter(x=>x.source===x.luo).length,he:disaster.filter(x=>x.source===x.he).length,central:disaster.filter(x=>x.source===5).length};
 const assert={rows:raw.length===30&&years.length===60&&new Set(years.map(x=>x.year)).size===60,allElements:totals.direct.elements===300&&totals.rotatedMain.elements===300,rotated:totals.rotatedMain.joint===300,direct:totals.direct.joint===180&&totals.direct.whole===12,offset:totals.minus.elements===0&&totals.plus.elements===0,markers:years.every(x=>x.raw[x.initial].e==="木"&&x.raw[x.terminal].e==="水"),wrap:years.every(x=>x.raw.every((r,j)=>(r.tone!==x.models.direct[j].tone)===(x.initial>0&&j>=x.initial))),disaster:disaster.length===30&&new Set(disaster.map(x=>x.year)).size===30&&disaster.every(x=>x.tone==="少"),palaces:dscore.luo===30&&dscore.he===18&&dscore.central===6};
 return {scope:"WUGUO received electronic text, 30 paired rows; 60 expanded formal years not independent observations. Simplified Tai/ Shao and note glyphs; 初正 normalized to 初; no change in tones. Wu commentary is separately attributed, not merged. Reuse GZ637 actual outputs. Disaster-palace labels are historical symbolic outputs, not medical or disaster predictions.",raw,years,totals,disasterRaw,disaster,dscore,assert};
}
const input=JSON.parse(readFileSync(new URL("../原始证据/GZ637_五运六气寄土与客运实际输出_chatgpt.json",import.meta.url),'utf8'));const out=run(input);if(!Object.values(out.assert).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
