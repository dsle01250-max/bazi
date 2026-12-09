function run(){
 const bounds=[{x:585,p:"Venus"},{x:720,p:"Mercury"}],rays=[{x:585,p:"Venus",initial:true},{x:737,p:"Moon"},{x:849,p:"Mercury"}];
 const last=(a,x)=>a.filter(z=>z.x<=x).at(-1), rows=[];
 for(let x=585;x<849;x++){let b=last(bounds,x),r=last(rays,x),p=r.p;let reset=r.x<b.x?b.p:p;let alternate=last(rays.map(z=>z.x===737?{...z,x:738}:z),x).p;rows.push({x,b:b.p,p,reset,alternate,boundStart:b.x,rayStart:r.x})}
 const hist={};for(const z of rows){let k=z.b+"/"+z.p;hist[k]=(hist[k]||0)+1}
 const byBound={};for(const z of rows){(byBound[z.b]??={})[z.p]=((byBound[z.b]??{})[z.p]||0)+1}
 const best=Object.values(byBound).reduce((s,h)=>s+Math.max(...Object.values(h)),0);
 const points=[585,719,720,736,737,848,849].map(x=>({x,b:last(bounds,x).p,p:last(rays,x).p}));
 const checks={total:rows.length===264,initial:hist["Venus/Venus"]===135,carry:hist["Mercury/Venus"]===17,moon:hist["Mercury/Moon"]===112,resetLoss:rows.filter(z=>z.reset!==z.p).length===17,boundOnlyBest:best===247,alternativeRay:rows.filter(z=>z.alternate!==z.p).length===1,at849:points.at(-1).p==="Mercury",independentChanges:points.find(z=>z.x===720).p==="Venus"&&points.find(z=>z.x===737).b==="Mercury"};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {checks,bounds,rays,rows,hist,byBound,best,points};
}
console.log(JSON.stringify(run(),null,2));
