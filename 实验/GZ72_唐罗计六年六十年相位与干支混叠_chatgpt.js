// GZ70: digitized early segments of T1308, not full table.
const names=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"],mod=(a,b)=>(a%b+b)%b;
const R=[
"轸10 9 7 5 4 2 初 翼18 16 15 13 12",
"10 8 7 5 3 2 张19 18 17 14 13 12",
"10 8 6 5 3 初 星7 5 4 初 柳13 11",
"9 8 5 3 初 鬼3 初 井29 28 27 26 25",
"24 22 21 19 17 16 14 13 11 9 8 6",
"4 3 初 参9 7 5 3 2 1 毕15 14 13",
"10 9 7 5 4 2 昴11 10 8 7 5 3",
"初 胃14 13 11 9 8 6 5 3 初 娄13 11",
"10 8 6 5 3 2 奎17 16 14 12 11 9",
"奎7 6 4 3 初 壁9 8 6 5 3 初 室17",
"15 13 12 10 9 7 5 3 初 危18 16 14",
"13 11 9 8 6 5 3 初 虚10 8 7 6",
"4 2 初 女10 9 7 6 4 2 初 牛7 5",
"4 2 初 斗22 20 19 17 16 13 11 10 8",
"6 5 3 初 箕10 9 7 6 4 3 初 尾16",
"14 12 11 9 8 6 4 3 尾初 心5 3 初",
"房5 3 初 氐16 14 13 11 9 8 6 5 3",
"2 初 亢8 7 5 3 2 角13 12 10 8 6",
"4 2 轸19 17 16 14 12 11 9 8 6 4"];
const K=[
"牛5 女初 4 8 11 虚3 7 10 危4 7 10 14",
"17 室3 7 10 14 17 壁4 7 10 奎4 7 10",
"14 17 娄4 7 10 胃初 4 8 11 14 昴2 6",
"10 毕2 5 9 12 觜1 参3 6 井初 4 7 11",
"14 18 21 24 28 鬼初 柳2 5 8 13 星2 6",
"张2 5 9 12 16 19 翼3 7 10 13 17 轸初",
"5 8 11 15 19 角3 7 10 亢初 4 8 氐2",
"5 9 12 16 房3 心初 5 尾3 6 10 13 17",
"箕3 6 10 斗3 7 10 13 17 21 牛2 5 8"];
const W=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75];
function decode(rows,initial){let s;return rows.flatMap((row,i)=>{let tokens=row.split(" ");if(tokens.length!==12)throw Error("row "+i);return tokens.map((v,j)=>{if(names.includes(v[0])){s=v[0];v=v.slice(1)}return {y:i+1,m:j+1,s,d:v==="初"?initial:Number(v),raw:row.split(" ")[j]}})})}
function estimate(rows,initial,speed,dir){let a=decode(rows,initial),cross=[],same=[],skipped=[];for(let i=1;i<a.length;i++){let p=a[i-1],q=a[i],step=mod((names.indexOf(q.s)-names.indexOf(p.s))*dir,28),e={from:p,to:q};if(!step)same.push({...e,r:(q.d-p.d)*dir-speed});else if(step===1)cross.push({...e,lodge:dir>0?p.s:q.s,w:speed-(q.d-p.d)*dir});else skipped.push({...e,step})}return {cross,same,skipped}}
const sum=a=>a.reduce((s,x)=>s+x,0),mean=a=>sum(a)/a.length,med=a=>{let b=[...a].sort((a,b)=>a-b);return (b[Math.floor((b.length-1)/2)]+b[Math.floor(b.length/2)])/2};
const modes=[0,1].map(initial=>{const r=estimate(R,initial,1.6,-1),k=estimate(K,initial,3.4,1),all=[...r.cross,...k.cross];
let by=names.map((s,i)=>{let rr=r.cross.filter(x=>x.lodge===s).map(x=>x.w),kk=k.cross.filter(x=>x.lodge===s).map(x=>x.w),v=[...rr,...kk];return {s,rr,kk,median:v.length?med(v):null,yuan:W[i],scaled:W[i]*360/365.2575}});
function err(fn,a){let d=a.map(x=>x.w-fn(x.lodge));return {n:d.length,mae:mean(d.map(Math.abs)),within1:d.filter(x=>Math.abs(x)<=1+1e-9).length}}
let common=by.filter(x=>x.rr.length&&x.kk.length);
return {initial,r:{cross:r.cross.length,same:r.same.length,skipped:r.skipped},k:{cross:k.cross.length,same:k.same.length,skipped:k.skipped},by,covered:by.filter(x=>x.median!==null).length,common:common.length,raw:err(s=>W[names.indexOf(s)],all),scaled:err(s=>W[names.indexOf(s)]*360/365.2575,all),crossPredict:err(s=>med(by.find(x=>x.s===s).rr),k.cross.filter(x=>common.some(z=>z.s===x.lodge))),partialWidthSum:sum(by.map(x=>x.median??0))}});
const out={modes,counts:[R.length*12,K.length*12],cycles:{Rmonthly:93*12*1.6-1800,Rannual:93*(19+1/3)-1800,Kmonthly:62*12*3.4-2520,Kannual:62*40.7-2520},ketuShift:3.4};


const R2=[
"轸2 初 翼18 17 15 13 12 10 9 7 6 4",
"2 张15 18 16 15 13 11 10 8 7 5 3",
"2 星7 5 3 初 柳14 12 10 9 7 6 4",
"2 初 鬼2 井30 29 27 26 24 23 22 19 17",
"16 14 13 11 9 8 6 5 3 初 参9 7",
"6 4 2 初 毕16 14 13 10 9 8 5 4",
"2 初 昴10 8 7 5 4 2 胃15 14 12 10",
"9 7 6 4 2 初 娄12 11 9 7 6 5",
"2 初 奎16 15 13 12 10 8 7 5 3 2",
"壁10 9 7 5 4 2 室17 16 14 13 11 9",
"8 6 4 2 危18 17 15 14 12 10 9 7",
"5 4 2 初 虚9 7 6 4 3 初 女10 9",
"7 5 4 2 初 牛7 5 4 2 初 斗23 20",
"19 17 15 13 11 10 8 6 5 3 2 箕10",
"8 7 5 4 2 尾17 16 14 12 11 9 8",
"6 4 3 2 初 心5 3 初 房5 3 2 氐16",
"16 11 9 8 6 5 3 初 亢9 7 6 4",
"2 初 角13 10 9 7 6 4 2 初 轸18 16"];
const K2=[
"女2 7 17 虚3 6 10 危3 7 10 13 17 室3",
"6 10 13 17 壁3 6 10 奎3 7 10 13 17",
"娄3 7 10 13 胃4 7 9 11 14 昴6 9 毕2",
"5 8 12 16 参3 6 7 井4 7 10 14 17",
"21 24 27 鬼初 柳初 5 8 12 星初 5 张初 5",
"8 12 15 18 翼3 6 10 13 16 轸初 4 8",
"21 15 19 角3 7 10 13 亢4 7 氐初 5 8",
"12 15 房2 心初 4 尾3 6 9 12 16 箕3 6",
"9 斗3 6 10 13 17 21 牛初 5 8 女3 7"];
// Preserve anomalies (斗女三 -> 23 explicit candidate; raw K16 21,15 and R21 15,18 unchanged).
function stats(e){return {n:e.length,mae:mean(e.map(Math.abs)),rmse:Math.sqrt(mean(e.map(x=>x*x))),within1:e.filter(x=>Math.abs(x)<=1+1e-9).length,gt3:e.filter(x=>Math.abs(x)>3).length}}
const held=modes.map(m=>{let r=estimate(R2,m.initial,1.6,-1),k=estimate(K2,m.initial,3.4,1),all=[...r.cross,...k.cross],both=[...r.same,...k.same],test=fn=>stats(all.map(x=>x.w-fn(x.lodge)));return {initial:m.initial,r:{cross:r.cross.length,same:r.same.length,skip:r.skipped},k:{cross:k.cross.length,same:k.same.length,skip:k.skipped},same:stats(both.map(x=>x.r)),learned:test(s=>m.by.find(x=>x.s===s).median),yuan:test(s=>W[names.indexOf(s)]),scaled:test(s=>W[names.indexOf(s)]*360/365.2575),rToK:stats(k.cross.filter(x=>m.by.find(z=>z.s===x.lodge).rr.length).map(x=>x.w-med(m.by.find(z=>z.s===x.lodge).rr))),anomalies:both.filter(x=>Math.abs(x.r)>3).map(x=>[x.from,x.to,x.r])}});
const n=-(5/93),a=7/62;
const index={relativeAnnualTurns:a-n,relativeAnnualDegrees:(a-n)*360,relativeMonths:(a-n)*360/12,year60:[mod(60*n*360+180,360)-180,mod(60*a*360+180,360)-180],aliasNode:93/3,aliasKetu:62/2,jointRepeat:1860,monthRepeat:5};

// T1308 rows 61–62, separately transcribed from current web source.
// R61 inherits 井 from row 60; K61 and K62 carry explicit/previous lodge.
const R60=["井20 18 17 15 13 12 10 9 7 5 4 2","参9 8 6 5 3 初 觜1 毕15 13 11 9 8"];
const K60=["氐2 6 9 13 16 房3 心3 5 尾4 7 10 14","17 箕4 7 10 斗4 7 11 14 18 22 牛2 5"];
const wrap=d=>mod(d+180,360)-180;
function run(initial,w,mode){const C=sum(w),coord=x=>(sum(w.slice(0,names.indexOf(x.s)))+x.d)*360/C;
let r=decode([...R,...R2],initial).map(coord),k=decode([...K,...K2],initial).map(coord),r60=decode(R60,initial).map(coord),k60=decode(K60.map((x,i)=>i===1?"尾"+x:x),initial).map(coord);
let rel=k.map((x,i)=>mod(x-r[i],360));
const lag=[1,5,6,7,12].map(y=>{let diff=rel.slice(y*12).map((x,i)=>wrap(x-rel[i]));return {y,zero:stats(diff),nominal:stats(diff.map(x=>wrap(x-60*y))),meanSigned:mean(diff.map(x=>wrap(x-60*y)))}});
const part=r60.map((x,i)=>{let R=wrap(x-r[i]),K=wrap(k60[i]-k[i]);return {y:61+Math.floor(i/12),m:i%12+1,R,K,relative:wrap(K-R),rError:wrap(R+60*1800/93),kError:wrap(K-60*2520/62)}});
return {mode,initial,C,lag,sixty:{n:part.length,relative:stats(part.map(x=>x.relative)),r:stats(part.map(x=>x.rError)),k:stats(part.map(x=>x.kError)),signedRel:mean(part.map(x=>x.relative)),detail:part}}}
const res=modes.flatMap(m=>[run(m.initial,m.by.map(x=>x.median),"frozen"),run(m.initial,W,"yuan")]);
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a*b/gcd(a,b);
const states=Array.from({length:1860},(_,y)=>({y,g:y%60,r:y%93,k:y%62,relative:y%6}));
const alias=states.filter(x=>x.g===0),crt=Array.from({length:60},(_,g)=>new Set(states.filter(x=>x.g===g).map(x=>x.r+":"+x.k)).size);
const out72={res,aliasCount:alias.length,all31:crt.every(n=>n===31),joint:lcm(93,62),joint60:lcm(lcm(93,62),60),relativeMonthly:5,aliasSample:alias.slice(0,5),idealRelativeDrift:60*(40.7+19+1/3-60)};
if(!out72.all31||res.some(x=>x.sixty.n!==24||x.lag.find(z=>z.y===6).zero.n!==144))throw Error("GZ72 regression");
console.log(JSON.stringify(out72,null,2));