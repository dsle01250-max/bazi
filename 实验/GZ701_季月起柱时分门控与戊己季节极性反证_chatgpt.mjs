import {readFileSync} from 'node:fs';
// GZ701 new consumer of saved GZ694; no re-generation of ephemeris.
function run(old,prev){
const D=7290*120,S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",P=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);
let checks=0;const check=v=>{if(!v)throw Error("check "+checks);checks++};
const tick=x=>{let f=x.hour*D/24,n=Math.round(f);check(Math.abs(f-n)<1e-6);return x.day*D+n};
const rows=[],hist=(a)=>{let o={};for(let x of a)o[x]=(o[x]||0)+1;return o};
let pool=[];for(let x of old.rows){let q="春夏秋冬".indexOf(x.season),p0=P.indexOf(x.lastJie.pillar),j=tick(x.lastJie),t=tick(x.native),e=tick(x.end),off=t-j,L=e-t,day0=x.lastJie.day,day1=x.native.day,day2=x.end.day;
check(q>=0&&p0>=0);check(P[(p0+day1-day0)%60]===x.native.pillar);check(P[(p0+day2-day0)%60]===x.end.pillar);
let f=j%D,extra=off-12*D,threshold=D-extra,bit=+(f>=threshold);check(day1-day0===12+bit);
let histRow=prev.historical.find(a=>a.year===x.year&&a.q===q);check(histRow.cut===day0&&histRow.soil===day1&&histRow.end===day2);
let ys=[0,0],dayParity=[0,0],match=[0,0],midMatch=[0,0],mid= t+L/2,midCivil=Math.floor(mid/D);
for(let d=day1;d<day2;d++){let p=(p0+d-day0)%60;ys[q%2]++;dayParity[p%2]++;match[+(p%2===q%2)]++;let half=+(d>=midCivil);midMatch[+(half===q%2)]++;pool.push({year:x.year,q,p,local:d-day0,pol:q%2,parity:p%2,half})}
rows.push({year:x.year,q,day0,day1,day2,p0,off,L,f,threshold,bit,ys,dayParity,match,midMatch,midCivil,midFrac:mid%D});
}
check(rows.length===240);check(new Set(rows.map(x=>x.off)).size===1);check(new Set(rows.map(x=>x.L)).size===1);
const plus=rows.filter(x=>x.bit).length;check(plus===42);check(pool.length===prev.totals.historicalBudget);
const threshold=rows[0].threshold;const neg=rows.filter(x=>!x.bit),pos=rows.filter(x=>x.bit);let feasible=[Math.max(...neg.map(x=>x.f)),Math.min(...pos.map(x=>x.f))];check(feasible[0]<threshold&&threshold<=feasible[1]);
function coarse(n){let bins=Array.from({length:n},()=>[0,0]);for(let x of rows)bins[Math.floor(x.f*n/D)][x.bit]++;
let errors=[];for(let cut=0;cut<=n;cut++)errors.push(rows.filter(x=>+(Math.floor(x.f*n/D)>=cut)!==x.bit).length);
let best=Math.min(...errors);return {n,minArbitrary:bins.reduce((s,x)=>s+Math.min(...x),0),bestThreshold:best,cuts:errors.flatMap((v,i)=>v===best?[i]:[]),mixed:bins.flatMap((v,i)=>v.every(Boolean)?[{i,counts:v}]:[]),fixedFloor:errors[Math.floor(threshold*n/D)],fixedCeil:errors[Math.ceil(threshold*n/D)]}}
let resolutions=[2,6,12,24,60,100,144,1000].map(coarse);
let sum=a=>a.reduce((s,v)=>s+v,0),polarity=[0,1].map(i=>sum(rows.map(x=>x.ys[i]))),daily=[0,1].map(i=>sum(rows.map(x=>x.dayParity[i]))),matches=[0,1].map(i=>sum(rows.map(x=>x.match[i]))),halfMatches=[0,1].map(i=>sum(rows.map(x=>x.midMatch[i])));
check(sum(polarity)===pool.length&&sum(daily)===pool.length&&sum(matches)===pool.length&&sum(halfMatches)===pool.length);
let bySeason=Array.from({length:4},(_,q)=>{let rr=rows.filter(x=>x.q===q);return {q,days:sum(rr.map(x=>x.day2-x.day1)),extra:sum(rr.map(x=>x.bit)),dayParity:[0,1].map(i=>sum(rr.map(x=>x.dayParity[i]))),match:sum(rr.map(x=>x.match[1]))}});
let nominal=[];for(let phase=0;phase<60;phase++){let same=0,half=0;for(let q=0;q<4;q++)for(let d=0;d<18;d++){same+=+((phase+q*90+72+d)%2===q%2);half+=+(+(d>=9)===q%2)}check(same===36&&half===36);nominal.push({phase,same,half})}
return {scope:"Saved GZ694 integer-tick boundaries recovered from stored fractional hours; q even=seasonal Yang earth (Chen/Xu), odd=Yin (Wei/Chou) as later Ming conditional reading, not Song native assignment. Day parity and first/second time half are distinct diagnostic competitors. floor civil day convention as GZ694. Bin optimization is in-sample separability, not historical calibration.",D,checks,threshold,feasible,offset:rows[0].off,duration:rows[0].L,offsetCounts:hist(rows.map(x=>x.day1-x.day0)),resolutions,polarity,daily,matches,halfMatches,bySeason,nominal,rows};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],'utf8')),JSON.parse(readFileSync(process.argv[3],'utf8')))));
