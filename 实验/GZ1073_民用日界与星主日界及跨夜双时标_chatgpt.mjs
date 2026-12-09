function run(){
 const mod=(x,n)=>(x%n+n)%n;const rules=[{name:"sunrise",k:0,l:0},{name:"sunset_next_date",k:12,l:1},{name:"midnight",k:18,l:1},{name:"noon",k:6,l:0}];const days=[8,12,16];
 const results=[];
 for(const D of days){const rise=12-D/2,set=12+D/2;const rows=[];
 for(let n=0;n<7;n++)for(let e=0;e<24;e++){const t=e+.5,s=n-(t<rise?1:0),x=mod(t-rise,24),u=x<D?12*x/D:12+12*(x-D)/(24-D),h=Math.floor(u),b=Math.floor(h/12),p=mod(24*s+h,7);rows.push({n,t,s,h,b,p})}
 for(const {name,k,l} of rules){const entries=rows.map(z=>{let c=z.s+Math.floor((z.h-k)/24)+l,j=mod(z.h-k,24),independent=name==="sunrise"?z.n-(z.t<rise?1:0):name==="sunset_next_date"?z.n+(z.t>=set?1:0):name==="midnight"?z.n:z.n-(z.t<12?1:0);return {...z,c,j,independent,naive:mod(24*c+z.h,7),reanchored:mod(24*c+j,7),restored:mod(24*c+j+k-24*l,7),delta:c-z.s}});
 const histogram={};for(const z of entries)histogram[z.delta]=(histogram[z.delta]||0)+1;
 const best=(split)=>{let n=0;const opt=[];for(const b of split?[0,1]:[-1]){const a=entries.filter(z=>b===-1||z.b===b);const counts={};for(const z of a)counts[z.delta]=(counts[z.delta]||0)+1;const best=Object.entries(counts).sort((a,b)=>b[1]-a[1])[0];n+=best[1];opt.push({b,counts})}return {n,opt}};
 results.push({D,name,k,l,rise,set,histogram,naive:entries.filter(z=>z.naive===z.p).length,corrected:entries.filter(z=>z.restored===z.p).length,independent:entries.filter(z=>z.c===z.independent).length,bestConstant:best(false),bestHalf:best(true),coherentOffsets:[...new Set(entries.map(z=>mod(z.reanchored-z.p,7)))],examples:entries.filter(z=>z.n===0&&[.5,5.5,11.5,17.5,23.5].includes(z.t))});
 }}
 const china=[];for(let n=0;n<10;n++)for(let e=0;e<24;e++){let t=e+.5,h=Math.floor((t+1)/2)%12,d=n+(t>=23?1:0),civil=mod(2*n+h,10),zi=mod(2*d+h,10);china.push({n,t,h,d,civil,zi,delta:mod(zi-civil,10)})}
 const checks={allIndependent:results.every(x=>x.independent===168),allCorrected:results.every(x=>x.corrected===168),constantCoherent:results.every(x=>x.coherentOffsets.length===1&&x.coherentOffsets[0]===mod(24*x.l-x.k,7)),sunsetHalf:results.filter(x=>x.name==="sunset_next_date").every(x=>x.bestHalf.n===168),midnightHalfFails:results.filter(x=>x.name==="midnight").every(x=>x.bestHalf.n<168),noonHalfFails:results.filter(x=>x.name==="noon").every(x=>x.bestHalf.n<168),sunriseIdentity:results.filter(x=>x.name==="sunrise").every(x=>x.naive===168),chinaDifference:china.filter(x=>x.delta===2).length===10,chinaNoOther:china.every(x=>x.delta===0||x.delta===2),sameZiTwoStates:china.filter(x=>x.h===0).every(x=>x.delta===(x.t>=23?2:0))};if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {checks,results,china};
}
console.log(JSON.stringify(run(),null,2));
