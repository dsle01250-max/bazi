// IR092: inherited IR089 output, new unresolved-domain only. Node CLI entry; actually executed in V8.
import fs from 'node:fs';
const data=JSON.parse(fs.readFileSync(new URL('../原始结果/IR089_harm_endpoints.json',import.meta.url),'utf8'));
const result=(()=>{
const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",P=[2,4,5,7,5,7,8,10,11,1],E=[4,2,0,0,2,1,1,2,3,3,2,4],SE=[0,0,1,1,2,2,3,3,4,4],mod=x=>(x%12+12)%12,ke=(a,b)=>(b-a+5)%5===2;
function state(day,d){let s=S.indexOf(day[0]),b=B.indexOf(day[1]),p=P[s],u=mod(p+d),v=mod(b+d),w=mod(b+2*d),q=[u,mod(u+d),v,w],lower=[SE[s],E[u],E[b],E[v]],direct=q.some((x,i)=>ke(E[x],lower[i])||ke(lower[i],E[x])),remote=q.slice(1).some(x=>ke(E[x],SE[s])||ke(SE[s],E[x]));return {s,b,p,u,v,w,q,direct,remote,distinct:new Set(q).size};}
function calc(day,d,mode='book'){let {s,b,p,u,v,w,q,direct,remote,distinct}=state(day,d);if(direct||p!==b&&remote)throw Error('gate '+day+d);let kind=p===b?'八专':distinct===3?'别责':distinct===4?'昴星':'异常';if(kind==='异常')throw Error('gate');let a=kind==='八专'?s%2?mod(w-2):mod(u+2):kind==='别责'?s%2?mod(b+4):mod(P[(s+5)%10]+d):mod(9+(s%2?-d:d));
if(mode==='bothForward'&&kind==='昴星')a=mod(9+d);
if(mode==='rotateTriad'&&kind==='别责'&&s%2)a=mod(b+4+d);
if(mode==='exclusiveThree'&&kind==='八专')a=s%2?mod(w-3):mod(u+3);
let tr=mode==='ordinary'?[a,mod(a+d),mod(a+2*d)]:[a,kind==='昴星'?(s%2?u:v):u,kind==='昴星'?(s%2?v:u):u];
return {day,d,upper:B[u],kind,subtype:kind==='昴星'?(s%2?'冬蛇掩目':'虎视'):kind==='八专'&&tr.every(x=>x===u)?'独足':kind,tr:tr.map(x=>B[x]).join(''),distinct,remote,lessons:q.map(x=>B[x])};}
const unresolved=data.compactRows.filter(r=>r[3]===null&&r[1]!==0&&r[1]!==6);
const modes=['book','bothForward','rotateTriad','exclusiveThree','ordinary'];
const rows=unresolved.map(([day,d])=>Object.fromEntries(modes.map(k=>[k,calc(day,d,k)])));
// Read visible printed table cells by day and stem-upper. Repeated/cross-column cells
// use the printed page on which the transmission is visible. Rule examples separate.
const obs=[
[31,'戊辰','午','寅午午'],[31,'己巳','申','申申午'],[31,'庚午','酉','戌未酉'],[31,'辛未','丑','亥丑丑'],[31,'辛未','未','亥未未'],[31,'辛未','亥','申亥申'],
[33,'丁丑','辰','子辰戌'],[33,'丁丑','戌','午戌辰'],[33,'戊寅','酉','丑午酉'],
[34,'癸未','寅','申寅申'],
[36,'丁亥','戌','午戌寅'],[36,'戊子','丑','巳申丑'],[36,'己丑','辰','子辰戌'],[36,'己丑','戌','午戌辰'],
[37,'辛卯','未','子未子'],[38,'乙未','寅','亥寅巳'],[38,'乙未','卯','戌卯午'],[38,'丁酉','巳','丑巳巳'],
[39,'辛丑','丑','巳丑丑'],[39,'辛丑','未','巳未未'],
[41,'丁未','巳','丑巳巳'],[41,'丁未','午','卯午午'],[41,'丁未','辰','亥辰辰'],[41,'丁未','戌','亥戌戌'],[41,'戊申','午','戌酉午'],
[42,'己酉','午','戌午申'],
[43,'甲寅','午','申午午'],[43,'甲寅','亥','丑亥亥'],
[44,'丙辰','午','亥午午'],[44,'戊午','午','寅午午'],
[44,'己未','巳','丑巳巳'],[44,'己未','午','卯午午'],[44,'己未','申','未申申'],[44,'己未','酉','酉酉酉'],[44,'己未','辰','亥辰辰'],[44,'己未','戌','亥戌戌'],
[45,'庚申','丑','卯丑丑'],[45,'庚申','未','酉未未'],[45,'庚申','酉','亥酉酉'],[45,'庚申','亥','丑亥亥'],[45,'辛酉','酉','丑酉酉']
];
const examples=[['戊寅','酉','丑午酉'],['丁亥','戌','午戌寅'],['丙辰','午','亥午午'],['辛酉','酉','丑酉酉'],['甲寅','亥','丑亥亥'],['丁未','戌','亥戌戌'],['己未','酉','酉酉酉']];
const observed=obs.map(([page,day,upper,expected])=>{let d=mod(B.indexOf(upper)-P[S.indexOf(day[0])]),r=rows.find(x=>x.book.day===day&&x.book.d===d);if(!r)throw Error('not in new domain '+day+upper);return {page,day,upper,d,expected,constructing:examples.some(e=>e[0]===day&&e[1]===upper),pred:Object.fromEntries(modes.map(k=>[k,r[k].tr]))};});
if(new Set(observed.map(r=>r.day+r.upper)).size!==observed.length)throw Error('duplicates');
const scores=Object.fromEntries(modes.map(k=>[k,{match:observed.filter(r=>r.pred[k]===r.expected).length,n:observed.length,held:observed.filter(r=>!r.constructing&&r.pred[k]===r.expected).length,heldN:observed.filter(r=>!r.constructing).length,errors:observed.filter(r=>r.pred[k]!==r.expected).map(r=>[r.day,r.upper,r.expected,r.pred[k]])}]));
const counts=Object.fromEntries(['虎视','冬蛇掩目','别责','八专','独足'].map(k=>[k,rows.filter(r=>r.book.subtype===k).length]));
const bookCounts={'虎视':4,'冬蛇掩目':12,'别责':9,'八专':15,'独足':1};
const inherited=data.compactRows.filter(r=>r[3]!==null).length;
const gate=rows.map(r=>{let {b,p,distinct}=state(r.book.day,r.book.d),gap=mod(b-p),pred=gap===0?2:gap===r.book.d||gap===mod(-r.book.d)?3:4;return {day:r.book.day,d:r.book.d,gap,distinct,pred};});
const out={scope:'new 41 unresolved states only; historical table checks on visible cells, same book; no dated chart validation; prior 120 special states inherited from prior reports, not rerun',priorBlob:'43edab3b995ea2bcc4a1e63542aa9b628a90ef81',inheritedOrdinary:inherited,inheritedFuyin:60,inheritedReverse:60,coverage:inherited+120+rows.length,counts,bookCounts,observed,scores,examples:examples.map(([day,upper,tr])=>({day,upper,tr,actual:calc(day,mod(B.indexOf(upper)-P[S.indexOf(day[0])])).tr})),unread:rows.filter(r=>!observed.some(o=>o.day===r.book.day&&o.d===r.book.d)).map(r=>r.book),negativeDiff:Object.fromEntries(modes.slice(1).map(k=>[k,rows.filter(r=>r[k].tr!==r.book.tr).length])),remoteSuppressed:rows.filter(r=>r.book.kind==='八专'&&r.book.remote).map(r=>r.book),gate,rows};
if(out.coverage!==720||rows.length!==41||out.examples.some(r=>r.actual!==r.tr)||gate.some(r=>r.distinct!==r.pred)||out.unread.length||scores.book.match!==41||Object.keys(counts).some(k=>counts[k]!==bookCounts[k]))throw Error('coverage or table mismatch');
return out;
})();
console.log(JSON.stringify(result,null,2));
