// IR089: IR088 frozen core, compare path endpoint and lexicographic hierarchy. Source blob 5e20dcbc35a87c7fc2f35439058c9457ac39360d
const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",P=[2,4,5,7,5,7,8,10,11,1],E=[4,2,0,0,2,1,1,2,3,3,2,4],SE=[0,0,1,1,2,2,3,3,4,4];
const mod=(x,m=12)=>(x%m+m)%m,T=(x,d)=>mod(x+d),ke=(a,b)=>mod(b-a,5)===2,uniq=a=>[...new Set(a)];
function chart(n,d,policy){
 let s=n%10,b=n%12,p=P[s],u=T(p,d),v=T(b,d);
 let q=[{pos:p,lo:S[s],le:SE[s],up:u},{pos:u,lo:B[u],le:E[u],up:T(u,d)},{pos:b,lo:B[b],le:E[b],up:v},{pos:v,lo:B[v],le:E[v],up:T(v,d)}];
 let base={day:S[s]+B[b],offset:d,lessons:q.map(x=>B[x.up]+"/"+x.lo),positions:q.map(x=>x.pos)};
 if(d===0||(d===6&&!policy.reverse))return {...base,mode:"special-blocked",tr:null};
 let low=q.filter(x=>ke(x.le,E[x.up])),high=q.filter(x=>ke(E[x.up],x.le)),c=low.length?low:high,kind=low.length?"下贼":"上克";
 if(!c.length){
  if(p===b)return {...base,mode:"八专待核",tr:null};
  let remote=uniq(q.slice(1).map(x=>x.up)).filter(x=>ke(E[x],SE[s]));kind="神遥克日";
  if(!remote.length){remote=uniq(q.slice(1).map(x=>x.up)).filter(x=>ke(SE[s],E[x]));kind="日遥克神";}
  if(!remote.length)return {...base,mode:"无克无遥待核",tr:null};
  const bi=remote.filter(x=>x%2===s%2); if(remote.length>1&&bi.length)remote=bi;
  if(remote.length!==1)return {...base,mode:"遥克并列待核",tr:null};
  let a=remote[0];return {...base,mode:kind,tr:[a,T(a,d),T(a,2*d)].map(x=>B[x]).join("")};
 }
 let a=uniq(c.map(x=>x.up)),stage=kind;
 if(a.length>1){let bi=a.filter(x=>x%2===s%2);if(bi.length){a=bi;stage+="比用";}}
 let scores=null;
 if(a.length>1){
  const cc=c.filter(x=>a.includes(x.up));
  // Competing source conventions: strictly intervening vs include occupied starting palace.
  scores=cc.map(x=>{let depth=0;for(let j=mod(x.pos+(policy.start?0:1));j!==x.up;j=mod(j+1)){
    const els=[E[j],...P.flatMap((p,i)=>p===j?[SE[i]]:[])];
    depth+=els.filter(e=>low.length?ke(e,E[x.up]):ke(E[x.up],e)).length;}
    return {up:x.up,from:x.pos,depth,rank:mod(x.pos,3)===2?2:mod(x.pos,3)===0?1:0};
  });
  let pool=scores;let steps=[];for(const key of policy.keys){if(uniq(pool.map(x=>x.up)).length<=1)break;let max=Math.max(...pool.map(x=>x[key]));pool=pool.filter(x=>x[key]===max);steps.push(key);}a=uniq(pool.map(x=>x.up));stage+='涉害'+steps.join('+');if(a.length>1&&policy.tie){let order=s%2?[2,3,0,1]:[0,1,2,3];let pick=order.map(i=>q[i].up).find(x=>a.includes(x));a=[pick];stage+='+先见';}
 }
 if(a.length!==1)return {...base,mode:stage+"并列待核",scores,tr:null};
 let x=a[0];return {...base,mode:stage,scores,tr:[x,T(x,d),T(x,2*d)].map(x=>B[x]).join("")};
}

const policies={strict:{start:false,keys:['depth','rank'],tie:true},inclusive:{start:true,keys:['depth','rank'],tie:true},rank:{start:false,keys:['rank'],tie:true}};
const rows=[];for(let n=0;n<60;n++)for(let d=0;d<12;d++)rows.push({n,d,...Object.fromEntries(Object.entries(policies).map(([k,p])=>[k,chart(n,d,p)]))});
const stats=Object.fromEntries(Object.keys(policies).map(k=>[k,{resolved:rows.filter(r=>r[k].tr).length,stages:Object.fromEntries([...new Set(rows.filter(r=>r[k].mode.includes('涉害')).map(r=>r[k].mode.split('涉害')[1]))].map(s=>[s,rows.filter(r=>r[k].mode.split('涉害')[1]===s).length]))}]));
const n=(day)=>Array.from({length:60},(_,i)=>i).find(i=>S[i%10]+B[i%12]===day);
function byUpper(day,up){let i=n(day),d=mod(B.indexOf(up)-P[i%10]);return rows[i*12+d];}
// Printed pages 13–15, read from page images, grouped dual days expanded.
// The printed heading of 乙卯/亥 and 己丑/己酉/卯 conflicts with its prose;
// do not replace the printed full triplets or infer a corrected text from output.
const headings=[
['甲申','戌','子申辰'],['甲辰','子','寅子戌'],['甲午','子','寅子戌'],['甲辰','未','子巳戌'],['甲辰','戌','子申辰'],
['乙卯','寅','亥酉未'],['乙卯','申','亥卯未'],['乙卯','亥','午丑申','亥'],
['丁卯','巳','亥酉未'],['丁卯','亥','亥卯未'],['己卯','巳','亥酉未'],['己卯','亥','亥卯未'],['己亥','亥','亥卯未'],
['己丑','卯','卯亥未','亥'],['己酉','卯','卯亥未','亥'],
['庚寅','辰','子申辰'],['庚午','辰','子申辰'],['庚辰','午','寅子戌'],['庚午','午','寅子戌'],
['辛卯','寅','亥卯未'],['辛卯','申','亥酉未'],['癸酉','申','亥午丑'],['癸未','酉','卯亥未'],['癸卯','亥','亥酉未']];
const held=headings.map(([day,upper,printed,prose])=>{let r=byUpper(day,upper);return {day,upper,printed,proseInitial:prose??printed[0],alreadyUsed:['甲辰/戌','乙卯/寅','丁卯/巳'].includes(day+'/'+upper),...Object.fromEntries(Object.keys(policies).map(k=>[k,r[k].tr])),inclusiveScores:r.inclusive.scores,rankScores:r.rank.scores};});
const subsets={all:held,newWithinBook:held.filter(x=>!x.alreadyUsed),clear:held.filter(x=>x.proseInitial===x.printed[0]),newClear:held.filter(x=>!x.alreadyUsed&&x.proseInitial===x.printed[0])};
const heldScores=Object.fromEntries(Object.entries(subsets).map(([s,a])=>[s,{n:a.length,...Object.fromEntries(Object.keys(policies).map(k=>[k,a.filter(x=>x[k]===x.printed).length]))}]));
const samples=[['甲辰','戌',[4,5]],['戊辰','子',[4,4]],['丙子','子',[4,4]],['丁卯','巳',[1,5]],['庚子','午',[2,1]],['甲午','辰',[1,1]],['庚戌','子',null]].map(([day,upper,counts])=>{let r=byUpper(day,upper);return {day,upper,counts,strict:r.strict,inclusive:r.inclusive,rank:r.rank};});
const classify=r=>{const s=r.inclusive;if(!s.mode.includes('涉害'))return null;if(s.mode.endsWith('先见'))return '复等';if(!s.mode.includes('+rank'))return '深度';let f=s.scores.filter(x=>x.up===B.indexOf(s.tr[0]));return ['季','仲','孟'][Math.max(...f.map(x=>x.rank))];};
const category=Object.fromEntries(['深度','孟','仲','季','复等'].map(k=>[k,rows.filter(r=>classify(r)===k).length]));
const reverse=['戊辰','戊戌'].map(day=>({day,output:chart(n(day),6,{...policies.inclusive,reverse:true}),expected:'亥巳亥'}));
const differences=rows.filter(r=>r.strict.tr!==r.inclusive.tr).map(r=>({day:r.strict.day,d:r.d,strict:r.strict.tr,inclusive:r.inclusive.tr,rank:r.rank.tr}));
const policyDiff=rows.filter(r=>r.inclusive.tr!==r.rank.tr).map(r=>({day:r.strict.day,d:r.d,inclusive:r.inclusive.tr,rank:r.rank.tr}));
const result={scope:'partial conditional Liuren models; printed case list is within-book check, not independent dated charts',previousSource:'5e20dcbc35a87c7fc2f35439058c9457ac39360d',previousOutput:'c69081ee86412a8547c69f2de626aebfa678dd57',stats,category,bookCounts:{深度:63,孟:9,仲:2,季:0,复等:1},heldScores,held,samples,reverse,differences,policyDiff,tieCases:rows.filter(r=>['孟','仲','季','复等'].includes(classify(r))).map(r=>({day:r.strict.day,d:r.d,category:classify(r),...r.inclusive})),compactRows:rows.map(r=>[r.strict.day,r.d,r.strict.tr,r.inclusive.tr,r.rank.tr,r.inclusive.mode])};
if(held.length!==24||differences.length!==6||category.深度!==63||reverse.some(x=>x.output.tr!==x.expected))throw Error('regression');
console.log(JSON.stringify(result));
