function audit(){
const mod=(a,n)=>((a%n)+n)%n;
const P=Array.from({length:60},(_,i)=>({s:i%10,b:i%12,i}));
const F=(s,b)=>mod(2*s+2+mod(b-2,12),10),H=(s,b)=>mod(2*s+b,10);
const YM=P.flatMap(y=>P.filter(m=>m.s===F(y.s,m.b)).map(m=>[y,m]));
const DH=P.flatMap(d=>P.filter(h=>h.s===H(d.s,h.b)).map(h=>[d,h]));
let mid=new Map(),rev=0,one=[];const same={all:0,ordered:0,reverse:0};
for(const [y,m] of YM)for(const [d,h] of DH){
 const k=m.i*60+d.i;mid.set(k,(mid.get(k)||0)+1);
 if(d.s===F(h.s,d.b)&&y.s===H(m.s,y.b)){rev++;if(one.length===0)one=[y.i,m.i,d.i,h.i]}
}
const stages=[ [3,4,5],[6,7],[8,9] ],north=[[10,11],[0],[1,2]];
const inside=(a,r)=>a.every((x,i)=>r[i].includes(x));
let south=0,ns=0,mixed=0,back=0,backCombined=0;
const combo=stages.map((s,i)=>s.concat(north[i]));
for(let a=0;a<12;a++)for(let b=0;b<12;b++)for(let c=0;c<12;c++){
 let p=[a,b,c],r=[c,b,a];
 south+=inside(p,stages);ns+=inside(p,north);mixed+=inside(p,combo);back+=inside(r,stages)||inside(r,north);backCombined+=inside(r,combo);
}
const compare=(A,B)=>A.reduce((n,[a,b],i)=>n+Math.max(0,Math.min(b,B[i][1])-Math.max(a,B[i][0])),0);
// normalized interval in 12 units (exact integer)
const thirds=[[0,4],[4,8],[8,12]],quarters=[[0,3],[3,6],[6,12]];
const life=[];for(let L of [60,75,84,90,100,120]){
 // compare on actual lifespan in units 1/3 year
 const a=[[0,L],[L,2*L],[2*L,3*L]],b=[[0,75],[75,150],[150,3*L]];
 life.push({L,agree_third_years:compare(a,b),total_third_years:3*L})
}
return {pillars:{YM:YM.length,DH:DH.length,total:YM.length*DH.length,middleKeys:mid.size,middleCounts:[...new Set(mid.values())],reversedLegal:rev,reversalExample:one},space:{total:1728,south,north:ns,strict:south+ns,loose:mixed,reverseStrict:back,reverseLoose:backCombined},time:{normalizedAgreementUnits:compare(thirds,quarters),total:12,life},weight:{addBase:[10,20,30],multiply:[10,20,40]}};
}
console.log(JSON.stringify(audit(),null,2));
