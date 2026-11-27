// GZ127, 2026-11-28. Core executed in V8; this saved Node entry not separately run.
// Run from repo root: node 实验/GZ127_历书字段与连续积日_chatgpt.js
const data=require("./GZ127_1256会天历逐日字段_原始证据与计算_chatgpt.json");
const assert=require("node:assert/strict");
const L=data.L,rows=data.rows,mod=(x,n)=>(x%n+n)%n;
const stems="甲乙丙丁戊己庚辛壬癸",br="子丑寅卯辰巳午未申酉戌亥",X="角亢氐房心尾箕斗牛女虚危室壁奎婁胃昴畢觜參井鬼柳星張翼軫",E="金水火土木";
const G=i=>stems[mod(i,10)]+br[mod(i,12)],N=i=>E[mod(Math.floor(mod(i,10)/2)+Math.floor(mod(i,12)/2)%3,5)];
const J=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083};
const j=J(1256,1,29),off=m=>L.slice(0,m-1).reduce((a,b)=>a+b,0);
const variants={C:m=>off(m),R:m=>0,F30:m=>30*(m-1),F29:m=>29*(m-1)};
for(const [k,fn] of Object.entries(variants)){
 let score=[0,0,0,0];
 for(const [m,d,g,n,x] of rows){
  let t=j+fn(m)+d-1,p=[G(t+49),N(t+49),X[mod(t+11,28)]],a=[p[0]===g,p[1]===n,p[2]===x];
  a.forEach((v,i)=>score[i]+=+v);score[3]+=+a.every(Boolean);
 }
 assert.deepEqual(score,data.result.scores[k]);console.log(k,score);
}
assert.equal(j,data.result.JDN);
assert.equal(L.reduce((a,b)=>a+b,0),354);
const funcs={N,G:i=>i%60,X:i=>i%28,W:i=>i%7,name:i=>Math.floor((i%60)/2),stem:i=>i%10,branch:i=>i%12};
for(const row of data.additional.jointStates420){
 let d=new Map;
 for(let i=0;i<420;i++){let k=row.fields.map(k=>funcs[k](i)).join(",");d.set(k,(d.get(k)||0)+1)}
 assert.equal(d.size,row.classes);assert.deepEqual([...new Set(d.values())].sort((a,b)=>a-b),row.multiplicities);
 console.log(row.fields.join("+"),d.size,row.multiplicities);
}
assert.deepEqual(Array.from({length:30},(_,i)=>i).filter(i=>N(i)===N(i+29)),data.additional.N29sameResidues);
let scores=[0,0];for(const [m,d,g,n,x] of rows){scores[0]+=+(X[mod(10+2*(m-1)+d-1,28)]===x);scores[1]+=+(X[mod(23+2*(m-1)+d-1,28)]===x)}
assert.deepEqual(scores,data.additional.monthTableComparisons.scores);
console.log("month-table controls",scores);
