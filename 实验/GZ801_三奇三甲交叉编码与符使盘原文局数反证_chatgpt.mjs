import fs from "node:fs";
function experiment(old){
 const checks=[],ck=(s,b)=>{if(!b)throw Error(s);checks.push(s)},mod=(n,m)=>(n%m+m)%m,w=n=>1+mod(n-1,9),ring=old.ring;
 const raw=[["乙",[1,0]],["丙",[5,2]],["丁",[4,5]]],norm=[["乙",[1,3]],["丙",[0,2]],["丁",[4,5]]],three=[["仲",[0,3]],["孟",[2,5]],["季",[1,4]]];
 const assignments=(pairs,q)=>pairs.filter(r=>r[1].includes(q)).map(r=>r[0]);
 const qrows=Array.from({length:6},(_,q)=>({q,head:"甲"+"子戌申午辰寅"[q],yi:"戊己庚辛壬癸"[q],raw:assignments(raw,q),qi:assignments(norm,q)[0],group:assignments(three,q)[0]}));
 ck("Taibai literal omission and duplication",qrows[3].raw.length===0&&qrows[5].raw.length===2);
 ck("normalized six states each single",qrows.every(r=>r.qi&&r.group));
 ck("joint three-Qi and three-Jia labels invertible",new Set(qrows.map(r=>r.qi+r.group)).size===6);
 const joint=Array.from({length:60},(_,t)=>({t,q:Math.floor(t/10),r:t%10,qi:qrows[Math.floor(t/10)].qi,group:qrows[Math.floor(t/10)].group}));
 ck("one ternary plus r 30, both plus r 60",new Set(joint.map(r=>r.qi+r.r)).size===30&&new Set(joint.map(r=>r.group+r.r)).size===30&&new Set(joint.map(r=>r.qi+r.group+r.r)).size===60);
 const cycle=[0,2,5,4,1,3,0];ck("alternating six cycle",cycle.slice(0,-1).every((q,i)=>assignments(i%2?three:norm,q)[0]===assignments(i%2?three:norm,cycle[i+1])[0]));
 const A=[0,-1,-2,-3,0,1,2,3,4,5],read=(K,s,t)=>{let q=Math.floor(t/10),r=t%10,o=w(K+s*q);return {o,v:r===0?o:w(K+s*A[r]),vRel:w(o+s*A[r]),d:w(o+s*r)}};
 ck("frozen GZ800 same addressing",old.rows.every(r=>{let s=read(1,1,r.t);return s.o===r.o&&s.v===r.v&&s.vRel===r.vRel&&s.d===r.d}));
 const cases=[
 ["景祐","乙庚丁亥",3,1,23,"乙",3,9],
 ["景祐","丙辛壬辰",3,-1,28,"乙",3,9],
 ["景祐","丁壬丙午",5,1,42,"丙",0,1],
 ["景祐","丙辛己亥",5,1,35,"丁",4,4],
 ["武经","乙庚丁亥",5,1,23,"乙",3,9],
 ["武经","丁壬丙午",5,1,42,"丙",0,1],
 ["武经","丙辛己亥",5,1,35,"丁",4,4],
 ["演义","甲己庚午",9,1,6,"乙",3,3],
 ["演义","丙辛壬辰",3,-1,28,"乙",3,9],
 ["演义","乙庚戊寅",9,1,14,"丁",4,4]
 ].map(([source,time,K,s,t,qi,qt,p])=>{
 let a=read(K,s,t),base=w(K+s*A["甲乙丙丁".indexOf(qi)]),earth=w(K+s*qt),inferred=w(p-s*qt);
 let project=(x,host)=>x===5?host:x;
 let models=ring.map(host=>{let from=project(a.o,host),to=project(a.v,host),src=project(base,host),delta=mod(ring.indexOf(to)-ring.indexOf(from),8);return {host,pred:ring[mod(ring.indexOf(src)+delta,8)],delta}});
 return {source,time,K,s,t,qi,qt,p,...a,base,earth,inferred,addressMatch:earth===p,center:[a.o,a.v,base].includes(5),models};
 });
 ck("all source pairing identities match normalized table",cases.every(r=>qrows[r.qt].qi===r.qi));
 const scores={};for(let name of ["景祐","武经","演义"]){let a=cases.filter(r=>r.source===name);scores[name]={n:a.length,address:a.filter(r=>r.addressMatch).length,placement:a.filter(r=>!r.center&&r.models[0].pred===r.p).length,center:a.filter(r=>r.center).length,both:a.filter(r=>!r.center&&r.addressMatch&&r.models[0].pred===r.p).length}}
 ck("literal address inconsistencies 1/4 0/3 3/3",scores["景祐"].address===1&&scores["武经"].address===0&&scores["演义"].address===3);
 ck("three Ming examples reproduce both address and placement without center",scores["演义"].both===3);
 ck("Jingyou three noncenter placement matches",scores["景祐"].placement===3&&scores["景祐"].center===1);
 const mismatch=cases.filter(r=>!r.addressMatch);ck("address mismatch cannot be repaired by star-center host",mismatch.every(r=>r.earth!==r.p));
 return {scope:"received electronic source variants; normalized pairing conditional; named hypothetical examples not dated historical charts. Ring and fixed plate addresses reused from GZ800. Inferred K algebra diagnostic not emendation. Center models simple projection candidates not native rule. Shared source examples not independent.",checks,qrows,raw,norm,three,cycle,joint,cases,scores};
}
const prior=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ800_太白阴经符使双旋转与丁卯局反证及八神环序实际输出_chatgpt.json","utf8"));
console.log(JSON.stringify(experiment(prior),null,2));
