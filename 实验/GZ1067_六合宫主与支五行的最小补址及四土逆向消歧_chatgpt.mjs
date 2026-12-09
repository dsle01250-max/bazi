const experiment=()=>{
const D=["土","土","木","火","金","水","日","月","水","金","火","木"],B=["水","土","木","木","土","火","火","土","金","金","土","水"],m=x=>(x%12+12)%12,H=x=>m(1-x),side=x=>+(x>=1&&x<=6),Q=x=>Math.min(x,H(x));
const rows=Array.from({length:12},(_,x)=>({x,partner:H(x),D:D[x],B:B[x],side:side(x),parity:x%2,Q:Q(x)}));
const score=(key,target)=>{let map=new Map;for(const r of rows){let k=key(r),v=target(r);if(!map.has(k))map.set(k,new Map);let t=map.get(k);t.set(v,(t.get(v)||0)+1)}return {keys:map.size,best:[...map.values()].reduce((a,t)=>a+Math.max(...t.values()),0),ambiguous:[...map].filter(([k,t])=>t.size>1).map(([k,t])=>({key:k,targets:[...t]}))}};
const tests={D_to_B:score(r=>r.D,r=>r.B),Q_to_B:score(r=>r.Q,r=>r.B),D_side_to_B:score(r=>[r.D,r.side].join(),r=>r.B),Q_side_to_address:score(r=>[r.Q,r.side].join(),r=>r.x),D_parity_to_B:score(r=>[r.D,r.parity].join(),r=>r.B),B_to_D:score(r=>r.B,r=>r.D),B_parity_to_D:score(r=>[r.B,r.parity].join(),r=>r.D),B_side_to_D:score(r=>[r.B,r.side].join(),r=>r.D),B_mod4_to_address:score(r=>[r.B,r.x%4].join(),r=>r.x),B_mod3_to_D:score(r=>[r.B,r.x%3].join(),r=>r.D)};
const pairs=rows.filter(r=>r.x<r.partner).map(r=>({a:r.x,b:r.partner,D:[r.D,D[r.partner]],B:[r.B,B[r.partner]],sameB:r.B===B[r.partner]}));
const checks=[pairs.length===6,pairs.every(p=>!p.sameB),tests.D_to_B.best===7,tests.Q_to_B.best===6,tests.D_side_to_B.best===12,tests.Q_side_to_address.best===12,tests.D_parity_to_B.best===12,tests.B_parity_to_D.best===10,rows.every(r=>r.side!==side(r.partner)),rows.every(r=>r.parity!==r.partner%2),tests.B_mod4_to_address.best===12,tests.B_mod3_to_D.best===9,tests.B_side_to_D.best===6];if(checks.some(x=>!x))throw Error(JSON.stringify({tests,checks}));return {pairs,tests,checks};
};
console.log(JSON.stringify(experiment(),null,2));
