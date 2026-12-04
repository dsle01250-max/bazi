import {readFileSync} from 'node:fs';
const read=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(a,b,c){
 const mod=(x,n)=>((x%n)+n)%n;
 const range=n=>Array.from({length:n},(_,i)=>i);
 const old=b.days.map(x=>x.macro==="土");
 const target=range(360).map(d=>d%90>=66&&d%90<84);
 const half=range(360).map(d=>d%90>=66&&d%90<75?"前九":d%90>=75&&d%90<84?"后九":"非土");
 const compare=(x,y)=>({same:x.filter((v,i)=>v===y[i]).length,overlap:x.filter((v,i)=>v&&y[i]).length,a:x.filter(Boolean).length,b:y.filter(Boolean).length});
 const segments=range(4).map(s=>({season:s,oldStart:90*s+72,oldEnd:90*s+89,newStart:90*s+66,newEnd:90*s+83,midQi:90*s+75,oldVsNew:compare(old.slice(s*90,s*90+90),target.slice(s*90,s*90+90))}));
 const old90=old.slice(0,90),new90=target.slice(0,90);
 const grids=range(9).map(phase=>{
   const blocks=range(10).map(k=>range(9).map(j=>mod(phase+9*k+j,90)));
   const assess=mask=>{
     const scores=blocks.map((ds,k)=>({k,soil:ds.filter(d=>mask[d]).length})),sorted=scores.slice().sort((x,y)=>y.soil-x.soil||x.k-y.k);
     const best=sorted[0].soil+sorted[1].soil;
     return {scores,mixed:scores.filter(x=>x.soil>0&&x.soil<9).length,bestOverlap:best,bestMatch:54+2*best,bestBlocks:sorted.slice(0,2).map(x=>x.k)};
   };
   return {phase,tail:assess(old90),middle:assess(new90)};
 });
 const literalStems=range(10).map(start=>{
  const stems=range(90).map(d=>mod(d+start,10)),mask=stems.map(g=>g===4||g===5);
  return {start,wu:stems.filter(x=>x===4).length,ji:stems.filter(x=>x===5).length,tail:compare(mask,old90),middle:compare(mask,new90),middleWu:stems.filter((x,i)=>x===4&&new90[i]).length,middleJi:stems.filter((x,i)=>x===5&&new90[i]).length};
 });
 // Solstices at nominal day 135 and 315 from Lichun 0. Center polarity determined by source; two nine-day halves are not asserted to differ in source.
 const polarity=range(4).map(s=>{const before=s*90+66,after=s*90+75;const yin=d=>d>=135&&d<315;return {s,before:yin(before)?"阴":"阳",after:yin(after)?"阴":"阳",centerPalace:5,companion:yin(before)?2:8};});
 const route= c.labels.flatMap(x=>Array(9).fill(x==="土")); // verify labels explicitly via old target and route.
 const routeCounts=route.filter(Boolean).length;
 const routeMask=routeCounts===18?route:c.route.flatMap(x=>Array(9).fill(x===5));
 const routeScores=range(90).flatMap(o=>[1,-1].map(dir=>({o,dir,...compare(routeMask.map((_,d)=>routeMask[mod(o+dir*d,90)]),new90)})));
 const routeBest=Math.max(...routeScores.map(x=>x.same));
 const stemBounds={tailMin:Math.min(...literalStems.map(x=>x.tail.overlap)),tailMax:Math.max(...literalStems.map(x=>x.tail.overlap)),middleMin:Math.min(...literalStems.map(x=>x.middle.overlap)),middleMax:Math.max(...literalStems.map(x=>x.middle.overlap))};
 const bestJoint=Math.max(...grids.map(x=>x.tail.bestMatch+x.middle.bestMatch));
 const example={coldDew:2,frost:17,before:range(9).map(i=>8+i),after:range(9).map(i=>17+i),tailForIdeal30:range(18).map(i=>14+i),note:"ideal 30-day month beginning on civil day 2; end-season tail day14..31; 6-day difference from source day8..25."};
 const assertions={oldLattice:a.lattice.length===40&&old.length===360&&old.filter(Boolean).length===72,oldTail:old.every((v,i)=>v===(i%90>=72)),newSoil72:target.filter(Boolean).length===72,halves36:half.filter(x=>x==="前九").length===36&&half.filter(x=>x==="后九").length===36,oldNewOverlap48:compare(old,target).overlap===48&&compare(old,target).same===312,grid0:grids[0].tail.bestMatch===90&&grids[0].middle.bestMatch===84,grid3:grids[3].middle.bestMatch===90&&grids[3].tail.bestMatch===84,noCommonExact:grids.every(x=>x.tail.bestMatch+x.middle.bestMatch<180),literal9each:literalStems.every(x=>x.wu===9&&x.ji===9),literalNotSame:stemBounds.middleMax===4&&stemBounds.middleMin===2,polaritySameEach:polarity.every(x=>x.before===x.after),routeNoncontiguous:routeBest===72,example18:example.before.length+example.after.length===18};
 return {scope:"Ideal 360-day Lichun anchor; source Wuy ao qi shu uses middle qi date with historical worked example, not actual ephemeris. Nominal season day 75 midqi, 90-day end-season rule from stored GZ613. Nine-day grid and day-stem literal test are competing mathematical models, not original source equivalence. Center yin-yang at solstices uses source wording, no assignment of the two halves to different stems. No historical magic-square day reading proven.",segments,oldNew:compare(old,target),days:range(360).map(i=>({i,old:old[i],middle:target[i],half:half[i]})),grids,bestJoint,literalStems,stemBounds,polarity,routeBest,routeScores,example,assertions};
}
const out=run(read('原始证据/GZ612_九日共格与轨限外年实际输出_chatgpt.json'),read('原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json'),read('原始证据/GZ615_太一两入中宫与纳音实际输出_chatgpt.json'));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
