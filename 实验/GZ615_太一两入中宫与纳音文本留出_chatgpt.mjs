import {readFileSync} from 'node:fs';
const load=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(old,grid){
 const mod=(x,n)=>(x%n+n)%n,route=[1,2,3,4,5,6,7,8,9,5],reverse=route.slice().reverse(),target=grid.lattice.slice(0,10).map(x=>x.half),labels=route.map((x,i)=>x===5?"土":i<5?"阳":"阴");
 const expand=x=>x.flatMap(v=>Array(9).fill(v)),T=expand(target),A=expand(labels),score=(a,b)=>a.filter((v,i)=>v===b[i]).length,soil=x=>x.map(v=>v==="土"),shifts=[];
 for(let dir of [1,-1])for(let o=0;o<90;o++) {const v=Array.from({length:90},(_,i)=>A[mod(dir*i+o,90)]);shifts.push({dir,o,three:score(v,T),soil:score(soil(v),soil(T)),overlap:v.filter((x,i)=>x==="土"&&T[i]==="土").length})}
 const max=k=>Math.max(...shifts.map(x=>x[k])),best={three:max("three"),soil:max("soil"),overlap:max("overlap"),threeWitness:shifts.filter(x=>x.three===max("three"))};
 const reindex=[0,1,2,3,5,6,7,8,4,9],reordered=reindex.map(i=>labels[i]),inversions=reindex.reduce((s,v,i)=>s+reindex.slice(i+1).filter(w=>w<v).length,0);
 const physical=Array.from({length:90},(_,i)=>i%9+1),dailyCenter=physical.filter(x=>x===5).length;
 const pairs=[["乾","坤"],["震","巽"],["坎","离"],["艮","兑"]].map(g=>({g,c:g.map(n=>old.trigrams.find(x=>x.name===n).used)}));
 const all=old.sex, lookup=new Map(all.map(x=>[x.pillar,x]));
 const cases=[["金","甲子 甲午 乙丑 乙未",7],["火","丙寅 丙申 丁卯 丁酉",3],["木","戊辰 戊戌 己巳 己亥",9],["土","庚子 庚午 辛未 辛丑",1],["水","丙子 丙午 丁未 丁丑",5]].flatMap(([e,s,n])=>s.split(" ").map(p=>({p,e,n,actual:lookup.get(p)})));
 const badRoot=all.filter(x=>"丑未".includes(x.pillar[1])).map(x=>({p:x.pillar,old:x.n,variant:mod(x.n-1+1,10)+1}));
 const natal=[["甲午","金"],["壬子","木"],["丙寅","火"],["甲寅","水"],["丁卯","火"],["乙卯","水"],["乙酉","水"]].map(([p,e])=>({p,e,actual:lookup.get(p)}));
 const asserts={native10:route.length===10&&route.filter(x=>x===5).length===2,counts:labels.filter(x=>x==="土").length===2&&labels.filter(x=>x==="阳").length===4&&labels.filter(x=>x==="阴").length===4,bestSoil72:best.soil===72&&best.overlap===9,notRotate:best.three<90,reindex:score(reordered,target)===10&&inversions===4,dailyCenter10:dailyCenter===10,pairs9:pairs.every(x=>x.c.reduce((s,v)=>s+v,0)===9),source20:cases.length===20&&cases.every(x=>x.actual.n===x.n&&x.actual.element===x.e),invalid10:badRoot.length===10&&badRoot.every(x=>x.variant%2===0),natal7:natal.every(x=>x.e===x.actual.element)};
 if(Object.values(asserts).some(x=>!x))throw Error(JSON.stringify({asserts,best,cases,natal}));
 return{scope:"Nine-day dwell is conditional, not an attested Taiyi calendar; 10 visits from Huang's interpretation, final center as closure of second four. Ordered central visits vs end-season soil. Nayin reuse, textual examples not actual natal observations.",route,reverse,labels,target,best,shifts,reindex,reordered,inversions,dailyCenter,pairs,cases,badRoot,natal,asserts}
}
console.log(JSON.stringify(run(load('原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json'),load('原始证据/GZ612_九日共格与轨限外年实际输出_chatgpt.json')),null,2));
