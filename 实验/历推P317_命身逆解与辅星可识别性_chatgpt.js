// P317 reproducible V8 enumeration
console.log(JSON.stringify((function run(){
const mod=(x,n=12)=>(x%n+n)%n;const assert=(x,s)=>{if(!x)throw Error(s)};
const groups=new Map(); const add=(map,key,v)=>{if(!map.has(key))map.set(key,[]);map.get(key).push(v)};
const hist=map=>{const h={};for(const a of map.values())h[a.length]=(h[a.length]||0)+1;return h};
for(let m=1;m<=12;m++)for(let h=0;h<12;h++){const M=mod(m+1-h),B=mod(m+1+h);add(groups,`${M},${B}`,[m,h]);}
assert(groups.size===72&&[...groups.values()].every(a=>a.length===2),'kernel');
for(const a of groups.values()){assert(mod(a[0][0]-a[1][0])===6&&mod(a[0][1]-a[1][1])===6,'shift');}
const rows=[];let solarOdd=0;
for(let m=1;m<=12;m++)for(let h=0;h<12;h++)for(let a=1;a<=12;a++)for(let d=1;d<=30;d++){
const M=mod(m+1-h),B=mod(m+1+h),L=mod(3+a),R=mod(11-a),C=mod(10-h),Q=mod(4+h),T=mod(L+d-1),A=mod(R-d+1),D=mod(1-m+h);
rows.push({M,B,L,R,C,Q,T,A,D,m,h,a,d});
}
function proj(keys,filter=()=>true){let map=new Map();for(const r of rows)if(filter(r))add(map,keys.map(k=>r[k]).join(','),r);return {groups:map.size,hist:hist(map)};}
const subsets=[['M','B'],['M','B','D'],['M','B','L'],['M','B','C'],['M','B','C','L'],['M','B','C','L','T'],['M','B','C','L','T','A']];
let independent={},shared={};for(let k of subsets){independent[k.join('+')]=proj(k);shared[k.join('+')]=proj(k,r=>r.m===r.a);}
let day={};for(let n=2;n<=6;n++){
 const z=d=>{const q=Math.ceil(d/n),r=n*q-d;return mod(1+q+(-1)**r*r)};
 let a=new Map(),b=new Map();for(let d=1;d<=30;d++){add(a,z(d),d);add(b,`${z(d)},${mod(d-1)}`,d);}
 day[n]={Z:hist(a),ZplusResidue:hist(b),ambiguous:[...b.values()].filter(a=>a.length>1)};
}
let solar=new Map();for(let S=0;S<12;S++)for(let L=0;L<12;L++)for(let h=0;h<12;h++){const M=mod(S+3-h),B=mod(L+9-h);solarOdd+=mod(B-M)%2;add(solar,`${M},${B}`,[S,L,h]);}
assert(solarOdd===864&&solar.size===144,'solar odd');
const months=[["early",0,1,0],["late",0,1,1]];
const signatures=[1,2,3].map(i=>months.map(r=>r[i]).join(','));
assert(new Set(signatures).size===3,'leap witnesses');
return {input:rows.length,groups:hist(groups),independent,shared,day,solar:{odd:solarOdd,groups:hist(solar)},leap:{signatures}};
})(),null,2));
