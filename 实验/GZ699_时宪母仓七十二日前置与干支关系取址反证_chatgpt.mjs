// GZ699 conditional 360-day model; no historical almanac reconstruction.
function run(){
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";
const en="丙丁庚己戊辛壬癸庚乙甲辛",xi=["丙丁","戊己","壬癸","甲乙"],de="午辰子寅",wang="寅巳申亥",guan="卯午酉子",xiang="巳申亥寅",min="午酉子卯",shou="辰未戌丑",old="酉子卯午",ji="戌丑辰未";
let checks=0; const assert=(v)=>{if(!v)throw Error("assert "+checks);checks++};
function row(d,p){let q=Math.floor(d/90),m=Math.floor(d/30),s=S[(d+p)%10],t=B[(d+p)%12];return {q,m,s,t,soil:d%90>=72,flags:[s===en[m],xi[q].includes(s),t===de[q],t===wang[q],t===guan[q],t===xiang[q],t===min[q],t===shou[q],t===old[q],t===ji[q]].map(Number)}}
const names=["monthEn","fourXiang","timeDe","wang","guan","xiang","min","shou","oldShou","fourJi"];
let phases=[];
for(let p=0;p<60;p++){let rows=Array.from({length:360},(_,d)=>row(d,p)),tot=names.map((_,i)=>rows.filter(x=>x.flags[i]).length),inter=names.map((_,i)=>rows.filter(x=>x.flags[i]&&x.soil).length);
let groups=new Map;for(let x of rows){let k=x.q+x.s+x.t;let z=groups.get(k)||[0,0];z[+x.soil]++;groups.set(k,z)}
let cells=[...groups.values()],minErr=cells.reduce((a,z)=>a+Math.min(...z),0);
let dp=Array(361).fill(-Infinity);dp[0]=0;for(let [n,y] of cells){for(let k=360;k>=n+y;k--)dp[k]=Math.max(dp[k],dp[k-n-y]+y)}
let sw=rows.filter(x=>x.flags[3]||x.flags[4]||x.flags[5]||x.flags[6]||x.flags[7]).length;
let oldDiff=rows.filter(x=>x.flags[7]!==x.flags[8]).length;
assert(tot[0]===36&&tot[1]===72);assert(minErr===72);assert(dp[72]===36);assert(rows.filter(x=>x.soil).length===72);
assert(rows.every(x=>!(x.flags[7]&&x.flags[9])));assert(rows.every(x=>x.flags[3]+x.flags[4]+x.flags[5]+x.flags[6]+x.flags[7]<=1));
phases.push({p,tot,inter,roleUnion:sw,oldShouDiff:oldDiff,minErr,exact72MaxOverlap:dp[72]})}
let truth=[];for(let m=0;m<12;m++)for(let p=0;p<60;p++){const z=row(m*30,p);truth.push({m,p,flags:z.flags.reduce((a,b,i)=>a+(b<<i),0).toString(16)})}
const range=(a)=>[Math.min(...a),Math.max(...a)];
const summary={tot:names.map((_,i)=>range(phases.map(x=>x.tot[i]))),inter:names.map((_,i)=>range(phases.map(x=>x.inter[i]))),roleUnion:range(phases.map(x=>x.roleUnion)),oldShouDiff:range(phases.map(x=>x.oldShouDiff)),minErr:range(phases.map(x=>x.minErr)),exact72MaxOverlap:range(phases.map(x=>x.exact72MaxOverlap))};
return {scope:"nominal 360, 30-day months, 90-day seasons, 60 phases; source calendar not reconstructed",names,summary,checks,phases,truth,encoding:"truth rows m=0..11,p=0..59; day address is (30m+p)%60; bit i matches names[i]"}
}
console.log(JSON.stringify(run(),null,2));
