import {readFileSync} from "node:fs";
function experiment(a,b){
 const z=a.branchTable.map(x=>x.branch),F=a.branchTable.map(x=>x.tone),root="庚辛戊己丙丁",trig="震巽坎離艮兌",gen="木火土金水",control="木土水火金";let checks=0;const ck=(x)=>{if(!x)throw Error("check "+checks);checks++};
 const mod=(x,n)=>(x%n+n)%n;
 const rel=(h,d)=>h===d?"equal":control[(control.indexOf(h)+1)%5]===d?"host_controls":control[(control.indexOf(d)+1)%5]===h?"guest_controls":gen[(gen.indexOf(h)+1)%5]===d||gen[(gen.indexOf(d)+1)%5]===h?"generates":null;
 const names=["equal","host_controls","guest_controls","generates"];
 const pairs={sameBranch:0,opposite:0,differentRootSameTone:0,differentTone:0},cross=[];
 const earth=[1,4,7,10];let seasonal=Object.fromEntries(a.tones.map(t=>[t,0]));earth.forEach(i=>seasonal[F[i]]++);
 const table=Array.from({length:4},()=>Array(4).fill(0)),byDay=Object.fromEntries(a.tones.map(t=>[t,Array.from({length:4},()=>Array(4).fill(0))])),rows=b.sex;
 for(let i=0;i<12;i++){ck(F[i]===F[(i+6)%12]);for(let j=0;j<12;j++){let k=i===j?"sameBranch":mod(j-i,12)===6?"opposite":F[i]===F[j]?"differentRootSameTone":"differentTone";pairs[k]++;if(k==="differentRootSameTone")cross.push([z[i],z[j]]);
 for(const row of rows){const x=names.indexOf(rel(F[i],row.element)),y=names.indexOf(rel(F[j],row.element));ck(x>=0&&y>=0);table[x][y]++;byDay[row.element][x][y]++;}}}
 ck(pairs.sameBranch===12&&pairs.opposite===12&&pairs.differentRootSameTone===8&&pairs.differentTone===112);
 ck(table.flat().reduce((s,x)=>s+x,0)===8640);
 ck(table[0][0]===384&&table[1][1]===384&&table[2][2]===384&&table[3][3]===1440);
 let same=table.reduce((s,row,i)=>s+row[i],0);ck(same===2592);ck(seasonal.土===0&&seasonal.火===2&&seasonal.金===2);
 const six=z.slice(0,6).map((x,i)=>({root:root[i],trigram:trig[i],branches:[x,z[i+6]],tone:F[i]}));ck(new Set(six.map(x=>x.tone)).size===5);
 let folds=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){let hypothetical=Array.from({length:6},(_,k)=>k===j?i:k);let samePair=0;for(let u=0;u<12;u++)for(let v=0;v<12;v++)if(hypothetical[u%6]===hypothetical[v%6])samePair++;folds.push({merged:[root[i],root[j]],samePair});ck(samePair===32)}
 const actual=a.actual;ck(rel(F[z.indexOf(actual.start)],actual.dayTone)==="equal");ck(rel(F[z.indexOf(actual.direction)],actual.dayTone)==="equal");
 const wu=rows.find(x=>x.pillar==="甲子");ck(wu.element==="金"&&rel(F[z.indexOf("巳")],wu.element)==="guest_controls"&&rel(F[z.indexOf("亥")],wu.element)==="guest_controls");
 return {scope:"Historical symbolic addresses only; no empirical predictions. Reuse frozen GZ717 F and GZ614 N; independent Cartesian comparisons, no mixed-case precedence.",checks,six,folds,pairs,cross,seasonal,relationLabels:names,table,byDay,diagonal:same,offDiagonal:8640-same,actual:{case:actual.day,time:actual.start,direction:actual.direction,relation:"equal",differentRoot:z.indexOf(actual.start)%6!==z.indexOf(actual.direction)%6,stop:actual.stop,stopRoot:z.indexOf(actual.stop)%6},nativeExample:{day:"甲子",time:["巳","亥"],relation:"guest_controls"}};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(load("原始证据/GZ717_郎顗戊午风角纳音与十二辰双址实际输出_chatgpt.json"),load("原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json")),null,2));
