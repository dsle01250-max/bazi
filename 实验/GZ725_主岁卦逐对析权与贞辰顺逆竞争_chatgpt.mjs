import {readFileSync} from "node:fs";
function experiment(a,b){
 let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},sum=v=>v.reduce((s,x)=>s+x,0),mod=(x,n)=>(x%n+n)%n;
 const tri={乾:"111",坤:"000",震:"100",巽:"011",坎:"010",离:"101",艮:"001",兑:"110"};
 const names=["乾","坤",...b.monthly.slice(0,26),"坎","离",...b.monthly.slice(26)];
 const upperLower="乾乾 坤坤 坎震 艮坎 坎乾 乾坎 坤坎 坎坤 巽乾 乾兑 坤乾 乾坤 乾离 离乾 坤艮 震坤 兑震 艮巽 坤兑 巽坤 离震 艮离 艮坤 坤震 乾震 艮乾 艮震 兑巽 坎坎 离离 兑艮 震巽 乾艮 震乾 离坤 坤离 巽离 离兑 坎艮 震坎 艮兑 巽震 兑乾 乾巽 兑坤 坤巽 兑坎 坎巽 兑离 离巽 震震 艮艮 巽艮 震兑 震离 离艮 巽巽 兑兑 巽坎 坎兑 巽兑 震艮 坎离 离坎".split(" ");
 ck(names.length===64&&new Set(names).size===64&&upperLower.length===64);
 const hex=names.map((name,i)=>({name,upper:upperLower[i][0],lower:upperLower[i][1],bits:tri[upperLower[i][1]]+tri[upperLower[i][0]]}));ck(new Set(hex.map(x=>x.bits)).size===64);
 let rows=[],cum=0;for(let i=0;i<32;i++){let h=hex.slice(2*i,2*i+2),n=[...h.map(x=>x.bits).join("")].filter(x=>x==="1").length,xi=a.perYear[n].xi,delta=xi-360;cum+=delta;let reverse=h[0].bits.split("").reverse().join("")===h[1].bits,complement=[...h[0].bits].map(x=>x==="1"?"0":"1").join("")===h[1].bits;ck(reverse||complement);rows.push({year:i+1,names:h.map(x=>x.name),bits:h.map(x=>x.bits),yang:n,yin:12-n,xi,delta,cum,reverse,complement});}
 ck(sum(rows.map(x=>x.yang))===192&&sum(rows.map(x=>x.xi))===11520&&cum===0);
 const histogram=v=>v.reduce((o,x)=>(o[x]=(o[x]||0)+1,o),{}),hist=histogram(rows.map(x=>x.xi)),prefix=[0,...rows.map(x=>x.cum)];
 const z="子丑寅卯辰巳午未申酉戌亥",cases=[{pair:["乾","坤"],start:[0,7],step:[2,-2]},{pair:["屯","蒙"],start:[1,2],step:[2,-2]},{pair:["泰","否"],start:[2,8],step:[1,1]},{pair:["中孚","小过"],start:[0,7],step:[2,-2]}];
 const casesOut=cases.map(c=>{
 let g=c.pair.map(n=>hex.find(h=>h.name===n)),models=[{name:"黄宗羲顺逆",step:c.step},{name:"王昶同向",step:c.step.map(Math.abs)}].map(model=>{let addr=g.flatMap((h,i)=>[...h.bits].map((bit,j)=>({gua:h.name,line:j+1,branch:z[mod(c.start[i]+j*model.step[i],12)],bit})));ck(new Set(addr.map(x=>x.branch)).size===12);return {...model,addr,monthBits:[...z].map(branch=>addr.find(x=>x.branch===branch).bit).join("")}});
 return {pair:c.pair,models,addressDiff:models[0].addr.filter((x,i)=>x.branch!==models[1].addr[i].branch).length,polarityDiff:[...models[0].monthBits].filter((x,i)=>x!==models[1].monthBits[i]).length};
 });
 const oppositePairs=rows.filter(x=>x.complement),revOnly=rows.filter(x=>!x.complement&&x.reverse);ck(oppositePairs.length+revOnly.length===32);
 const pairFixed=rows.filter(x=>x.xi===360).length;let cyclic=[];for(let k=0;k<32;k++){let arr=Array.from({length:32},(_,i)=>rows[(i+k)%32].delta),c=0,p=[0,...arr.map(x=>c+=x)];cyclic.push({start:k+1,lo:Math.min(...p),hi:Math.max(...p),range:Math.max(...p)-Math.min(...p),maxAbs:Math.max(...p.map(Math.abs))});}ck(cyclic.every(x=>x.range===Math.max(...prefix)-Math.min(...prefix)));
 return {scope:"Received King Wen order, four-season 9/6 line weights interpreted per pair as explicit diagnostic, not proven historical annual duration. Named starts from text and commentators, no actual calendars.",checks,hex,rows,hist,pairFixed,reverseCount:rows.filter(x=>x.reverse).length,complementCount:oppositePairs.length,prefixRange:[Math.min(...prefix),Math.max(...prefix)],cyclic,minimumMaxAbs:Math.min(...cyclic.map(x=>x.maxAbs)),cases:casesOut};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ724_乾凿度三时钟大周闭合与析日量纲反证实际输出_chatgpt.json","原始证据/GZ633_原序双轮与月年卦序实际输出_chatgpt.json"].map(load)),null,2));
