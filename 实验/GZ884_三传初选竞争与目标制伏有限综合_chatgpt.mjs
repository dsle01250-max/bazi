import fs from 'node:fs';
const paths={
  "old": "实验/历推GZ279_实际输出_chatgpt.json",
  "depth": "原始证据/GZ609_涉害76分型实际输出_chatgpt.json",
  "previous": "原始证据/GZ883_午丑申递生跨边克与墓位依赖反证实际输出_chatgpt.json",
  "void": "原始证据/GZ880_天地盘双空与合局局部存留及填实地址反证实际输出_chatgpt.json"
};
function run(old,depth,previous,v){
const checks=[],ok=(b,s)=>{if(!b)throw Error(s);checks.push(s)};
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",E="木火土金水",stemE=[0,0,1,1,2,2,3,3,4,4],branchE=[4,2,0,0,2,1,1,2,3,3,2,4],lodge=[2,4,5,7,5,7,8,10,11,1],mod=(x,n=12)=>(x%n+n)%n,ctrl=(a,b)=>mod(b-a,5)===2;
function slice(day,k){const d=S.indexOf(day[0]),b=B.indexOf(day[1]),f=old.rows.find(x=>x.d===d&&x.b===b&&x.k===k),T=x=>mod(x+k),a=T(lodge[d]),c=T(b),u=[a,T(a),c,T(c)],g=[lodge[d],a,b,c],low=[stemE[d],branchE[a],branchE[b],branchE[c]],lessons=u.map((x,i)=>({i:i+1,upper:B[x],ground:B[g[i]],lower:i===0?S[d]:B[g[i]],upperE:E[branchE[x]],lowerE:E[low[i]],down:ctrl(low[i],branchE[x]),up:ctrl(branchE[x],low[i]),parity:x%2===d%2}));
const lo=lessons.filter(x=>x.down),hi=lessons.filter(x=>x.up),candidate=[...new Set((lo.length?lo:hi).map(x=>x.upper))],par=candidate.filter(x=>B.indexOf(x)%2===d%2);
const voids=v.rows.find(x=>x.day===day&&x.k===k).voids;
const variants=candidate.map(p=>{const t=[B.indexOf(p),T(B.indexOf(p)),T(T(B.indexOf(p)))];return {first:p,trans:t.map(x=>B[x]).join(""),masks:t.map(x=>Number(voids.includes(B[x]))+2*Number(voids.includes(B[mod(x-k)]))).join(""),metalTarget:t.some(x=>branchE[x]===3),fireInTrans:t.some(x=>branchE[x]===1),fireOnDirectUpper:[a,c].some(x=>branchE[x]===1)}});
return {day,k,stemUpper:B[a],branchUpper:B[c],lessons,candidate,parityCandidates:par.length?par:candidate,old:f.t.map(x=>B[x]).join(""),kind:f.kind,voids,variants};}
const yi=["乙丑","乙卯","乙巳","乙未","乙酉","乙亥"].map(d=>slice(d,7)),jia7=slice("甲辰",7),jia8=slice("甲辰",8),d8=depth.rows.find(x=>x.day==="甲辰"&&x.k===8),y=yi.find(x=>x.day==="乙酉");
ok(old.rows.length===720&&previous.rows.length===16,"frozen input counts");
ok(y.candidate.join("")==="午亥"&&y.parityCandidates.join("")==="亥","乙酉 same board two lower controls, polarity picks 亥");
ok(y.old==="亥午丑"&&y.variants.find(x=>x.first==="午").trans==="午丑申","乙酉 alternate rotates first only");
ok(jia7.parityCandidates.join("")==="午"&&jia7.old==="午丑申","甲辰 offset7 ordinary polarity");
ok(jia8.stemUpper==="戌"&&jia8.candidate.join("")==="戌子"&&jia8.old==="子申辰","甲辰 offset8 separate chart");
ok(d8.a.winner==="子"&&d8.z.winner==="子","both frozen depth versions select 子");
ok(!y.variants.find(x=>x.first==="亥").metalTarget&&y.variants.find(x=>x.first==="午").metalTarget,"target existence changes by initial selector");
ok(y.variants.every(x=>x.fireInTrans&&!x.fireOnDirectUpper),"fire in transmission not direct day upper");
ok(y.variants.find(x=>x.first==="午").masks==="120","alternate mask from same void pair and geometry");
ok(yi.filter(x=>x.old==="午丑申").length===4,"four of six Yi days match roster sequence in frozen method");
return {scope:"eight selected addresses; no global regeneration; source list not exhaustive",yi,jia7,jia8,depth:{ex:d8.a,inc:d8.z,candidates:d8.c.map(x=>({u:x.u,ex:x.ex,inc:x.inc,rank:x.rank})),tableOld:d8.table},checks};}
console.log(JSON.stringify(run(...Object.values(paths).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
