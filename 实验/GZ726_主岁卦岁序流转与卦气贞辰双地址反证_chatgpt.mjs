import {readFileSync} from "node:fs";
function experiment(a,b){
 let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},mod=(x,n)=>(x%n+n)%n;
 const z="子丑寅卯辰巳午未申酉戌亥",nameMap=Object.fromEntries(a.hex.map(h=>[h.name,h]));
 const readMonth=(row,starts,steps)=>row.names.flatMap((name,i)=>[...nameMap[name].bits].map((bit,j)=>({name,line:j+1,bit,branch:z[mod(starts[i]+steps[i]*j,12)]})));
 const rows=a.rows.map(row=>{let k=row.year-1,base=[mod(2*k,12),mod(7-2*k,12)],even=row.year%2===0,special=even&&base[0]===10,adjust=even&&!special,starts=adjust?[mod(base[0]-1,12),base[0]]:base,steps=[2,special?2:-2],addr=readMonth(row,starts,steps);ck(new Set(addr.map(x=>x.branch)).size===12);return {year:row.year,names:row.names,base:base.map(i=>z[i]),starts:starts.map(i=>z[i]),steps,even,special,adjust,addr,monthBits:[...z].map(c=>addr.find(x=>x.branch===c).bit).join("")};});
 const special=rows.filter(x=>x.special);ck(special.map(x=>x.year).join()==="6,12,18,24,30");ck(rows.filter(x=>x.adjust).length===11);
 const checksNamed=[["乾","子"],["坤","未"],["屯","丑"],["蒙","寅"],["泰","戌"],["否","酉"],["中孚","子"],["小过","未"]];
 const starts=Object.fromEntries(rows.flatMap(x=>x.names.map((n,i)=>[n,x.starts[i]])));ck(checksNamed.every(([n,z])=>starts[n]===z));
 const classes=rows.flatMap(row=>row.names.map((name,i)=>({name,year:row.year,position:i===0?"阳":"阴",yearParity:row.even?"阴":"阳",mixed:(i===0)===row.even,activeMixed:i===0&&row.even})));ck(classes.filter(x=>x.mixed).length===32&&classes.filter(x=>x.activeMixed).length===16);
 const rawAnchors={乾:"巳",坤:"亥",屯:"丑",蒙:"寅",师:"巳",比:"巳",泰:"寅",否:"申",中孚:"子",小过:"寅"};
 let offsets=[];for(let t=0;t<5;t++){let map=Object.fromEntries(b.annual.map((n,i)=>[n,z[mod(Math.floor((i+t)/5),12)]]));offsets.push({offset:t,anchors:Object.entries(rawAnchors).filter(([n,c])=>map[n]===c).length,map});}
 let best=Math.max(...offsets.map(x=>x.anchors)),fit=offsets.filter(x=>x.anchors===best);ck(best===Object.keys(rawAnchors).length&&fit.length===1&&fit[0].offset===3);
 const raw=fit[0].map,comparisons=b.annual.map(n=>({name:n,gao:starts[n],qi:raw[n],delta:mod(z.indexOf(starts[n])-z.indexOf(raw[n]),12)}));
 const hist=Array(12).fill(0);comparisons.forEach(x=>hist[x.delta]++);ck(hist.reduce((s,x)=>s+x,0)===60);
 const affine=[];for(let sign of [1,-1])for(let k=0;k<12;k++){let hits=comparisons.filter(x=>mod(sign*z.indexOf(x.qi)+k,12)===z.indexOf(x.gao)).length;affine.push({sign,k,hits});}
 const namedPairs=[["乾","坤"],["屯","蒙"],["泰","否"],["师","比"],["中孚","小过"]];const competing=namedPairs.map(names=>{let row=rows.find(x=>x.names.join()===names.join()),old=a.rows[row.year-1],hStarts=names[0]==="乾"||names[0]==="中孚"?[0,7]:names[0]==="泰"?[2,8]:names[0]==="屯"?[1,2]:[5,6],hSteps=names[0]==="泰"?[1,1]:[2,-2],hAddr=readMonth(old,hStarts,hSteps);ck(new Set(hAddr.map(x=>x.branch)).size===12);return {names,gao:row.starts,huang:hStarts.map(i=>z[i]),gaoSteps:row.steps,huangSteps:hSteps,clash:row.addr.filter((x,i)=>x.branch!==hAddr[i].branch).length,bitClash:[...row.monthBits].filter((bit,i)=>bit!==hAddr.find(x=>x.branch===z[i]).bit).length};});
 const soil="丑辰未戌";const seasonal=rows.map(row=>{let sel=row.addr.filter(x=>soil.includes(x.branch));ck(sel.length===4&&sel.filter(x=>x.name===row.names[0]).length===2);let yang=sel.filter(x=>x.bit==="1").length;return {year:row.year,yang,yin:4-yang,xi:144*0+36*yang+24*(4-yang),selected:sel};});
 const histXi={};seasonal.forEach(x=>histXi[x.xi]=(histXi[x.xi]||0)+1);
 const startHist={};Object.values(starts).forEach(x=>startHist[x]=(startHist[x]||0)+1);
 return {scope:"Gao modern reconstruction from text; raw qi table offset inferred from ten named anchors, not independent verification; no historic day durations.",checks,rows,classes,mixed:32,activeMixed:16,adjusted:11,special:special.map(x=>({year:x.year,names:x.names})),checksNamed,offsetScores:offsets.map(x=>({offset:x.offset,anchors:x.anchors})),comparisons,hist,affine,affineMax:Math.max(...affine.map(x=>x.hits)),competing,seasonal,histXi,startHist};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ725_主岁卦逐对析权与贞辰顺逆竞争实际输出_chatgpt.json","原始证据/GZ633_原序双轮与月年卦序实际输出_chatgpt.json"].map(load)),null,2));
