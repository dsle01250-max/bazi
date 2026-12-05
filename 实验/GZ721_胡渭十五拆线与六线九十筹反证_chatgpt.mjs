import {readFileSync} from "node:fs";
function experiment(a,b,c){
 let checks=0;const ck=v=>{if(!v)throw Error("check "+checks);checks++};const sum=x=>x.reduce((s,n)=>s+n,0);
 const g=a.counters.grid,ls=[...g,...[0,1,2].map(i=>g.map(r=>r[i])),[g[0][0],g[1][1],g[2][2]],[g[0][2],g[1][1],g[2][0]]],singles=[9,7,6,8,9,7,6,8],opts=ls.map(row=>row.filter(n=>n>=6&&n<=9));
 const native=ls.map((line,i)=>{let s=singles[i],pair=line.filter(x=>x!==s);ck(line.includes(s)&&sum(pair)+s===15);return {line,single:s,merged:pair,output:[s,sum(pair)].sort((a,b)=>a-b)}});
 const histogram=v=>Object.fromEntries([6,7,8,9].map(n=>[n,v.filter(x=>x===n).length]));
 let candidates=[];function rec(i,v){if(i===8){let h=histogram(v);candidates.push({singles:v,hist:h,balanced:Object.values(h).every(x=>x===2),pair69:v.filter(n=>n===6||n===9).length});return}for(let n of opts[i])rec(i+1,[...v,n])}rec(0,[]);
 ck(candidates.length===4);ck(candidates.filter(x=>x.balanced).length===1);ck(candidates.find(x=>x.balanced).singles.join()===singles.join());
 let pairCounts=Object.fromEntries([6,7,8,9].map(n=>[n,native.flatMap(x=>x.output).filter(x=>x===n).length]));ck(Object.values(pairCounts).every(n=>n===4));
 const allLineWeight=sum(ls.flat());ck(allLineWeight===120);const incidence=Object.fromEntries(g.flat().map(n=>[n,ls.filter(l=>l.includes(n)).length]));ck(incidence[5]===4);ck(native.filter(x=>x.merged.includes(5)).length===4);
 const origins=["水","木","土","金","火"],tokens=a.counters.tokens;
 let sixLine=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){let chosen=ls.filter((_,k)=>k!==i&&k!==j),flat=chosen.flat();let weights=Object.fromEntries(origins.map(o=>[o,tokens.filter(t=>t.origin===o).reduce((s,t)=>s+flat.filter(n=>n===t.to).length,0)]));ck(sum(Object.values(weights))===90);sixLine.push({omitted:[i,j],weights,soil:weights.土,centerWeight:5*flat.filter(x=>x===5).length,uniquePalaces:new Set(flat).size,allEqual:Object.values(weights).every(x=>x===18)})}
 ck(sixLine.length===28);let range=xs=>[Math.min(...xs),Math.max(...xs)];
 const prior=["兑","乾","巽","离","中","坎","震","坤","艮"],later=["巽","离","坤","震","中","兑","艮","坎","乾"];
 let d4=[];for(let refl of [false,true])for(let k=0;k<4;k++){let trans=Array(9);for(let i=0;i<9;i++){let x=i%3-1,y=Math.floor(i/3)-1;if(refl)x=-x;for(let j=0;j<k;j++)[x,y]=[-y,x];trans[(y+1)*3+x+1]=prior[i]}d4.push({refl,k,trans,agree:trans.filter((v,i)=>i!==4&&v===later[i]).length})}
 let opp=arr=>[0,1,2,3].map(i=>[arr[i],arr[8-i]].sort().join(""));let o1=opp(prior),o2=opp(later),intersection=o1.filter(x=>o2.includes(x));ck(intersection.length<4);
 const maxAgree=Math.max(...d4.map(x=>x.agree));ck(maxAgree<8);
 const positions=n=>{let i=g.flat().indexOf(n);return [i%3,Math.floor(i/3)]};let pairGeometry=[[7,8],[9,6]].map(p=>{let [x,y]=positions(p[0]),[u,v]=positions(p[1]);return {pair:p,distanceSquared:(x-u)**2+(y-v)**2,sharedMagicLine:ls.some(l=>p.every(n=>l.includes(n)))}});ck(pairGeometry.every(p=>p.distanceSquared===5&&!p.sharedMagicLine));
 return {scope:"Native line partitions as stated by Hu Wei; six-line choice and D4 fixed-grid comparison diagnostic only. No temporal allocation inferred.",checks,grid:g,native,candidates,pairCounts,incidence,allLineWeight,sixLine,soilRange:range(sixLine.map(x=>x.soil)),soil18:sixLine.filter(x=>x.soil===18),allEqual:sixLine.filter(x=>x.allEqual),centerRange:range(sixLine.map(x=>x.centerWeight)),prior,later,d4,maxAgree,opposites:{prior:o1,later:o2,intersection},pairGeometry,oldCounterBudget:c.budget,oldCounts:b.counts};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json","原始证据/GZ632_阴阳卦筹与秋土双九实际输出_chatgpt.json","原始证据/GZ720_月相六候五日与中央戊己非驻留实际输出_chatgpt.json"].map(load)),null,2));
