import {readFileSync} from "node:fs";
function experiment(a,b,c,d){
 let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},mod=(x,n)=>(x%n+n)%n,z="子丑寅卯辰巳午未申酉戌亥";
 const groups=["乾 姤 遯 否 观 剥 晋 大有","震 豫 解 恒 升 井 大过 随","坎 节 屯 既济 革 丰 明夷 师","艮 贲 大畜 损 睽 履 中孚 渐","坤 复 临 泰 大壮 夬 需 比","巽 小畜 家人 益 无妄 噬嗑 颐 蛊","离 旅 鼎 未济 蒙 涣 讼 同人","兑 困 萃 咸 蹇 谦 小过 归妹"].map(x=>x.split(" "));
 const positions=[6,1,2,3,4,5,4,3],mask=[0,1,3,7,15,31,23,16];const hex=Object.fromEntries(b.hex.map(h=>[h.name,h]));
 const ji={};for(let g of groups){const base=hex[g[0]].bits;g.forEach((n,i)=>{let h=hex[n];ck(h.bits===[...base].map((v,j)=>String(Number(v)^((mask[i]>>j)&1))).join(""));const seq=d.raw[h.lower].slice(0,3)+d.raw[h.upper].slice(3),pos=positions[i];ji[n]={palace:g[0],index:i,position:pos,najia:seq,world:seq[pos-1]};});}ck(Object.keys(ji).length===64);
 let rows=a.rows.flatMap((row,i)=>row.names.map((name,j)=>{let x=ji[name],initial=row.printedStarts[j],world=row.world[j],shift=z.indexOf(world)-z.indexOf(initial),forward=z[mod(z.indexOf(initial)+2*(x.position-1),12)],reverse=z[mod(z.indexOf(initial)-2*(x.position-1),12)],gao=c.rows[i].addr.find(y=>y.name===name&&y.line===x.position).branch;let plus=c.rows[i].steps[j]===2?forward:reverse;return {year:i+1,name,...x,initial,printedWorld:world,gao,forward,reverse,printedDirection:plus,parityPossible:mod(shift,2)===0};}));
 const models=["world","gao","forward","reverse","printedDirection"].map(k=>({name:k,hits:rows.filter(r=>r[k]===r.printedWorld).length}));const any=rows.filter(r=>r.forward===r.printedWorld||r.reverse===r.printedWorld).length;
 const parity=rows.filter(r=>r.parityPossible).length;
 const offsets=[];for(let k of ["world","gao","printedDirection"])for(let s of [1,-1])for(let off=0;off<12;off++){offsets.push({k,s,off,hits:rows.filter(r=>mod(s*z.indexOf(r[k])+off,12)===z.indexOf(r.printedWorld)).length})}
 const mismatches=rows.filter(r=>r.world!==r.printedWorld);const initialMatches=rows.filter(r=>r.najia[0]===r.initial).length;const both=rows.filter(r=>r.najia[0]===r.initial&&r.world===r.printedWorld).length;
 const seasons="丑辰未戌",soil={printed:rows.filter(r=>seasons.includes(r.printedWorld)).length,jing:rows.filter(r=>seasons.includes(r.world)).length,intersection:rows.filter(r=>seasons.includes(r.world)&&seasons.includes(r.printedWorld)).length};
 const hist={};for(let r of rows){let k=r.position;hist[k]??={count:0,jing:0,gao:0};hist[k].count++;hist[k].jing+=+(r.world===r.printedWorld);hist[k].gao+=+(r.gao===r.printedWorld);}
 ck(rows.length===64);ck(any<=parity);ck(rows.find(r=>r.name==="乾").world==="戌"&&rows.find(r=>r.name==="坤").world==="酉");ck(models.every(x=>x.hits<=64));ck(Object.values(hist).reduce((s,x)=>s+x.count,0)===64);
 return {scope:"Received electronic world-month table vs Jing palace sequence and frozen GZ710 Najia branch table. World-line index conventional from palace sequence; no historical date anchoring or divination.",checks,rows,models,any,parity,offsets,best: Object.fromEntries(["world","gao","printedDirection"].map(k=>[k,Math.max(...offsets.filter(x=>x.k===k).map(x=>x.hits))])),initialMatches,both,soil,hist,mismatches};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ727_稽览图折轨三十二行原表与双权重日读实际输出_chatgpt.json","原始证据/GZ725_主岁卦逐对析权与贞辰顺逆竞争实际输出_chatgpt.json","原始证据/GZ726_主岁卦岁序流转与卦气贞辰双地址反证实际输出_chatgpt.json","原始证据/GZ710_纳甲四十八实爻十二虚位与九十筹加权反证实际输出_chatgpt.json"].map(load)),null,2));
