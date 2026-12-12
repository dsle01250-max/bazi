// IR091: frozen IR089 core and saved prior results; run with Node from IR tree.
import fs from 'node:fs';
const data=JSON.parse(fs.readFileSync(new URL('../原始结果/IR089_harm_endpoints.json',import.meta.url),'utf8'));
const fy=JSON.parse(fs.readFileSync(new URL('../原始结果/IR090_fuyin.json',import.meta.url),'utf8'));
const result=(()=>{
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


const policies={strict:{start:false,keys:['depth','rank'],tie:true,reverse:true},inclusive:{start:true,keys:['depth','rank'],tie:true,reverse:true},rank:{start:false,keys:['rank'],tie:true,reverse:true}};
const horse=b=>mod(2-3*b);
const str=a=>a.map(x=>B[x]).join('');
const rows=Array.from({length:60},(_,n)=>{let s=n%10,b=n%12,p=P[s],u=T(p,6),v=T(b,6);const q=[[SE[s],E[u]],[E[u],E[p]],[E[b],E[v]],[E[v],E[b]]];const has=q.some(([a,b])=>ke(a,b)||ke(b,a));const ordinary=Object.fromEntries(Object.entries(policies).map(([k,x])=>[k,chart(n,6,x)]));let out=has?ordinary.inclusive.tr:str([horse(b),v,u]);return {n,day:S[s]+B[b],upper:B[u],hasKe:has,samePalace:p===b,ordinary,output:out,kind:has?'无依':'无亲',reverseHorse:has?out:str([horse(v),v,u]),swap:has?out:str([horse(b),u,v]),forceRecursion:has?out:str([horse(b),T(horse(b),6),horse(b)])}});
const table=[[30,'甲子','申','寅申寅'],[30,'乙丑','戌','戌辰戌'],[30,'丙寅','亥','寅申寅'],[30,'丁卯','丑','卯酉卯'],[31,'戊辰','亥','亥巳亥'],[31,'己巳','丑','巳亥巳'],[31,'庚午','寅','寅申寅'],[31,'辛未','辰','巳丑辰'],[33,'丁丑','丑','亥未丑'],[36,'己丑','丑','亥未丑'],[39,'辛丑','辰','亥未辰'],[41,'丁未','丑','巳丑丑'],[44,'己未','丑','巳丑丑'],[42,'庚戌','寅','寅申寅'],[39,'戊戌','亥','亥巳亥'],[43,'甲寅','申','寅申寅'],[43,'癸丑','未','未丑未'],[43,'乙卯','戌','卯酉卯']].map(([page,day,upper,expected])=>{let r=rows.find(x=>x.day===day);if(r.upper!==upper)throw Error('upper');return {page,day,upper,expected,construction:['庚戌','辛丑','辛未','丁未','己未','戊辰','戊戌'].includes(day),hasKe:r.hasKe,actual:r.output,strict:r.hasKe?r.ordinary.strict.tr:r.output,rank:r.hasKe?r.ordinary.rank.tr:r.output,swap:r.swap,reverseHorse:r.reverseHorse,forceRecursion:r.forceRecursion};});
const stats={total:rows.length,hasKe:rows.filter(r=>r.hasKe).length,noKe:rows.filter(r=>!r.hasKe).length,ordinaryResolved:rows.filter(r=>r.hasKe&&r.output).length,naiveNoKeResolved:rows.filter(r=>!r.hasKe&&r.ordinary.inclusive.tr).length,policyDiff:rows.filter(r=>r.hasKe&&r.ordinary.strict.tr!==r.output).length,rankDiff:rows.filter(r=>r.hasKe&&r.ordinary.rank.tr!==r.output).length,allDistinctNoKe:rows.filter(r=>!r.hasKe&&new Set(r.output).size===3).length,allNoKeFirstNotPalindromic:rows.filter(r=>!r.hasKe&&r.output[0]!==r.output[2]).length,tableScore:Object.fromEntries(['actual','strict','rank','swap','reverseHorse','forceRecursion'].map(k=>[k,table.filter(r=>r[k]===r.expected).length])),newTable:table.filter(r=>!r.construction).length,newMatch:table.filter(r=>!r.construction&&r.actual===r.expected).length};
const oldOrdinary=data.compactRows.filter(r=>r[3]!==null);
if(oldOrdinary.some(r=>r[1]===0||r[1]===6)||new Set(oldOrdinary.map(r=>r[0]+'/'+r[1])).size!==oldOrdinary.length)throw Error('overlap');
const fuyinKeys=new Set(fy.rows.map(r=>r.day));if(fuyinKeys.size!==60||fy.rows.some(r=>!r.book.tr))throw Error('fuyin coverage');
const unresolved=data.compactRows.filter(r=>r[3]===null&&r[1]!==0&&r[1]!==6);
const coverage={ordinary:oldOrdinary.length,previousFuyin:fuyinKeys.size,reverse:rows.filter(r=>r.output).length,total:oldOrdinary.length+fuyinKeys.size+rows.filter(r=>r.output).length,remaining:unresolved.length,remainingModes:Object.fromEntries([...new Set(unresolved.map(r=>r[5]))].map(k=>[k,unresolved.filter(r=>r[5]===k).length]))};
const result={scope:'conditional reverse-transmission model; verified image readings from one book; inherited other modules not revalidated here',previousSource:'a1e27a6a0f6da17e3f0cffa069225914ac354702',previousResults:['43edab3b995ea2bcc4a1e63542aa9b628a90ef81','db7a5dae009bbc0343f9a1aa40c7d233c3e14f7b'],stats,coverage,table,noKe:rows.filter(r=>!r.hasKe).map(r=>({day:r.day,upper:r.upper,output:r.output,ordinary:r.ordinary.inclusive.tr,samePalace:r.samePalace,swap:r.swap,reverseHorse:r.reverseHorse,forceRecursion:r.forceRecursion})),disagreement:rows.filter(r=>r.hasKe&&(r.ordinary.strict.tr!==r.output||r.ordinary.rank.tr!==r.output)).map(r=>({day:r.day,output:r.output,strict:r.ordinary.strict.tr,rank:r.ordinary.rank.tr})),rows,horseMap:Array.from({length:4},(_,k)=>({triad:[k,k+4,k+8].map(x=>B[x]).join(''),horse:B[horse(k)]})),unresolved};
if(stats.hasKe!==54||stats.noKe!==6||stats.ordinaryResolved!==54||stats.tableScore.actual!==18||coverage.total+coverage.remaining!==720)throw Error('regression');
return result;

})();
console.log(JSON.stringify(result,null,2));
