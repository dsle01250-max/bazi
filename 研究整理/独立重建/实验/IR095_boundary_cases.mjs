// IR095; same IR094 proxy, new cases only; V8 execution.
import fs from 'node:fs';
const load=p=>JSON.parse(fs.readFileSync(new URL('../原始结果/'+p,import.meta.url),'utf8'));
const result=((ordinary,fu,special)=>{
const D=7290,Y=2662626/D,C=213018017/583200,n=28613488,mod=(x,m)=>(x%m+m)%m,br="子丑寅卯辰巳午未申酉戌亥",st="甲乙丙丁戊己庚辛壬癸",ls="斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕";
const R=[25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5];
const H=[23,7,11,9.2572,16,18,9.5,18,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5,12.75,9.75,16.25,5.75,6,18.25,9.5];
const terms="冬至 小寒 大寒 立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪".split(" ");
const S=[0,7060,12980,17697,21148,23270,24000,23270,21148,17697,12980,7060,0,-7060,-12980,-17697,-21148,-23270,-24000,-23270,-21148,-17697,-12980,-7060];
const bounds=[["斗",12,1],["女",8,0],["危",16,11],["奎",5,10],["胃",7,9],["毕",12,8],["井",16,7],["柳",9,6],["张",17,5],["轸",12,4],["氐",5,3],["尾",10,2]];
const sum=a=>a.reduce((s,v)=>s+v,0),acc=a=>a.map((_,i)=>sum(a.slice(0,i))),r=acc(R);
function j(y,m,d,greg=false){let a=Math.floor((14-m)/12),z=y+4800-a,x=m+12*a-3;return d+Math.floor((153*x+2)/5)+365*z+Math.floor(z/4)+(greg?-Math.floor(z/100)+Math.floor(z/400)-32045:-32083);}
const gz=j=>st[mod(j+49,10)]+br[mod(j+49,12)];
function winter(n){let N=BigInt(n)*2662626n,day=N/7290n,f=Number(N%7290n),g=mod(Number(day%60n)+15,60);let y=1100+n-28613460-1, candidates=Array.from({length:21},(_,i)=>j(y,12,5+i)).filter(x=>mod(x+49,60)===g);if(candidates.length!==1)throw Error("winter anchor");return {y,n,jdn:candidates[0],f,dayFraction:f/D,gz:gz(candidates[0]),t:candidates[0]+f/D,w:mod(r[3]+7-Number(BigInt(n)*7937n%213018017n)/583200,C)};}
function convert(x){let q=Math.floor(x/(C/4)),z=mod(x,C/4);z=Math.min(z,C/4-z);return x+(q%2===0?-1:1)*z*(101-z)/1000;}

function model(n){
const w=winter(n),next=winter(n+1),starts=r.map(x=>convert(x-w.w)),dw=w.w+convert(-w.w),dn=next.w+convert(-next.w);
const positions=Array.from({length:25},(_,i)=>i*Y/24+(S[i%24]??0)/10000+(dw-dn)*i/24);
const step=Y/24,mapped=bounds.map(([l,d,g])=>({l,d,g,x:starts[ls.indexOf(l)]+d})).sort((a,b)=>a.x-b.x);
const at=t=>{let f=(t-w.t)/step,i=Math.floor(f);if(i<0||i>=24)throw Error("range");let x=positions[i]+(positions[i+1]-positions[i])*(f-i),g=(mapped.findLast(b=>b.x<=x)??mapped.at(-1)).g;return {jie:br[mod(1-Math.floor((i+1)/2),12)],principal:br[mod(1-Math.floor(i/2),12)],stellar:br[g],x,term:terms[i]};};
const events=[...Array.from({length:24},(_,i)=>({t:w.t+i*step,label:terms[i]})),...mapped.filter(b=>b.x>=0&&b.x<positions[24]).map(b=>{let i=positions.findLastIndex(x=>x<=b.x);return {t:w.t+(i+(b.x-positions[i])/(positions[i+1]-positions[i]))*step,label:b.l+b.d};})].sort((a,b)=>a.t-b.t);
return {w,next,at,events};
}
const models=[model(n),model(n+1)];
const idx=s=>Array.from({length:60},(_,i)=>st[i%10]+br[i%12]).indexOf(s);
const cases=[
{id:101,y:1129,m:1,first:[1,22],next:[2,21],firstGz:"庚辰",day:"甲午",g:"子",h:"午",tr:"寅申寅",conditionalYear:true},
{id:102,y:1129,m:4,first:[4,20],next:[5,20],firstGz:"戊申",day:"戊申",dayOfMonth:1,g:"酉",h:"丑",tr:"子申辰"},
{id:103,y:1129,m:6,first:[6,19],next:[7,18],firstGz:"戊申",day:"戊申",g:"未",h:"寅",tr:"卯申丑"},
{id:104,y:1128,m:6,first:[6,30],next:[7,29],firstGz:"甲寅",day:"丙寅",g:"未",h:"寅",tr:"子巳戌"},
{id:105,y:1128,m:11,first:[11,24],next:[12,24],firstGz:"辛巳",day:"戊戌",g:"丑",h:"卯",tr:"丑亥酉"}];
const lookup=(day,g,h)=>{let d=mod(br.indexOf(g)-br.indexOf(h),12);return d===0?fu.rows.find(x=>x.day===day)?.book.tr:ordinary.compactRows.find(r=>r[0]===day&&r[1]===d)?.[3]??special.rows.find(r=>r.book.day===day&&r.book.d===d)?.book.tr??null;};
const keys=["jie","principal","stellar"];
const rows=cases.map(c=>{
let first=j(c.y,...c.first),end=j(c.y,...c.next),offset=mod(idx(c.day)-idx(c.firstGz),60),target=first+offset;
if(gz(first)!==c.firstGz||gz(target)!==c.day||target>=end||c.dayOfMonth!==undefined&&c.dayOfMonth!==offset+1)throw Error("date gate");
let m=models.find(a=>a.w.t<=target-1&&a.next.t>target+2);if(!m)throw Error("model gate");
const window=(a,b)=>{let points=[a,...m.events.filter(e=>e.t>a&&e.t<b).map(e=>e.t),b-1e-7];return Object.fromEntries(keys.map(k=>[k,[...new Set(points.map(t=>m.at(t)[k]))]]));};
let exact=window(target,target+1),wide=window(target-1,target+2),mid=m.at(target+.5),nearest=m.events.map(e=>({...e,delta:e.t-target})).sort((a,b)=>Math.abs(a.delta)-Math.abs(b.delta)).slice(0,3);
return {...c,firstJdn:first,target,offset,dayOfMonth:offset+1,length:end-first,exact,wide,mid,nearest,recordedTransmission:lookup(c.day,c.g,c.h),predictedTransmission:Object.fromEntries(keys.map(k=>[k,wide[k].map(g=>({g,tr:lookup(c.day,g,c.h)}))]))};});
const strict=rows.filter(r=>!r.conditionalYear);
const scores=Object.fromEntries(keys.map(k=>[k,{dayPossible:strict.filter(r=>r.exact[k].includes(r.g)).length,widePossible:strict.filter(r=>r.wide[k].includes(r.g)).length,wideUnique:strict.filter(r=>r.wide[k].length===1&&r.wide[k][0]===r.g).length,wideContrary:strict.filter(r=>!r.wide[k].includes(r.g)).map(r=>r.id)}]));
return {scope:"same frozen IR094 proxy extended one year; consecutive Duan'an cases 101–105, case101 OCR conditional; full day and ±1-day boundary stress; not native 1128/29 calendar",sourceBlob:"63bc6ef93479840b6ff280c1c1a9923a716d196c",inputBlobs:["43edab3b995ea2bcc4a1e63542aa9b628a90ef81","db7a5dae009bbc0343f9a1aa40c7d233c3e14f7b","75212352777e0d2a7c604c09dcf8bf5cf481a3c8"],rows,scores};
})(load('IR089_harm_endpoints.json'),load('IR090_fuyin.json'),load('IR092_missing_lessons.json'));
console.log(JSON.stringify(result,null,2));
