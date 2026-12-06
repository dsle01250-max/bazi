import {readFileSync} from "node:fs";
function run(frozen){
 const mod=(a,m)=>(a%m+m)%m, checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 const names=["甲子","癸卯","壬午","辛酉","庚子","己卯","戊午","丁酉","丙子","乙卯","甲午","癸酉","壬子","辛卯","庚午","己酉","戊子","丁卯","丙午","乙酉"],el=["木","金","火","水","土"],se=["冬","春","夏","秋"],seasonEl=["水","木","火","金"];
 const rows=frozen.slice(0,20).map(b=>{let d=b.mod60,n=b.i,r=mod(d,12)/3,inv=mod(17*(d/3),20),q=(inv-r)/4;return {...b,q,r,deity:el[q],season:se[r],inverse:inv,nominalNativeStart:18*n,nominalTransposeStart:18*(5*r+q),projectedLabel:q===4?"土":seasonEl[r],jointYearDay:[mod(b.n,60),d]}});
 ok("printed twenty",rows.every((x,i)=>x.name===names[i]));
 ok("inverse twenty",rows.every(x=>x.inverse===x.i&&x.q===Math.floor(x.i/4)&&x.r===x.i%4));
 ok("four branches each five",Array.from({length:4},(_,r)=>rows.filter(x=>x.r===r).length).every(x=>x===5));
 ok("five deities each four",Array.from({length:5},(_,q)=>rows.filter(x=>x.q===q).length).every(x=>x===4));
 const transpose=[...rows].sort((a,b)=>a.nominalTransposeStart-b.nominalTransposeStart), perm=transpose.map(x=>x.i);
 let invs=0;for(let i=0;i<20;i++)for(let j=i+1;j<20;j++)if(perm[i]>perm[j])invs++;
 const target=Array.from({length:20},(_,i)=>i%5===4?"土":seasonEl[Math.floor(i/5)]), native=rows.map(x=>x.deity), trans=transpose.map(x=>x.deity),project=transpose.map(x=>x.projectedLabel);
 const hits=(a,b)=>a.reduce((s,x,i)=>s+Number(x===b[i]),0),soilHits=(a,b)=>a.reduce((s,x,i)=>s+Number(x==="土"&&b[i]==="土"),0);
 const shifts=Array.from({length:20},(_,p)=>{let a=native.map((_,i)=>native[mod(i+p,20)]);return {p,soil:soilHits(a,target),full:hits(a,target)}});
 ok("transpose invertible",new Set(perm).size===20&&invs===60);
 ok("soil only perfect",soilHits(trans,target)===4&&hits(trans,target)===8&&hits(project,target)===20);
 ok("native rotations soil max",Math.max(...shifts.map(x=>x.soil))===1);
 const fibers={};for(let x of rows){let k=x.season+"/"+x.projectedLabel;(fibers[k]??=[]).push(x.i)}
 ok("projection eight images",Object.values(fibers).map(x=>x.length).sort().join()==="1,1,1,1,4,4,4,4");
 const periods={day:frozen[20].i,year:Array.from({length:60},(_,i)=>i+1).find(n=>mod(76*n,60)===0),joint:Array.from({length:60},(_,i)=>i+1).find(n=>mod(76*n,60)===0&&mod(27759*n,60)===0)};
 ok("head sixty blocks",periods.day===20&&periods.year===15&&periods.joint===60);
 const cycle=[1,3,7,21].map(k=>({sui:k,years:1520*k,yearResidue:mod(1520*k,60),dayResidue:0,months:18800*k}));
 ok("extreme factor not needed for label closure",cycle[1].yearResidue===0&&cycle[3].yearResidue===0);
 const ratio={yearNumerator:9,yearDenominator:38,nominalDaysPerBu:18,actualDaysPerBu:27759,nominalToActualDayRatio:[6,9253],nominalDays:360};
 return {scope:"Reuse frozen GZ739 twenty Bu rows; compare received printed day names and derive inverse index. Artificial normalization one 76-year block to 18 nominal days, winter/spring/summer/autumn quarters treated as ideal 90-day bins starting with winter season (not solstice). Matrix transpose is a permutation, not physical chronology; conditional label projection not historical algorithm.",checks,rows,printedNames:names,permutation:perm,inversions:invs,target,native,trans,project,shifts,metrics:{nativeSoil:soilHits(native,target),transposeSoil:soilHits(trans,target),transposeFull:hits(trans,target),projectionFull:hits(project,target),maxNativeSoil:Math.max(...shifts.map(x=>x.soil)),maxNativeFull:Math.max(...shifts.map(x=>x.full))},fibers,periods,cycle,ratio};
}
const frozen=JSON.parse(readFileSync(new URL("../原始证据/GZ739_五子双迁移与四分历五德积日桥及土功负控实际输出_chatgpt.json",import.meta.url),"utf8")).quadrature.blocks;
console.log(JSON.stringify(run(frozen),null,2));
