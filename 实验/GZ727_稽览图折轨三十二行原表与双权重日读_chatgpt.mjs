import {readFileSync} from "node:fs";
function experiment(a,b,c){
 let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},sum=v=>v.reduce((s,x)=>s+x,0);
 // Four-library electronic transcription, lines 178–273, without silent correction.
 const textRows=[
 ["子未","戌酉",360,216,144,1440,768,662],
 ["寅巳","寅戌",336,168,168,1408,704,704],
 ["辰卯","申午",384,192,192,1474,737,737],
 ["午丑","午卯",312,156,156,1376,688,688],
 ["申亥","子申",408,204,204,1504,752,752],
 ["戌酉","辰卯",560,280,280,1440,720,720],
 ["子未","亥辰",408,204,204,2504,752,752],
 ["寅巳","亥未",312,156,156,1376,688,688],
 ["辰卯","辰酉",360,180,180,1440,720,720],
 ["午丑","卯未",336,168,168,1408,704,704],
 ["申亥","未卯",360,180,180,1440,720,720],
 ["戌酉","子子",312,156,156,1376,688,688],
 ["子未","午寅",384,192,192,1492,746,746],
 ["寅巳","戌亥",360,168,192,1440,704,736],
 ["辰卯","子子",360,168,192,1440,704,736],
 ["午丑","申酉",360,180,180,1440,720,720],
 ["申亥","午午",384,192,192,1472,736,736],
 ["戌酉","酉丑",336,168,168,1408,704,704],
 ["子未","丑丑",384,192,192,1472,736,736],
 ["寅巳","申辰",336,168,168,1408,704,704],
 ["辰卯","丑辰",360,180,180,1420,720,720],
 ["午丑","酉酉",408,204,204,1504,752,752],
 ["申亥","巳丑",336,168,168,1408,704,704],
 ["戌酉","寅戌",360,180,180,1440,720,720],
 ["未寅","亥亥",384,192,192,1472,736,736],
 ["寅巳","戌寅",336,168,168,1408,704,704],
 ["午卯","申丑",360,180,180,1440,720,720],
 ["午丑","申辰",360,180,180,1440,720,720],
 ["申亥","卯未",384,192,192,1472,736,736],
 ["戌酉","巳巳",360,180,180,1440,720,720],
 ["子未","未午",360,180,180,1440,736,704],
 ["寅巳","亥未",360,180,180,1440,720,720]];
 const fields=["foldTotal","foldA","foldB","railTotal","railA","railB"];
 const rows=a.rows.map((r,i)=>{let [start,world,...printed]=textRows[i],n=r.bits.map(s=>[...s].filter(x=>x==="1").length),fold=n.map(x=>144+12*x),rail=n.map(x=>672+16*x),pred=[sum(fold),...fold,sum(rail),...rail];ck(pred[0]===r.xi);ck(3*pred[3]===4*pred[0]+2880);let g=b.rows[i].starts.join("");return {year:r.year,names:r.names,n,printedStarts:start,world,gao:g,matchingStarts:[...start].filter((x,i)=>x===g[i]).length,printed:Object.fromEntries(fields.map((f,j)=>[f,printed[j]])),predicted:Object.fromEntries(fields.map((f,j)=>[f,pred[j]])),differences:fields.filter((f,j)=>pred[j]!==printed[j]).map(f=>({field:f,printed:printed[fields.indexOf(f)],expected:pred[fields.indexOf(f)]})),internal:[printed[0]-printed[1]-printed[2],printed[3]-printed[4]-printed[5]]};});
 const totals=Object.fromEntries(fields.map(f=>[f,rows.filter(x=>x.printed[f]===x.predicted[f]).length]));ck(totals.foldTotal===31);ck(totals.railTotal===28);
 const allPredFold=sum(rows.map(x=>x.predicted.foldTotal)),allPredRail=sum(rows.map(x=>x.predicted.railTotal));ck(allPredFold===11520&&allPredRail===46080);
 const textAggregate={yang:192*128,yin:192*112,printedTotal:41080,calc:allPredRail};ck(textAggregate.yang+textAggregate.yin===allPredRail);
 const dayReads=rows.map(x=>({year:x.year,names:x.names,fold:x.predicted.foldTotal,rail:x.predicted.railTotal,foldBy24:x.predicted.foldTotal/24,railBy36525:{num:x.predicted.railTotal*4,den:1461,quotient:Math.floor(x.predicted.railTotal*4/1461),rem:x.predicted.railTotal*4%1461},railBy365:{quotient:Math.floor(x.predicted.railTotal/365),rem:x.predicted.railTotal%365},railBy360:{quotient:Math.floor(x.predicted.railTotal/360),rem:x.predicted.railTotal%360}}));
 const foldDayHist={},railDayHist={};dayReads.forEach(x=>{foldDayHist[x.foldBy24]=(foldDayHist[x.foldBy24]||0)+1;railDayHist[x.railBy36525.quotient]=(railDayHist[x.railBy36525.quotient]||0)+1});
 const fieldMatches=sum(Object.values(totals));const startMatches=sum(rows.map(x=>x.matchingStarts));
 return {scope:"Received electronic table, no image collation. Model frozen from GZ725/726. Exact fold/rail numeric formula; day division candidates diagnostic, not historical time reconstruction.",checks,rows,totals,fieldMatches,startMatches,exactStartPairs:rows.filter(x=>x.matchingStarts===2).length,allPredFold,allPredRail,textAggregate,dayReads,foldDayHist,railDayHist,oldGrand:c.grand};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ725_主岁卦逐对析权与贞辰顺逆竞争实际输出_chatgpt.json","原始证据/GZ726_主岁卦岁序流转与卦气贞辰双地址反证实际输出_chatgpt.json","原始证据/GZ724_乾凿度三时钟大周闭合与析日量纲反证实际输出_chatgpt.json"].map(load)),null,2));
