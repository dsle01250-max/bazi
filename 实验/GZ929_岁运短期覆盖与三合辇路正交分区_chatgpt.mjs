function experiment(){
const B="子丑寅卯辰巳午未申酉戌亥".split(""), rows=[];
for(const d of [-1,1])for(const y of [-1,1])for(const s of [-1,1]){const known=y===s;rows.push({d,y,s,known,output:known?{sign:y,strength:d===y?"major":"minor",baseAfter:d}:null});}
const known=rows.filter(r=>r.known), additive=[];
for(let a=1;a<=8;a++)for(let b=1;b<=8;b++)for(let c=1;c<=8;c++){const vals=known.map(r=>a*r.d+b*r.y+c*r.s);if(vals.every((v,i)=>Math.sign(v)===known[i].output.sign)&&Math.abs(vals[0])>Math.abs(vals[1]))additive.push({a,b,c});}
const months=[];for(let t=0;t<12;t++)for(let m=0;m<12;m++){const tri=(m-t+12)%4===0,road=(m-t+12)%3===0;months.push({anchor:B[t],month:B[m],tri,road});}
const counts={tri:months.filter(r=>r.tri).length,road:months.filter(r=>r.road).length,both:months.filter(r=>r.tri&&r.road).length,union:months.filter(r=>r.tri||r.road).length};
const cross=Array.from({length:4},(_,i)=>Array.from({length:3},(_,j)=>B.filter((_,k)=>k%4===i&&k%3===j)));
const separate=[];for(let a=0;a<12;a++)for(let b=0;b<12;b++){const hits=B.filter((_,m)=>(m-a+12)%4===0&&(m-b+12)%3===0);separate.push({triAnchor:B[a],roadAnchor:B[b],hits});}
const checks={fourKnown:known.length===4,fourUnknown:rows.length-known.length===4,restore:known.every(r=>r.output.baseAfter===r.d),reverseMinor:known.filter(r=>r.d!==r.y).every(r=>r.output.strength==="minor"&&r.output.sign===-r.d),equalSumCompatible:additive.some(x=>x.a===1&&x.b===1&&x.c===1),tri:counts.tri===36,road:counts.road===48,both:counts.both===12,union:counts.union===72,orthogonal:cross.flat().every(x=>x.length===1),separateAnchors:separate.every(r=>r.hits.length===1)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {scope:"Binary aligned textual cases only, other inputs unknown; additive weights 1..8 finite illustrative competition; month labels nominal branches, road anchor class hypothetical not historical selector; union/intersection alternatives not decided",rows,additiveCount:additive.length,additive,months,counts,cross,separate,checks};
}
console.log(JSON.stringify(experiment(),null,2));
