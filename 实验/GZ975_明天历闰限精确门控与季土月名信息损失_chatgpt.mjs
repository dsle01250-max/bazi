// GZ975 independent delta from frozen GZ354/GZ974.
import fs from 'node:fs';
const calc = function(old,soil){
const checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)},mod=(a,b)=>(a%b+b)%b,div=(a,b)=>(a-mod(a,b))/b;
const Y=BigInt(old.Y),D=BigInt(old.D),M=120n*BigInt(old.M),day=120n*D,Q=10n*Y,delta=Q-M,limit=M-delta,zero=BigInt(old.epoch.find(x=>x.n==="711760").n)*120n*Y;
const civilMonth=t=>{const d=div(t,day),q=div(d*day,M);return div((q+1n)*M,day)===d?q+1n:q};
const events=Array.from({length:725},(_,i)=>{let k=i-2,t=zero+BigInt(k)*Q;return {k,exact:div(t,M),civil:civilMonth(t),r:mod(t,M),day:div(t,day)}});
const map=(mode)=>{const m=new Map();for(let i=0;i<events.length-1;i++){const a=events[i],b=events[i+1];let q=a[mode];m.set(String(q),{name:Number(mod(BigInt(a.k)+10n,12n))+1,leap:false,k:a.k});for(let l=q+1n;l<b[mode];l++)m.set(String(l),{name:Number(mod(BigInt(a.k)+10n,12n))+1,leap:true,k:a.k});}return m};
const exact=map("exact"),civil=map("civil"),f=(map,q)=>{let a=map.get(q);if(!a)throw Error("missing "+q);return a};
const gates=events.slice(2,722).map((a,k)=>{const b=events[k+3],threshold=a.r>=limit;return {k,phase:String(a.r),exactLeap:b.exact-a.exact===2n,civilLeap:b.civil-a.civil===2n,threshold,exactMonth:String(a.exact),civilMonth:String(a.civil)}});
const rows=soil.rows.map(x=>{const A=f(exact,x.start.month),B=f(exact,x.end.month),C=f(civil,x.start.civilMonth),E=f(civil,x.end.civilMonth);const sameLabel=(a,b)=>a.name===b.name&&a.leap===b.leap;return {year:x.year,s:x.s,start:{exact:A,civil:C,month:x.start.month,civilMonth:x.start.civilMonth,day:x.start.lunarDay},end:{exact:B,civil:E,month:x.end.month,civilMonth:x.end.civilMonth,day:x.end.lunarDay},exactCross:x.exactCross,civilCross:x.civilCross,exactLeap:A.leap||B.leap,civilLeap:C.leap||E.leap,exactRepeatedName:x.exactCross&&A.name===B.name,civilRepeatedName:x.civilCross&&C.name===E.name,labelDiff:!sameLabel(A,C)||!sameLabel(B,E)}});
const cases=rows.filter(x=>x.exactRepeatedName||x.civilRepeatedName||x.labelDiff);
const principalMoved=gates.filter(x=>x.exactMonth!==x.civilMonth).length,gateDiff=gates.filter(x=>x.exactLeap!==x.civilLeap).length,exactLeap=gates.filter(x=>x.exactLeap).length,civilLeap=gates.filter(x=>x.civilLeap).length;
const lcmCheck=BigInt(old.steps.find(x=>x.name==="闰限").computed.n)*120n===limit*BigInt(old.steps.find(x=>x.name==="闰限").computed.d);
check("source leap limit exact",lcmCheck);
check("source monthly excess exact",BigInt(old.steps.find(x=>x.name==="月闰").computed.n)*120n===delta*BigInt(old.steps.find(x=>x.name==="月闰").computed.d));
check("principal qi gaps one or two lunations",events.slice(0,-1).every((a,i)=>["exact","civil"].every(k=>[1n,2n].includes(events[i+1][k]-a[k]))));
check("threshold predicts every exact empty month",gates.every(x=>x.threshold===x.exactLeap));
check("reuse all 240 GZ974 seasonal windows",rows.length===240);
check("all exact and civil labels resolved",rows.every(x=>x.start.exact&&x.end.exact&&x.start.civil&&x.end.civil));
check("label-only fails to preserve month identity",rows.some(x=>x.exactRepeatedName||x.civilRepeatedName));
check("civil and exact gate not interchangeable",gateDiff>0);
check("all repeated names correspond to leap successor",rows.every(x=>(!x.exactRepeatedName||x.end.exact.leap)&&(!x.civilRepeatedName||x.end.civil.leap)));
check("exact cross identities preserved",rows.filter(x=>x.exactCross).length===soil.summary.cross&&rows.filter(x=>x.civilCross).length===soil.summary.civilCross);
return {round:"GZ975",scope:"Mean qi/mean conjunction, same-day civil rule diagnostic, conventional month 11 at winter solstice and leap repeats previous name; labels are conditional, not historically verified Ming Tian promulgation. GZ974 endpoints reused. 720 consecutive principal intervals from 1064 source anchor; no actual dates.",checks,summary:{limit:String(limit),delta:String(delta),principalMoved,gateDiff,exactLeap,civilLeap,exactSoilLeap:rows.filter(x=>x.exactLeap).length,civilSoilLeap:rows.filter(x=>x.civilLeap).length,exactRepeated:rows.filter(x=>x.exactRepeatedName).length,civilRepeated:rows.filter(x=>x.civilRepeatedName).length,labelDiff:rows.filter(x=>x.labelDiff).length},gates,rows,cases};};
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(calc(read('实验/历推GZ354_实际输出_chatgpt.json'),read('原始证据/GZ974_明天历土王经朔双相位与季土跨朔判别实际输出_chatgpt.json')),null,2));
