import {readFileSync} from 'node:fs';
function study(frozen){
 const B="子丑寅卯辰巳午未申酉戌亥",map=new Map(frozen.rows.map(r=>[r.pillar,r]));
 const q=i=>Math.floor(i/10),z=i=>i%12,g=i=>i%10,voids=i=>[(10*q(i)+10)%12,(10*q(i)+11)%12],mod=(x,n)=>(x%n+n)%n;
 const pair=(a,b)=>{let i=map.get(a).i,j=map.get(b).i;return {a,b,i,j,xun:[q(i),q(j)],same:q(i)===q(j),stem:mod(g(j)-g(i),10)===5,branch:mod(z(i)+z(j),12)===1,joint:map.get(a).combined===b,delta:mod(j-i,60),short:mod(j-i+30,60)-30,hostYang:g(i)%2===0,partnerVoid:voids(i).includes(z(j)),reverseVoid:voids(j).includes(z(i)),hourLegal:mod(2*g(i)+z(j),10)===g(j)}};
 const edges=frozen.rows.map(x=>pair(x.pillar,x.combined)),same=edges.filter(x=>x.same),cross=edges.filter(x=>!x.same),counts=(a,k)=>Object.fromEntries([...new Set(a.map(k))].sort((a,b)=>a-b).map(v=>[v,a.filter(x=>k(x)===v).length]));
 const variants=[["己卯","甲戌"],["辛卯","丙戌"],["辛卯","丙申"],["戊戌","癸卯"],["庚午","己未"],["庚午","乙未"],["甲子","己丑"],["甲午","己未"],["甲子","己未"],["戊午","癸未"],["壬午","乙未"],["丙子","辛丑"]].map(x=>pair(...x));
 const directed=[["甲辰","己酉"],["己酉","甲辰"],["乙酉","庚辰"],["庚辰","乙酉"]].map(x=>pair(...x));
 const chapter=[["丁未","壬寅"],["甲子","己巳"],["己巳","甲子"],["戊午","癸亥"],["癸亥","戊午"]].map(x=>pair(...x));
 const canonical=same.filter(x=>x.i<x.j), countsOut={edges:edges.length,same:same.length,cross:cross.length,sameDelta:counts(same,x=>x.short),crossDelta:counts(cross,x=>x.short),crossVoid:cross.filter(x=>x.partnerVoid).length,sameVoid:same.filter(x=>x.partnerVoid).length,sameDayHour:same.filter(x=>x.hourLegal).length,crossDayHour:cross.filter(x=>x.hourLegal).length};
 const checks=[edges.length===60,same.length===12,cross.length===48,canonical.length===6,canonical.every((x,k)=>q(x.i)===k&&x.i%10===mod(4-10*k,6)&&x.j===x.i+5&&x.hostYang),canonical.every(x=>canonical.some(y=>y.i===mod(x.i+30,60)&&y.j===mod(x.j+30,60))),same.every(x=>Math.abs(x.short)===5&&!x.partnerVoid),cross.filter(x=>Math.abs(x.short)===5).length===8,countsOut.crossVoid===8,countsOut.sameDayHour===2&&countsOut.crossDayHour===10,variants[0].joint&&variants[0].same&&variants[1].joint&&variants[1].same&&variants[3].joint&&variants[3].same,!variants[2].joint&&!variants[2].same&&variants[2].hourLegal,!variants[4].joint&&variants[5].joint&&!variants[5].same,variants[6].joint&&variants[7].joint&&!variants[8].joint,!variants[10].joint&&variants[11].joint,directed[0].same&&directed[1].same&&directed[0].hostYang&&!directed[1].hostYang,!directed[2].partnerVoid&&directed[3].partnerVoid,chapter.slice(1).every(x=>x.same&&x.stem&&!x.branch&&Math.abs(x.short)===5),chapter[0].stem&&!chapter[0].branch&&chapter[0].hourLegal];
 if(checks.some(x=>!x))throw Error(JSON.stringify(checks));
 return {scope:"Classification from GZ619 frozen edges; abstract cycle offsets not chronological elapsed days. Upper/lower position and day/night roles not inferred. Five-rat check conditional, not original calendar.",counts:countsOut,same:canonical,sameDayHour:same.filter(x=>x.hourLegal),crossVoid:cross.filter(x=>x.partnerVoid),variants,directed,chapter,assertions:checks.length};
}
const frozen=JSON.parse(readFileSync("原始证据/GZ619_胎月日时六合与991历日实际输出_chatgpt.json",'utf8'));
console.log(JSON.stringify(study(frozen),null,2));
