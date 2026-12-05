import {readFileSync} from "node:fs";
function experiment(a,b,c){
 let checks=0;const ck=v=>{if(!v)throw Error("check "+checks);checks++},mod=(x,n)=>(x%n+n)%n,z="子丑寅卯辰巳午未申酉戌亥",hist=v=>v.reduce((h,n)=>(h[n]=(h[n]||0)+1,h),{});
 const qi="立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至 小寒 大寒".split(" ");
 const addresses=[["坎",1,"寅",0],["巽",1,"丑",0],["震",1,"子",1],["兑",4,"亥",1],["艮",4,"戌",0],["离",4,"酉",1],["坎",4,"申",0],["巽",4,"未",0],["乾",4,"午",1],["兑",1,"巳",1],["艮",1,"辰",0],["离",1,"卯",1]];
 const versions=["乾","震"].map(variant=>{
 const half=addresses.map(([name,line,branch,bit],i)=>{if(i===8)name=variant;const n=a.rows.find(x=>x.name===name&&x.i===line);ck(n.branch===branch&&n.line===bit);ck(branch===z[mod(2-i,12)]);return {i,qi:qi[i],laterQi:qi[i+12],name,line,branch,bit,pillar:n.pillar,stem:n.stem};});
 const opposite=half.slice(0,6).map((x,i)=>{let y=half[i+6];ck(mod(z.indexOf(x.branch)-z.indexOf(y.branch),12)===6);return {qi:[x.qi,y.qi],names:[x.name,y.name],line:[x.line,y.line],branch:[x.branch,y.branch],sameGua:x.name===y.name,sameStem:x.stem===y.stem,oppositeLine:Math.abs(x.line-y.line)===3};});
 ck(half.filter(x=>x.bit===1).length===6);ck(new Set(half.map(x=>x.pillar)).size===12);
 const full=qi.map((q,i)=>({...half[i%12],qi:q,i,monthBuild:z[mod(2+Math.floor(i/2),12)],calendarHalf:Math.floor(i/12)}));
 const soil=full.filter(x=>"丑辰未戌".includes(x.branch));ck(soil.length===8);
 const compare=[];for(let sign of [1,-1])for(let offset=0;offset<12;offset++){compare.push({sign,offset,hits:full.filter(x=>mod(sign*z.indexOf(x.monthBuild)+offset,12)===z.indexOf(x.branch)).length});}
 return {variant,half,full,opposite,sameGua:opposite.filter(x=>x.sameGua).length,sameStem:opposite.filter(x=>x.sameStem).length,soil:soil.map(x=>({i:x.i,qi:x.qi,name:x.name,branch:x.branch})),monthBuildHits:full.filter(x=>x.monthBuild===x.branch).length,monthBest:Math.max(...compare.map(x=>x.hits)),compare};
 });
 const days=Array.from({length:360},(_,i)=>i),target=days.filter(i=>i%90>=72),soilQ=new Set(versions[0].soil.map(x=>x.i));
 const phases=days.map(phase=>{const selected=days.filter(d=>soilQ.has(Math.floor(mod(d-phase,360)/15)));let hits=selected.filter(d=>d%90>=72).length;return {phase,count:selected.length,hits};});ck(phases.every(x=>x.count===120));ck(phases[0].hits===12);ck(Math.max(...phases.map(x=>x.hits))===60);
 const allMasks=Array.from({length:4096},(_,mask)=>{let selected=days.filter(d=>(mask>>Math.floor(d/15)%12)&1);return {mask,n:selected.length,hits:selected.filter(d=>d%90>=72).length};});ck(allMasks.every(x=>x.n%30===0));ck(allMasks.every(x=>x.n!==72));const nearest=allMasks.filter(x=>x.n===60||x.n===90);const bestBySize=Object.fromEntries([60,90,120].map(n=>[n,Math.max(...allMasks.filter(x=>x.n===n).map(x=>x.hits))]));
 return {scope:"Received qi addresses compared with frozen Najia; uniform 15-day cells, month-build formula and phase permutations are diagnostic, not actual calendar reconstruction. Both received variants retained.",checks,versions,phases,phaseHist:hist(phases.map(x=>x.hits)),maskBudget:{total:allMasks.length,targetDays:72,exact72:0,bestBySize,nearestCount:nearest.length},oldGZ733Maximum:c.yearly.maximumOverlap,oldGZ730Rows:b.rows.length};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ710_纳甲四十八实爻十二虚位与九十筹加权反证实际输出_chatgpt.json","原始证据/GZ730_京氏建候积算六位与世爻双坐标反证实际输出_chatgpt.json","原始证据/GZ733_三日一爻闰余与六位半区十八残量反证实际输出_chatgpt.json"].map(load)),null,2));
