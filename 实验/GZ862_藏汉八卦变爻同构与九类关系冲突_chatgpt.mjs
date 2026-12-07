// GZ862 independent research. Replay from repository root with node.
import fs from 'node:fs';
function experiment(old){
 const B={"坤":0,"震":1,"坎":2,"兑":3,"艮":4,"离":5,"巽":6,"乾":7},names=Object.keys(B),rows={"离":"坎震巽离艮兑乾坤","坤":"乾艮兑坤震巽坎离","兑":"艮乾坤兑坎离震巽","乾":"坤兑艮乾巽震离坎","坎":"离巽震坎兑艮坤乾","艮":"兑坤乾艮离坎巽震","震":"巽离坎震坤乾兑艮","巽":"震坎离巽乾坤艮"};
 const m=[7,4,3,0,1,6,2,5],labels=["天医","养命","增荣","招福","损害","五魔","截魔","损身"];
 const cells=Object.entries(rows).flatMap(([a,s])=>[...s].map((b,i)=>({a,b,rank:i+1,mask:B[a]^B[b],expectedMask:m[i],match:(B[a]^B[b])===m[i]})));
 const d=[["天医","离坎 乾坤 兑艮 震巽",1],["养命","离震 坎巽 兑乾 艮坤",2],["增荣","巽离 坤兑 艮乾 坎震",3],["招福","兑离 乾艮",4],["中福","坤坎 震巽",0],["损害","离艮 巽乾 兑坎 震坤",5],["五魔","兑离 坤巽 乾震 艮坎",6],["截魔","离乾 兑震 坤坎 艮巽",7],["损身","乾坎 离坤 巽兑 震艮",8]].flatMap(([c,s,rank])=>s.split(" ").map(p=>({c,p,rank,mask:B[p[0]]^B[p[1]],match:rank!==0&&(B[p[0]]^B[p[1]])===m[rank-1]})));
 const groups={};for(const x of d){const k=[...x.p].sort().join("");(groups[k]??=[]).push(x.c)}
 const dup=Object.entries(groups).filter(([_,a])=>a.length>1),cnGood=[0,3,4,7],tbGood=m.slice(0,4),pairs=names.flatMap(a=>names.map(b=>({a,b,mask:B[a]^B[b],cn:old.labels[B[a]^B[b]],tb:labels[m.indexOf(B[a]^B[b])],cnGood:cnGood.includes(B[a]^B[b]),tbGood:tbGood.includes(B[a]^B[b])})));
 const axes=["离坎","坤艮","兑震","乾巽"].map(p=>({p,mask:B[p[0]]^B[p[1]],rank:m.indexOf(B[p[0]]^B[p[1]])+1}));
 const missing={a:"巽",b:"兑",rank:8,mask:5,source:"predicted only; end of printed/OCR line is truncated"};
 const east=["离","震","巽","坎"],west=["乾","兑","艮","坤"];
 const checks={reuseOldMasks:old.masks.join()==="0,4,6,7,5,1,3,2,0",readable63:cells.length===63&&cells.every(x=>x.match),missingOnlyOne:cells.filter(x=>x.a==="巽").length===7&&!cells.some(x=>x.a===missing.a&&x.b===missing.b),maskBijection:new Set(m).size===8,allSign64:pairs.every(x=>x.cnGood===x.tbGood),kernel:cnGood.every(a=>cnGood.every(b=>cnGood.includes(a^b))),twoGroups:pairs.every(x=>x.cnGood===(east.includes(x.a)===east.includes(x.b))),dict32:d.length===32&&d.filter(x=>x.match).length===28,dictOverlap:Object.keys(groups).length===28&&dup.length===4,dictNotFunction:dup.every(([_,a])=>a.length===2),axesMixed:axes.filter(x=>x.rank<=4).length===2};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
 return {scope:"Modern Tibetan eight-direction geomancy table (63 readable cells; one predicted), Qing dayounian GZ328 reused. Dorje glossary-derived Rangjung Yeshe list is separately multi-labelled; no context erasure, no assertion of full historical identity.",B,rows,m,labels,cells,missing,cnGood,tbGood,east,west,pairs,dict:d,duplicates:dup,axes,checks};
}
console.log(JSON.stringify(experiment(JSON.parse(fs.readFileSync('实验/历推GZ328_实际输出_chatgpt.json','utf8'))),null,2));
