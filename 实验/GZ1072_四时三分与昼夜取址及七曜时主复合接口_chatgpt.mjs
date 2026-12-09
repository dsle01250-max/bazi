function run(){
 const mod=(x,n)=>((x%n)+n)%n, planets=["日","金","水","月","土","木","火"];
 const rows=Array.from({length:168},(_,i)=>{let d=Math.floor(i/24),h=i%24,b=Math.floor(h/12),q=Math.floor((h%12)/3),r=h%3,p=mod(i,7),a=mod(24*d,7);return {d,h,b,q,r,p,a}});
 const stat=(data,keys)=>{const m=new Map();for(const x of data){const k=keys.map(y=>x[y]).join(",");m.set(k,(m.get(k)||0)+1)}const hist={};for(const n of m.values())hist[n]=(hist[n]||0)+1;return {keys,distinct:m.size,hist}};
 const projections=[stat(rows.slice(0,24),["q","p"]),stat(rows.slice(0,24),["b","q","p"]),stat(rows,["q","p"]),stat(rows,["b","q","p"]),stat(rows,["b","q","r","p"]),stat(rows,["a","q","p"]),stat(rows,["a","b","q","p"])];
 const timing=[8,12,16].map(D=>{let samples=Array.from({length:24},(_,e)=>{let x=e+.5,u=x<D?12*x/D:12+12*(x-D)/(24-D),h=Math.floor(u);return {x,e,h,equal:planets[e%7],unequal:planets[h%7],qEqual:Math.floor(e%12/3),qUnequal:Math.floor(h%12/3)}});return {D,hourAgreement:samples.filter(s=>s.e===s.h).length,planetAgreement:samples.filter(s=>s.equal===s.unequal).length,seasonAgreement:samples.filter(s=>s.qEqual===s.qUnequal).length,jointAgreement:samples.filter(s=>s.equal===s.unequal&&s.qEqual===s.qUnequal).length,samples}});
 const checks={oneDayLoss:projections[0].distinct===20,dayNightResolves:projections[1].distinct===24,weekWithoutHalf:projections[2].distinct===28,weekHalf:projections[3].distinct===56,weekReconstruction:projections[4].distinct===168,dayLordWithoutHalf:projections[5].distinct===140,dayLordWithHalf:projections[6].distinct===168,nightOffset:rows[12].p===5,dayOffset:rows[24].p===3,equinox:timing[1].jointAgreement===24,nonEquinox:timing[0].jointAgreement<24&&timing[2].jointAgreement<24};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {checks,projections,timing};
}
console.log(JSON.stringify(run(),null,2));
