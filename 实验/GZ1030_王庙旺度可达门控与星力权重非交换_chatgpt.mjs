function run(){
const rows=[],counts={},strictCounts={},byD={},byDV={};const inc=(o,k)=>o[k]=(o[k]??0)+1;
for(let d=-12;d<=12;d++){if(!d)continue;for(const v of [-3,-2,-1,1,2,3])for(let T=1;T<=6;T++){const toward=d*v>0, D=Math.abs(d),s=Math.abs(v);const classify=(inclusive)=>!toward?"away":(inclusive?D>s*T:D>=s*T)?"blocked":D<=3*s?"near":"reach";const c=classify(true),c2=classify(false);const points={away:6,blocked:6,near:9,reach:8};rows.push({d,v,T,c,c2,score:points[c],scoreStrict:points[c2]});inc(counts,c);inc(strictCounts,c2);(byD[d]??=new Set()).add(points[c]);(byDV[d+","+v]??=new Set()).add(points[c]);}}
const examples=[{d:6,v:2,T:2},{d:6,v:2,T:3},{d:6,v:2,T:4},{d:6,v:1,T:6},{d:6,v:-2,T:6}].map(e=>rows.find(r=>r.d===e.d&&r.v===e.v&&r.T===e.T));
const baseScore=10;const algebra=[false,true].flatMap(B=>[false,true].map(R=>({B,R,add:baseScore*(1+Number(B)+Number(R)),multiply:baseScore*2**(Number(B)+Number(R)),gated:baseScore*(1+Number(B)+Number(B&&R))})));
const ambiguity={positionOnly:Object.values(byD).filter(s=>s.size>1).length,positionSpeed:Object.values(byDV).filter(s=>s.size>1).length,stationEquality:rows.filter(r=>r.c!==r.c2).length,nearVsThreeDegrees:rows.filter(r=>r.c==="near"&&Math.abs(r.d)>3).length,threeDegreesButNotNear:rows.filter(r=>Math.abs(r.d)<=3&&r.c!=="near").length};
let checks=0;function a(v){if(!v)throw Error("assert "+checks);checks++}
a(rows.length===864);a(counts.away===432);a(Object.values(counts).reduce((s,x)=>s+x,0)===864);a(rows.every(r=>{const z=rows.find(q=>q.d===-r.d&&q.v===-r.v&&q.T===r.T);return z.c===r.c&&z.c2===r.c2}));a(examples[0].c==="blocked"&&examples[1].c==="near"&&examples[2].c==="near");a(examples[1].c2==="blocked");a(examples[3].c==="reach"&&examples[4].c==="away");a(algebra.at(-1).add===30&&algebra.at(-1).multiply===40&&algebra.at(-1).gated===30);a(algebra[1].add!==algebra[1].gated);
return {grid:"synthetic local signed angle in arbitrary consistent degrees; speeds deg/day; first station 1..6 days; monotone branch proxy only; exact station inclusive/strict competing",counts,strictCounts,ambiguity,examples,algebra,checks,rows};
}
console.log(JSON.stringify(run(),null,2));
