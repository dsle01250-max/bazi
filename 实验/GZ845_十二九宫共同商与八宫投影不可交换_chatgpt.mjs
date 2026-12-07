function run(){
 const mod=(x,n)=>(x%n+n)%n, range=n=>Array.from({length:n},(_,i)=>i),ring=[1,8,3,4,9,2,7,6],F=[1,8,8,3,4,4,9,2,2,7,6,6],checks=[];
 const ck=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 const bridges=[];for(const [n,m] of [[12,9],[9,12],[12,3],[9,3],[3,9],[3,12]]){let rows=[];for(let a of range(m))for(let b of range(m))if(mod(n*a,m)===0){let map=range(n).map(x=>mod(a*x+b,m));rows.push({a,b,map,image:new Set(map).size,power:range(n).every(x=>range(n).every(k=>map[mod(x+k,n)]===mod(map[x]+a*k,m)))})}bridges.push({n,m,rows})}
 const A=bridges[0].rows.filter(x=>x.image===3),B=bridges[1].rows.filter(x=>x.image===3),roundTrips=[];for(let f of A)for(let g of B){const r12=range(12).map(x=>g.map[f.map[x]]),r9=range(9).map(x=>f.map[g.map[x]]);roundTrips.push({a:f.a,b:f.b,c:g.a,d:g.b,images:[new Set(r12).size,new Set(r9).size],r12,r9,r9twice:range(9).map(x=>r9[r9[x]])})}
 const joint=[];for(let x of range(12))for(let y of range(9))joint.push({x,y,lifts:range(36).filter(z=>z%12===x&&z%9===y)});
 const compositions=[];for(let x of range(12))for(let y of range(9))if(x%3===y%3)for(let u of range(12))for(let v of range(9))if(u%3===v%3)compositions.push({x,y,u,v,one:[mod(x+u,12),mod(y+v,9)],two:[mod(x+2*u,12),mod(y+2*v,9)],inverse:[mod(x-u,12),mod(y-v,9)]});
 function descend(labels,step){let M=new Map();for(let x of range(labels.length)){let a=labels[x],b=labels[mod(x+step,labels.length)];if(!M.has(a))M.set(a,new Map());let q=M.get(a);if(!q.has(b))q.set(b,x)}let conflicts=[...M].filter(([a,q])=>q.size>1).map(([a,q])=>({fiber:a,witness:[...q].map(([out,input])=>({input,out}))}));return {step,ok:!conflicts.length,conflicts,map:[...M].map(([a,q])=>[a,[...q.keys()]])}}
 const branches=range(12).map(s=>descend(F,s)),hosts=[2,8].map(host=>{let labels=range(9).map(x=>x+1===5?host:x+1);return {host,labels,steps:range(9).map(s=>descend(labels,s)),phasePreserved:labels.every((p,x)=>p%3===(x+1)%3)}});
 const ringPhase=range(8).map(s=>descend(ring.map(x=>x%3),s)),ringLifts=hosts.map(({host,labels})=>({host,steps:range(8).map(s=>({s,bijectiveLiftPossible:ring[mod(ring.indexOf(host)+s,8)]===host,targets:labels.map(p=>ring[mod(ring.indexOf(p)+s,8)])}))}));
 const sections=bridges.filter(x=>x.n===3).map(({m,rows})=>({m,sections:rows.filter(r=>r.map.every((v,x)=>v%3===x)).map(r=>({a:r.a,b:r.b,map:r.map}))}));
 ck("direct images at most three",bridges.slice(0,2).every(b=>Math.max(...b.rows.map(r=>r.image))===3));
 ck("all affine powers commute",bridges.every(b=>b.rows.every(r=>r.power)));
 ck("432 nontrivial roundtrips",roundTrips.length===432&&roundTrips.every(r=>r.images[0]===1&&r.images[1]===3));
 ck("second C9 roundtrip constant",roundTrips.every(r=>new Set(r.r9twice).size===1));
 ck("36 unique lifts",joint.filter(x=>x.lifts.length===1).length===36&&joint.every(x=>x.lifts.length===(x.x%3===x.y%3?1:0)));
 ck("1296 composite first second inverse",compositions.length===1296&&compositions.every(r=>[r.one,r.two,r.inverse].every(([a,b])=>a%3===b%3)));
 ck("C3 section asymmetry",sections.find(x=>x.m===12).sections.length===4&&sections.find(x=>x.m===9).sections.length===0);
 ck("branch descents",branches.filter(x=>x.ok).map(x=>x.step).join()==="0,3,6,9");
 ck("host identity numeric shift",hosts.every(h=>h.steps.filter(x=>x.ok).map(x=>x.step).join()==="0"));
 ck("host phase retained",hosts.every(h=>h.phasePreserved));
 ck("ring half-turn descends as reflection",ringPhase.filter(x=>x.ok).map(x=>x.step).join()==="0,4"&&ringPhase[4].map.every(([a,b])=>b.length===1&&b[0]===mod(1-a,3)));
 ck("outer nonzero rotations no bijective lift",ringLifts.every(h=>h.steps.filter(x=>x.bijectiveLiftPossible).map(x=>x.s).join()==="0"));
 return {scope:"Abstract address operations from frozen GZ837/843/844/293 candidate, not full native charts or history; synthetic exhaustive counterexamples.",bridges,roundTrips,joint,compositions,branches,hosts,ringPhase,ringLifts,sections,checks};
}
console.log(JSON.stringify(run(),null,2));
