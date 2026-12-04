// GZ599 direct research; run at repo root.
import {readFileSync} from 'node:fs';
function research(season,ruler){
if(season.runs.A.length!==16||season.runs.B.length!==8||ruler.summary.pairs!==18)throw Error("source pins");
const P=[..."火土木水金"],mod=(x,n)=>(x%n+n)%n,odd=[["火",5],["土",5],["木",8],["水",7],["金",5]];
const E=[
"木6 金6 水8 火5 土5","金8 水6 木8 土5 火3","水6 木6 金5 火7 土6","火7 金6 水6 木7 土4",
"木6 金5 土7 水6 火6","水7 金10 木4 火7 土2","土6 水8 木7 金7 火2","火7 金4 水8 木5 土6",
"木12 金5 水4 土5 火4","水7 木7 金8 土4 火4","水7 金6 木7 火5 土5","金12 木4 水3 火9 土2"].map(s=>s.split(" ").map(x=>[x[0],+x.slice(1)]));
const I=Array.from({length:12},(_,i)=>i%2?[...odd].reverse():odd);
const C=night=>Array.from({length:12},(_,s)=>{const a=night?[..."木金水土火"]:[..."木金土水火"],k=[0,1,2,4][s%4];return Array.from({length:5},(_,i)=>[a[(i+k)%5],8-i])});
const flatten=rows=>rows.flatMap(row=>{if(row.reduce((n,x)=>n+x[1],0)!==30||new Set(row.map(x=>x[0])).size!==5)throw Error("invalid row");return row.flatMap(([p,n])=>Array(n).fill(p))});
const count=a=>Object.fromEntries(P.map(p=>[p,a.filter(x=>x===p).length])),cuts=a=>a.flatMap((x,i)=>x!==a[mod(i-1,360)]?[i]:[]);
const ringInfo=rows=>{const a=flatten(rows),c=cuts(a);return {counts:count(a),runs:c.length,palaceSeamMerges:Array.from({length:12},(_,i)=>i*30).filter(i=>!c.includes(i)),minimumPeriod:Array.from({length:360},(_,i)=>i+1).find(k=>a.every((v,i)=>v===a[mod(i+k,360)])),distinctOrderedRows:new Set(rows.map(x=>JSON.stringify(x))).size,distinctWidthMultisets:new Set(rows.map(x=>x.map(y=>y[1]).sort((a,b)=>a-b).join())).size}};
const all=[I,E,C(false),C(true)],a=flatten(I),info=all.map(ringInfo);
const cmp=rows=>{const b=flatten(rows),A=new Set(cuts(a));let best={n:-1},aligned={n:-1},boundary={n:-1},unlabeled={n:-1};
const permutations=x=>x.length?x.flatMap((v,i)=>permutations(x.filter((_,j)=>i!==j)).map(y=>[v,...y])):[[]];const ps=permutations(P);
const up=(o,n,v)=>{if(n>o.n){o.n=n;o.witness=v;o.ties=1}else if(n===o.n)o.ties++};
for(const e of [1,-1])for(let o=0;o<360;o++){
const x=a.map((_,i)=>b[mod(e*i+o,360)]),n=a.filter((v,i)=>v===x[i]).length,matrix=P.map(v=>P.map(w=>a.reduce((s,z,i)=>s+Number(z===v&&x[i]===w),0)));
up(best,n,{e,o});if((e===1&&o%30===0)||(e===-1&&o%30===29))up(aligned,n,{e,o});up(boundary,cuts(x).filter(i=>A.has(i)).length,{e,o});
for(const p of ps)up(unlabeled,P.reduce((s,v,i)=>s+matrix[P.indexOf(p[i])][i],0),{e,o,map:p.join("")});
}
return{native:a.filter((v,i)=>v===b[i]).length,aligned,best,unlabeled,boundary,weightUpper:P.reduce((n,p)=>n+Math.min(count(a)[p],count(b)[p]),0),widthMultisetMatches:rows.filter(r=>r.map(x=>x[1]).sort((a,b)=>a-b).join()===odd.map(x=>x[1]).sort((a,b)=>a-b).join()).length};
};
const comparisons=all.slice(1).map(cmp);
const day=flatten(C(false)),night=flatten(C(true)),flips=day.flatMap((v,i)=>v===night[i]?[]:[i]);const perSign=Array.from({length:12},(_,s)=>flips.filter(i=>Math.floor(i/30)===s).length);
const seams=info.map(x=>x.runs);
if(info[0].minimumPeriod!==60||info[0].runs!==48||info[2].minimumPeriod!==120||info[3].minimumPeriod!==120||info[2].counts.土!==78||info[3].counts.水!==78||info[2].counts.木!==72||info[2].counts.火!==69||info[2].counts.金!==75)throw Error(JSON.stringify(info));
return {scope:"E1 exact integer-degree cell experiment, E2 received texts. Modern integer centers, no astronomy or historical zodiac alignment; labels refer to planets, not Chinese elements. Arbitrary relabel only negative control.",rows:{I,E,ChaldeanDay:C(false),ChaldeanNight:C(true)},info,comparisons,sect:{changed:flips.length,perSign,flips},old:{seasonRuns:[season.runs.A.length,season.runs.B.length],rulerPairs:ruler.summary.pairs},invariants:{IReflection:"I(59-i)=I(i) on each 60-cell block",CPhase:"triplicity class s mod4 and sect",histogram:"invariant only under equal-cell permutations",runs:"invariant under circle homeomorphism plus bijective relabel"}};
}
const paths=["原始证据/GZ596_司令分段与坐标变换实际输出_chatgpt.json","原始证据/GZ598_量天尺同列时支条件实际输出_chatgpt.json"];
console.log(JSON.stringify(research(...paths.map(p=>JSON.parse(readFileSync(p,'utf8')))),null,2));
