import {readFileSync} from 'node:fs';
function run(old,age){
const g="坤震坎兑艮离巽乾",z="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n,seq=Array.from({length:8},(_,i)=>i),norm=s=>s.replace(/離/g,"离").replace(/兌/g,"兑");
const ghost=old.rows.filter(x=>x.role==="鬼吏").map(x=>({q:x.q,y:x.dest,x:g.indexOf(x.q),v:g.indexOf(x.dest)}));
const ax=(a,x)=>((x&1)?a[0]:0)^((x&2)?a[1]:0)^((x&4)?a[2]:0);
const histogram={},invertibleHist={};let count=0,inv=0,best=0,ibest=0;
for(let a of seq)for(let b of seq)for(let c of seq)for(let d of seq){let mat=[a,b,c],f=x=>ax(mat,x)^d,k=ghost.filter(x=>f(x.x)===x.v).length;count++;histogram[k]=(histogram[k]||0)+1;best=Math.max(best,k);if(new Set(seq.map(f)).size===8){inv++;invertibleHist[k]=(invertibleHist[k]||0)+1;ibest=Math.max(ibest,k);}}
const inputXor=ghost.reduce((x,y)=>x^y.x,0),outputXor=ghost.reduce((x,y)=>x^y.v,0);
const tomb=[{q:"离",raw:"亥",waterEarth:"戌",fireEarth:"戌",sector:"午"},{q:"坤",raw:"辰",waterEarth:"辰",fireEarth:"戌",sector:"未申"},{q:"乾",raw:"丑",waterEarth:"丑",fireEarth:"丑",sector:"戌亥"},{q:"坎",raw:"辰",waterEarth:"辰",fireEarth:"辰",sector:"子"}];
const tombStats={waterEarth:tomb.filter(x=>x.raw===x.waterEarth).length,fireEarth:tomb.filter(x=>x.raw===x.fireEarth).length,sector:tomb.filter(x=>x.sector.includes(x.raw)).length,nonGrave:tomb.filter(x=>!"辰戌丑未".includes(x.raw)).map(x=>x.q)};
const legacy=["大清","赤虚","游咸","飞揰","通光■","云霄","温独","微供","高仓"],sky=["赤虚","游盛","飞柱","通光","云贾","温土","微精","太仓","太清"],stars=["罗睺","土","水","金","日","火","计都","月","木"];
const nameRows=stars.map((v,i)=>({star:v,ageClass:i+1,raw:legacy[i],same:sky[i],previous:sky[mod(i-1,9)],literalSame:legacy[i]===sky[i],literalPrevious:legacy[i]===sky[mod(i-1,9)]}));
const anchors=sky.slice(0,3).map((v,i)=>({sky:v,nineSkyAge:i+1,sameAge:stars[i],t1311Star:stars[i+1],t1311Raw:legacy[i+1],shift:1,status:i===0?"exact":"variant candidate"}));
const phase=Array.from({length:360},(_,i)=>{let n=i+1,q=norm(age.age[i%40].m),nine=i%9,branch=i%12;return {n,q,nine,branch}});
const keys=(r,ks)=>r.map(x=>ks.map(k=>x[k]).join(":")),unique=(r,ks)=>new Set(keys(r,ks)).size;
const joint={guaNine:unique(phase,["q","nine"]),nineBranch:unique(phase,["nine","branch"]),guaBranch:unique(phase,["q","branch"]),all:unique(phase,["q","nine","branch"]),qCounts:Object.fromEntries(Array.from(g,q=>[q,unique(phase.filter(x=>x.q===q),["nine"])]))};
const uncertain=old.uncertain.map(x=>({...x,status:x.q==="离"&&x.n===70?"explicit transcription conflict; not merely snippet truncation":"unresolved fragment"}));
const tests={plane:inputXor===0&&outputXor===6,affine:count===4096&&best===3,bijective:inv===1344&&ibest===3,tomb:tombStats.waterEarth===3&&tombStats.fireEarth===2&&tombStats.sector===0&&tombStats.nonGrave.join()==="离",anchor:anchors.every(x=>x.shift===1)&&anchors[0].sky===anchors[0].t1311Raw,ageSource:age.age.slice(0,200).every((x,i)=>norm(x.m)===norm(age.age[i%40].m)),joint:joint.guaNine===72&&joint.nineBranch===36,allNine:Object.values(joint.qCounts).every(x=>x===9),crt:phase.every(x=>x.nine%3===x.branch%3),counter:uncertain.some(x=>x.n===70&&x.q!==x.gated),coverage:unique(phase,["q"])===8};
for(let [k,v] of Object.entries(tests))if(!v)throw Error(k);
return {ghost,inputXor,outputXor,histogram,invertibleHist,count,inv,best,ibest,tomb,tombStats,nameRows,anchors,phase,joint,uncertain,tests};
}
const get=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
console.log(JSON.stringify(run(get("原始证据/GZ998_考命书游年年龄留出与八卦多角色掩码实际输出_chatgpt.json"),get("原始证据/GZ777_五行大义游年十数门控与六甲年立及三爻转换实际输出_chatgpt.json")),null,2));
