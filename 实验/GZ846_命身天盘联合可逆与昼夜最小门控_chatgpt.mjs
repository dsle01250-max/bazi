import {readFileSync} from 'node:fs';
function run(old){
 const mod=x=>(x%12+12)%12,range=n=>Array.from({length:n},(_,i)=>i),G=h=>Number(h>=3&&h<=8),checks=[];
 const ck=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 function encode(m,h){const J=mod(1-m),k=mod(J-h),C=mod(k+3),M=mod(m+1-h),S=mod(m+1+h);return {m,h,J,k,C,M,S,g:G(h),q:mod(2*h),roles:range(12).map(i=>mod(M-i))}}
 function decode(k,M,g){let q=mod(2-k-M);if(q%2)return null;let r=q/2,h=G(r)===g?r:r+6;return {m:mod(1-k-h)||12,h}}
 const rows=old.sameMonth.map(([m,h,C,M,S,sum])=>({...encode(m,h),old:[C,M,S,sum]}));
 ck("reuse frozen 144 rows unchanged",rows.length===144&&rows.every(x=>[x.C,x.M,x.S,mod(x.C+x.S)].every((v,i)=>v===x.old[i])));
 const key=(x,ks)=>ks.map(k=>x[k]).join(","),groups=(ks)=>{const z={};for(const x of rows)(z[key(x,ks)]??=[]).push([x.m,x.h]);return z},hist=z=>{let o={};for(const v of Object.values(z))o[v.length]=(o[v.length]||0)+1;return o};
 const partitions=[["k"],["k","g"],["M","S"],["k","M"],["k","M","g"],["k","S","g"]].map(ks=>{const z=groups(ks);return {ks,keys:Object.keys(z).length,hist:hist(z),fibers:z}});
 ck("joint pair remains twofold",partitions[3].keys===72&&partitions[3].hist[2]===72);
 ck("joint gate unique",partitions[4].keys===144&&partitions[4].hist[1]===144&&rows.every(x=>{let y=decode(x.k,x.M,x.g);return y.m===x.m&&y.h===x.h}));
 ck("body redundant with T and gate",partitions[5].keys===24&&partitions[5].hist[6]===24);
 const masks=[];for(let mask=0;mask<4096;mask++){const bit=h=>(mask>>h)&1;const good=range(6).every(h=>bit(h)!==bit(h+6));masks.push({mask,good,ones:range(12).reduce((s,h)=>s+bit(h),0)})}
 ck("exactly 64 binary gates resolve antipodal pairs",masks.filter(x=>x.good).length===64&&masks.filter(x=>x.good).every(x=>x.ones===6));
 const gateMask=range(12).reduce((s,h)=>s+(G(h)<<h),0),parityMask=range(12).reduce((s,h)=>s+((h%2)<<h),0);ck("native gate passes parity fails",masks[gateMask].good&&!masks[parityMask].good);
 const roleChecks=rows.map(x=>({m:x.m,h:x.h,k:x.k,M:x.M,one:range(12).every(i=>mod(x.roles[i]+x.k)===x.roles[mod(i-x.k)]),two:range(12).every(i=>mod(x.roles[i]+2*x.k)===x.roles[mod(i-2*x.k)]),inv:range(12).every(i=>mod(x.roles[i]-x.k)===x.roles[mod(i+x.k)])}));
 ck("role permutations commute for T,T²,inverse",roleChecks.every(x=>x.one&&x.two&&x.inv));
 const transitions=[];for(const dm of range(12))for(const dh of range(12)){let good=0,changedGate=0;for(const x of rows){let y=decode(x.k,x.M,x.g),v=encode(mod(y.m+dm)||12,mod(y.h+dh)),k=mod(x.k-dm-dh),M=mod(x.M+dm-dh);good+=Number(v.k===k&&v.M===M&&decode(k,M,v.g).m===v.m&&decode(k,M,v.g).h===v.h);changedGate+=Number(v.g!==x.g)}transitions.push({dm,dh,good,changedGate})}
 ck("all 20736 translated states reconstruct",transitions.every(x=>x.good===144));
 const gateShift=range(12).map(dh=>{const options=[0,1].map(g=>[...new Set(range(12).filter(h=>G(h)===g).map(h=>G(mod(h+dh))))]);return {dh,options,descends:options.every(x=>x.length===1)}});
 ck("gate alone only identity or half-turn",gateShift.filter(x=>x.descends).map(x=>x.dh).join()==="0,6");
 const fixedK=rows.filter(x=>x.k===0),example=fixedK.filter(x=>x.M===2),counter=fixedK.filter(x=>x.g===1).slice(0,2);ck("fixed plate with same gate different life",counter.length===2&&counter[0].M!==counter[1].M);
 const examples=old.sourceExamples.map(x=>({...x,abstract:encode(x.m,x.h)}));ck("old native examples branch matches",examples.every(x=>x.expected.endsWith("子丑寅卯辰巳午未申酉戌亥"[x.abstract.C])));
 return {scope:"Conditional common operation-month label and identical hour branch, J=1-m; old native source examples only for Bazi branch, not historical cross-system charts; Ziwei palace order R_i=M-i is abstract index of ordered roles. No calendar alignment, no real birth or divination hour equality. Binary mask enumeration is a mathematical discriminator.",rows,partitions,masks,gateMask,parityMask,roleChecks,transitions,gateShift,example,counter,examples,checks}
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(new URL('../原始证据/GZ816_命宫中气与六壬卯位等价及紫微身宫反演二重纤维实际输出_chatgpt.json',import.meta.url),'utf8'))),null,2));
