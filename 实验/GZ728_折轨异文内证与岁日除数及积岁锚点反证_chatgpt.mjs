import {readFileSync} from "node:fs";
function experiment(a,b,c){
 let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},sum=x=>x.reduce((s,n)=>s+n,0),hist=x=>x.reduce((h,n)=>(h[n]=(h[n]||0)+1,h),{});
 const supported=[{year:1,field:"railB",variant:672,location:"L164–167"},{year:3,field:"railTotal",variant:1472,location:"L288–293"}];
 ck(supported.every(x=>a.rows[x.year-1].printed[x.field]!==x.variant&&a.rows[x.year-1].predicted[x.field]===x.variant));const matchesAfter=a.fieldMatches+supported.length;ck(matchesAfter===180);
 const days=a.rows.map(row=>{const p=row.predicted,t=row.printed;
 const rail=Object.fromEntries([360,365,365.25,366].map(Y=>{let n=4*p.railTotal,d=4*Y;return [Y,{q:Math.floor(n/d),remQuarter:n%d,divisorQuarter:d}]}));
 return {year:row.year,names:row.names,fold:[p.foldA/24,p.foldB/24,p.foldTotal/24],printedFold:[t.foldA/24,t.foldB/24,t.foldTotal/24],rail,normalized:p.foldTotal/24*487/480};
 });
 ck(days.every(x=>x.fold[0]+x.fold[1]===x.fold[2]));ck(sum(days.map(x=>x.fold[2]))===480);ck(days.every(x=>x.fold[2]>=13&&x.fold[2]<=17&&x.normalized<18));
 let half=hist(days.flatMap(x=>x.fold.slice(0,2)).map(x=>x%1));ck(half["0"]===32&&half["0.5"]===32);
 const rails=Object.fromEntries([360,365,365.25,366].map(Y=>[Y,hist(days.map(x=>x.rail[Y].q))]));
 const delta365=days.filter(x=>x.rail[365].q!==x.rail[365.25].q).length,delta360=days.filter(x=>x.rail[360].q!==x.rail[365.25].q).length;ck(delta365===0&&delta360===14);
 const cases=[{name:"景云元年",base:64003,offset:11,printed:3},{name:"先天元年",base:64005,offset:9,printed:5},{name:"永初元年",base:2760847,offset:0,printed:15}].map(x=>({...x,baseRem:x.base%32,elapsedRem:(x.base+x.offset)%32,inclusiveAdjustedRem:(x.base+x.offset-1)%32,baseMatch:x.base%32===x.printed,elapsedMatch:(x.base+x.offset)%32===x.printed}));
 ck(cases.every(x=>x.baseMatch));ck(cases.filter(x=>x.elapsedMatch).length===1);ck(cases[0].elapsedRem===cases[1].elapsedRem&&cases[0].elapsedRem===14);
 const ideal=a.rows.filter(x=>x.predicted.foldTotal/24===15).length;ck(ideal===14);ck(c.grand===undefined&&b.grand===291840);
 return {scope:"Frozen GZ727 table; only two explicitly supported alternative readings, no replacement of source; quotient/remainder arithmetic not historical dates. Historical cases are arithmetic controls, no fortune or prediction inference.",checks,supported,matchesAfter,unresolved:192-matchesAfter,days,half,rails,delta365,delta360,cases,ideal,foldTotalDays:480,meanPerPair:15};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ727_稽览图折轨三十二行原表与双权重日读实际输出_chatgpt.json","原始证据/GZ724_乾凿度三时钟大周闭合与析日量纲反证实际输出_chatgpt.json","原始证据/GZ725_主岁卦逐对析权与贞辰顺逆竞争实际输出_chatgpt.json"].map(load)),null,2));
