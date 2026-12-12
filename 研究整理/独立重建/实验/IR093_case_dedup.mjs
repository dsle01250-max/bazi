// IR093: saved outputs baseline, new position-dedup intervention; Node entry, actually run in V8.
import fs from 'node:fs';
const load=n=>JSON.parse(fs.readFileSync(new URL('../原始结果/'+n,import.meta.url),'utf8'));
const result=((prior,fu,special)=>{
// IR089: IR088 frozen core, compare path endpoint and lexicographic hierarchy. Source blob 5e20dcbc35a87c7fc2f35439058c9457ac39360d
const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",P=[2,4,5,7,5,7,8,10,11,1],E=[4,2,0,0,2,1,1,2,3,3,2,4],SE=[0,0,1,1,2,2,3,3,4,4];
const mod=(x,m=12)=>(x%m+m)%m,T=(x,d)=>mod(x+d),ke=(a,b)=>mod(b-a,5)===2,uniq=a=>[...new Set(a)];
function chartDedup(n,d,policy){
 let s=n%10,b=n%12,p=P[s],u=T(p,d),v=T(b,d);
 let q=[{pos:p,lo:S[s],le:SE[s],up:u},{pos:u,lo:B[u],le:E[u],up:T(u,d)},{pos:b,lo:B[b],le:E[b],up:v},{pos:v,lo:B[v],le:E[v],up:T(v,d)}];
 let base={day:S[s]+B[b],offset:d,lessons:q.map(x=>B[x.up]+"/"+x.lo),positions:q.map(x=>x.pos)};
 if(d===0||(d===6&&!policy.reverse))return {...base,mode:"special-blocked",tr:null};
 let eligible=q.filter((x,i)=>q.findIndex(y=>y.pos===x.pos)===i);let low=eligible.filter(x=>ke(x.le,E[x.up])),high=eligible.filter(x=>ke(E[x.up],x.le)),c=low.length?low:high,kind=low.length?"下贼":"上克";
 if(!c.length){
  if(p===b)return {...base,mode:"八专待核",tr:null};
  let remote=uniq(eligible.slice(1).map(x=>x.up)).filter(x=>ke(E[x],SE[s]));kind="神遥克日";
  if(!remote.length){remote=uniq(eligible.slice(1).map(x=>x.up)).filter(x=>ke(SE[s],E[x]));kind="日遥克神";}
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


const pol={start:true,keys:['depth','rank'],tie:true};
const lookup=(day,d)=>d===0?fu.rows.find(x=>x.day===day).book.tr:prior.compactRows.find(r=>r[0]===day&&r[1]===d)?.[3]??special.rows.find(r=>r.book.day===day&&r.book.d===d)?.book.tr??null;
const cases=[
[1,'己卯','寅','酉','巳戌卯'],[2,'戊申','子','申','辰申子'],[3,'癸丑','辰','辰','丑戌未'],[4,'庚寅','辰','未','巳寅亥'],[5,'辛卯','子','未','卯申丑'],[6,'辛巳','辰','亥','卯申丑'],[7,'乙巳','戌','亥','辰卯寅'],[8,'庚辰','午','寅','辰申子'],[9,'壬寅','丑','申','子巳戌'],[147,'丁酉','申','辰','亥卯未']];
const row=(day,d)=>{let n=Array.from({length:60},(_,i)=>i).find(i=>S[i%10]+B[i%12]===day),r=chartDedup(n,d,pol),old=lookup(day,d);return {day,d,old,new:r.tr??old,mode:r.mode,lessons:r.lessons,positions:r.positions,rawNew:r.tr}};
const rows=cases.map(([id,day,g,h,obs])=>({id,g,h,obs,...row(day,mod(B.indexOf(g)-B.indexOf(h)))}));
const changed=prior.compactRows.filter(r=>r[1]!==0&&r[1]!==6).map(([day,d])=>row(day,d)).filter(r=>r.old!==r.new);
// Table values from Tan Yuan electronic text, retrieved after freezing new candidate.
const target=[['丁卯',4,'亥卯未'],['戊寅',3,'申亥寅'],['乙酉',7,'亥午丑'],['癸卯',10,'亥酉未'],['乙巳',11,'卯寅丑']];
const competing=changed.map(r=>({...r,table:target.find(t=>t[0]===r.day&&t[1]===r.d)?.[2]}));
const idx=x=>Array.from({length:60},(_,n)=>S[n%10]+B[n%12]).indexOf(x);
const gz=n=>S[n%10]+B[n%12];
const calend=[{case:1,year:1129,month:11,first:'乙巳',length:30,dayOfMonth:4,recorded:'己卯'},{case:7,year:1129,month:2,first:'庚戌',length:29,dayOfMonth:null,recorded:'乙巳'},{case:8,year:1128,month:6,first:'甲寅',length:29,dayOfMonth:27,recorded:'庚辰'}].map(r=>({...r,dayFromGz:mod60(idx(r.recorded)-idx(r.first))+1,computed:r.dayOfMonth===null?null:gz(mod60(idx(r.first)+r.dayOfMonth-1)),possibleWithinMonth:mod60(idx(r.recorded)-idx(r.first))<r.length}));
function mod60(x){return (x%60+60)%60}
const summary={old:rows.filter(r=>r.old===r.obs).length,new:rows.filter(r=>r.new===r.obs).length,changed:changed.length,oldTanYuan:competing.filter(r=>r.old===r.table).length,newTanYuan:competing.filter(r=>r.new===r.table).length};
if(summary.old!==9||summary.new!==10||summary.changed!==5||summary.oldTanYuan!==5||summary.newTanYuan!==0)throw Error('regression');
return {scope:'transmission-only, inherited outputs and candidate dedup gate, not an end-to-end dated chart; new rule not globally substituted',inputBlobs:{core:'a1e27a6a0f6da17e3f0cffa069225914ac354702',ordinary:'43edab3b995ea2bcc4a1e63542aa9b628a90ef81',fuyin:'db7a5dae009bbc0343f9a1aa40c7d233c3e14f7b',special:'75212352777e0d2a7c604c09dcf8bf5cf481a3c8'},summary,rows,competing,calend};

})(load('IR089_harm_endpoints.json'),load('IR090_fuyin.json'),load('IR092_missing_lessons.json'));
console.log(JSON.stringify(result,null,2));
