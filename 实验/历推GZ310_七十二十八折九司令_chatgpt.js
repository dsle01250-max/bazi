// Actual V8 experiment; independent Node CLI not run.
function experiment(){
 const range=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),fold=t=>Math.floor(t/9)%2?9-t%9:t%9+1;
 const labels=["木","火","金","水"],stems=["甲乙","丙丁","庚辛","壬癸"];
 const macro=t=>t%90<72?labels[Math.floor(t/90)]:"土",phase=t=>Math.min(2,Math.floor(t%90/36)),block=t=>Math.floor(t%90/18);
 const micro=[
 [["土",5],["火",5],["木",20]],[["木",7],["木",23]],[["木",7],["水",5],["土",18]],
 [["土",7],["金",5],["火",18]],[["火",7],["火",23]],[["火",7],["木",5],["土",18]],
 [["土",5],["水",5],["金",20]],[["金",7],["金",23]],[["金",7],["火",5],["土",18]],
 [["土",5],["木",5],["水",20]],[["水",7],["水",23]],[["水",7],["金",5],["土",18]]
 ].map(a=>a.flatMap(([e,n])=>Array(n).fill(e))).flat();
 const counts=a=>Object.fromEntries([...new Set(a)].map(k=>[k,a.filter(x=>x===k).length]));
 const grid=range(10).map(q=>range(9).map(p=>9*q+(q%2?9-p:p+1)));
 const old=grid.slice(0,8),col=a=>range(9).map(p=>sum(a.map(r=>r[p])));
 const pairs=range(5).map(i=>({block:i,q:[2*i,2*i+1],sums:col(grid.slice(2*i,2*i+2))}));
 const seq=range(90).map(t=>({t,q:Math.floor(t/9),p:fold(t),phase:phase(t),block:block(t),month:Math.floor(t/30),kou:Math.floor(t/5)}));
 function groups(key){return [...new Set(seq.map(r=>r[key]))].map(k=>counts(seq.filter(r=>r[key]===k).map(r=>r.phase)))}
 function best(key){return sum(groups(key).map(c=>Math.max(...Object.values(c))))}
 let qorder=[0,4,5,6,7,3,2,1];
 const halves=qorder.map(q=>Math.floor(q/4)),printedHalfBest=Math.max(halves.filter((x,i)=>x===Math.floor(i/4)).length,halves.filter((x,i)=>x!==Math.floor(i/4)).length)*9;
 const period=range(360).map(t=>({t,macro:macro(t),micro:micro[t]}));
 return {season90:{grid,oldColumnSums:col(old),allColumnSums:col(grid),yinYangSoilColumnSums:[col(grid.slice(0,4)),col(grid.slice(4,8)),col(grid.slice(8,10))],pairs,perPalace:groups("p"),bestFromPalace:best("p"),bestFromMonth:best("month"),bestFromKou:best("kou"),bestFromQ:best("q"),bestFrom18Block:best("block"),distinctCoordinates:new Set(seq.map(r=>r.q+"|"+r.p)).size,printedQOrder:qorder,printedHalfBest,printedAdjacentPairBlocks:range(4).map(i=>[qorder[2*i],qorder[2*i+1]]).filter(([a,b])=>Math.floor(a/2)===Math.floor(b/2)).length,splitBoundaries:{month:[30,60],macro:[36,72],kou:[36%5,72%5]}},year360:{macroCounts:counts(period.map(r=>r.macro)),microCounts:counts(micro),sameDays:period.filter(r=>r.macro===r.micro).length,perSeason:range(4).map(i=>({season:i,matches:period.slice(90*i,90*i+90).filter(r=>r.macro===r.micro).length,microCounts:counts(micro.slice(90*i,90*i+90))})),kouBest:best("kou")*4},meaning:"Modern extension of GZ309 fold formula, hypothetical day-number semantics. Not Ding original 90 figure. Micro table first Sanming Tonghui scheme only; normalize 艮坤 as earth and preserve 墓庫 element."}
}
console.log(JSON.stringify(experiment(),null,2));
