import {readFileSync} from "node:fs";
function experiment(a,b){
 const rows=a.sex,z="子丑寅卯辰巳午未申酉戌亥",tones=["土","火","水","金","木"],mod=(x,n)=>(x%n+n)%n;let checks=0;const ck=(x)=>{if(!x)throw Error("check "+checks);checks++};
 const named={金:["乙丑","乙未","庚辰","庚戌"],水:["壬辰","壬戌","丁未","丁丑"],土:["丙戌","丙辰","辛未","辛丑"]};const earth="丑辰未戌",list=Object.values(named).flat();
 const candidate=rows.filter(x=>earth.includes(x.pillar[1])&&["金","水","土"].includes(x.element));ck(candidate.length===12);ck(candidate.every(x=>named[x.element].includes(x.pillar)));ck(list.every(x=>candidate.some(y=>y.pillar===x)));
 const allEarth=rows.filter(x=>earth.includes(x.pillar[1]));ck(allEarth.length===20);
 let phases=[];for(let phase=0;phase<60;phase++){
 let seasons=[],intersection=0,count=0;
 for(let s=0;s<4;s++){let aCount=0,tCount=0,hit=0;for(let j=0;j<90;j++){let row=rows[mod(phase+90*s+j,60)],sel=list.includes(row.pillar);if(sel)aCount++;if(j>=72){tCount++;if(sel)hit++;}}seasons.push({aCount,tCount,hit});intersection+=hit;count+=aCount;}
 ck(count===72);ck(seasons.every(x=>x.tCount===18));phases.push({phase,seasons,intersection,count,symmetricDifference:144-2*intersection});
 }
 const minmax=v=>[Math.min(...v),Math.max(...v)];
 const pairs=["申子","亥卯","寅午","巳酉","辰未","戌丑"],map=Array(12).fill(-1);pairs.forEach((pair,i)=>[...pair].forEach(x=>map[z.indexOf(x)]=i));ck(map.every(x=>x>=0));
 let emMate=Array(12);pairs.forEach(pair=>{const [x,y]=[...pair].map(k=>z.indexOf(k));emMate[x]=y;emMate[y]=x;});
 const components=[];let seen=new Set();for(let i=0;i<12;i++)if(!seen.has(i)){const stack=[i],comp=[];while(stack.length){const j=stack.pop();if(seen.has(j))continue;seen.add(j);comp.push(z[j]);stack.push((j+6)%12,emMate[j]);}components.push(comp.sort((x,y)=>z.indexOf(x)-z.indexOf(y)));}ck(components.length===3&&components.every(x=>x.length===4));
 const matrix=Array.from({length:6},()=>Array(6).fill(0));for(let i=0;i<12;i++){matrix[i%6][map[i]]++;ck(map[i]!==map[(i+6)%12]);}ck(matrix.every(row=>row.filter(x=>x===1).length===2));
 const lunar=[{day:3,gua:"震",stem:"庚"},{day:8,gua:"兑",stem:"丁"},{day:15,gua:"乾",stem:"甲"},{day:16,gua:"巽",stem:"辛"},{day:23,gua:"艮",stem:"丙"},{day:30,gua:"坤",stem:"乙"}];const roots=b.six.map(x=>({gua:x.trigram.replace("離","离").replace("兌","兑"),stem:x.root}));
 let common=lunar.filter(x=>roots.some(y=>y.gua===x.gua&&y.stem===x.stem));ck(common.length===4);let central=roots.filter(x=>!common.some(y=>y.gua===x.gua));ck(central.map(x=>x.stem).join("")==="戊己");
 let nominal=[];for(let L of [29,30]){const marks=lunar.map(x=>x.day===30?L:x.day);const gaps=marks.map((x,i)=>i===marks.length-1?marks[0]+L-x:marks[i+1]-x);ck(gaps.reduce((s,x)=>s+x,0)===L);nominal.push({L,marks,gaps,uniformFive:gaps.filter(x=>x===5).length});}
 return {scope:"Historical calendar and symbolic partitions only; nominal 360-day control, not a historical almanac or weather model.",checks,named,selected:candidate.map(x=>({pillar:x.pillar,i:x.i,element:x.element})),allEarth:allEarth.map(x=>({pillar:x.pillar,element:x.element})),nominal:{phases,intersectionRange:minmax(phases.map(x=>x.intersection)),seasonCountRange:minmax(phases.flatMap(x=>x.seasons.map(y=>y.aCount))),seasonHitRange:minmax(phases.flatMap(x=>x.seasons.map(y=>y.hit))),symmetricDifferenceRange:minmax(phases.map(x=>x.symmetricDifference))},emotionPairs:pairs,components,matrix,lunar,roots,common,central,nominalLunar:nominal};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(load("原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json"),load("原始证据/GZ718_风角六属五音压缩与时方复合门控实际输出_chatgpt.json")),null,2));
