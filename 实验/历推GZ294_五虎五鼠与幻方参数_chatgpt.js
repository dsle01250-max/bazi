// GZ294: exact finite-state enumeration, not absolute calendar dates.
const mod=(a,n)=>((a%n)+n)%n,S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",p=i=>S[i%10]+B[i%12];
const table=[6,5,4,3,2,1,0,9,8,7],rows=[];
for(let d=0;d<60;d++)for(let b=0;b<12;b++){let h=mod(12*d+b,60),m=mod(12*d+b+2,60);rows.push({d,b,h,m,first:b===mod(6-d,10),general:h%10===mod(d+6,10),table:b===table[d%10],monthFirst:b===mod(4-d,10),monthGeneral:m%10===mod(d+6,10)})}
const cnt=f=>{let map=new Map();for(let r of rows){let k=JSON.stringify(f(r));map.set(k,(map.get(k)||0)+1)}let hist={};for(let v of map.values())hist[v]=(hist[v]||0)+1;return {keys:map.size,hist}};
const stemTable=Array.from({length:10},(_,a)=>{const r=rows.filter(r=>r.d===a);return {stem:S[a],hourAll:r.filter(r=>r.general).map(r=>p(r.h)),hourFirst:r.filter(r=>r.first).map(r=>p(r.h)),monthAll:r.filter(r=>r.monthGeneral).map(r=>p(r.m)),monthFirst:r.filter(r=>r.monthFirst).map(r=>p(r.m))}});
let sameBranch=0,carryMatch=0,wrapShift=0;
for(let y=0;y<60;y++)for(let m=0;m<12;m++){let M=mod(12*y+m+2,60),H=mod(12*y+(m+2)%12,60);if(M===H)sameBranch++;if(m>=10&&mod(M-H,60)===12)wrapShift++;if(M===mod(H+(m>=10?12:0),60))carryMatch++}
const L=[2,9,4,7,5,3,6,1,8],lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]],sum=x=>x.reduce((a,b)=>a+b,0);
const square=(v,mode)=>{let a=mode==="sum"?v/3-5:v-5;let A=L.map(x=>x+a);return {v,mode,shift:a,grid:[A.slice(0,3),A.slice(3,6),A.slice(6)],lineSums:lines.map(l=>sum(l.map(i=>A[i]))),opposite:A.map((x,i)=>x+A[8-i]),integer:A.every(Number.isInteger),total:sum(A)}};
const result={stemTable,tableMatches:rows.filter(r=>r.table===r.first).length,tableCount:rows.filter(r=>r.table).length,general:rows.filter(r=>r.general).length,first:rows.filter(r=>r.first).length,extra:rows.filter(r=>r.general&&!r.table).map(r=>[r.d,r.b,p(r.h)]),monthGeneral:rows.filter(r=>r.monthGeneral).length,monthFirst:rows.filter(r=>r.monthFirst).length,offset2:rows.filter(r=>mod(r.m-r.h,60)===2).length,sameBranch,wrapShift,carryMatch,hour:cnt(r=>r.h),hourParity:cnt(r=>[r.h,r.d%2]),hourBranch:cnt(r=>[r.h,r.d%12]),month:cnt(r=>r.m),monthParity:cnt(r=>[r.m,r.d%2]),monthBranch:cnt(r=>[r.m,r.d%12]),magicExamples:[square(747,"sum"),square(111,"center"),square(90,"sum"),square(1185,"sum"),square(73,"sum")]};

console.log(JSON.stringify(result,null,2));
