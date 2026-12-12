// IR097: normalized Daji jing sequence; 8th month has prose ordinal uncertainty.
const L="昴畢觜參井鬼柳星張翼軫角亢氐房心尾箕斗牛女虛危室壁奎婁胃",mod=(x,n)=>(x%n+n)%n;
const textRows={
8:["胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐","房 心 尾 箕 斗 牛 女 虛 危 室 壁 奎 婁 胃 昴"],
9:["畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心","尾 箕 斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜"],
10:["參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕","斗 牛 女虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼"],
11:["柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕 斗 牛 女","虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星"],
12:["張 翼 軫 角 亢 氐 房 心 尾 箕 斗 牛 女 虛 危","室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼"],
1:["軫 角 亢 氐 房 心 尾 箕 斗 牛 女 虛 危 室 壁","奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角"],
2:["亢 氐 房 心 尾 箕 斗 牛 女 虛 危 室 壁 奎 婁","胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐"],
3:["房 心 尾 箕 斗 牛 女 虛 危 室 壁 奎 婁 胃 昴","畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心"],
4:["尾 箕 斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜","參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕"],
5:["斗 牛女 虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼","柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕 斗 牛 女"],
6:["虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星","張 翼 軫 角 亢 氐 房 心 尾 箕 斗 牛女 虛 危 室"],
7:["壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫","角 亢 氐 房 心 尾 箕 斗 牛女 虛 危 室 壁 奎 婁"]};
const rows=[];let z=27;const l27=L.replace("牛","");
for(let k=0;k<12;k++){const m=(7+k)%12+1;const cells=textRows[m].join(" ").split(" ");if(cells.length!==30)throw Error(m);
for(let i=0;i<30;i++){const n=k*30+i,o=cells[i],expanded=Array.from(o,(_,j)=>L[mod(z+j,28)]).join("");
const u=Array.from({length:Math.floor((n+1)*364/360)-Math.floor(n*364/360)},(_,j)=>L[mod(27+Math.floor(n*364/360)+j,28)]).join("");
rows.push({m,half:i<15?"黑":"白",day:i%15+1,n,observed:o,expanded,free28:L[mod(27+n,28)],free27:l27[mod(26+n,27)],uniform364:u,normalizedProse:m===8});z+=o.length;}}
const score=(subset,key)=>subset.filter(r=>r.observed===r[key]).length;
const keys=["expanded","free28","free27","uniform364"];
const strict=rows.filter(r=>!r.normalizedProse),multi=rows.filter(r=>r.observed.length===2);
const counts=Object.fromEntries(Array.from(L,s=>[s,rows.reduce((a,r)=>a+Array.from(r.observed).filter(x=>x===s).length,0)]));
const out={scope:"textual sequence audit; 8th month prose normalized, double cells supplied by text, not blind predictor or astronomical ephemeris",textRows,summary:{slots:rows.length,explicitSlots:strict.length,labels:z-27,closure:mod(z,28)===27,counts,score360:Object.fromEntries(keys.map(k=>[k,score(rows,k)])),score330:Object.fromEntries(keys.map(k=>[k,score(strict,k)]))},multi,spacing:multi.map((r,i)=>mod(multi[(i+1)%multi.length].n-r.n,360)),case930:{civilMonth:9,civilDay:9,black:rows.find(r=>r.m===9&&r.half==="黑"&&r.day===9).observed,white:rows.find(r=>r.m===9&&r.half==="白"&&r.day===9).observed,sourceMoon:"翼",sourceDayLodge:"房",sourceFatePalace:"天蝎",mappingBlackToCivil:"hypothesis, not established",actualModern:"see separate Python stdout"},rows};
if(out.summary.labels!==364||!out.summary.closure||out.summary.score330.expanded!==330||multi.length!==4||Object.values(counts).some(x=>x!==13))throw Error("closure or source mismatch");
console.log(JSON.stringify(out,null,2));