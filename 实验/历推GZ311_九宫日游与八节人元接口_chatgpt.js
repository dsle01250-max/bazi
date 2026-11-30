// Actual V8 experiment; independent Node CLI not run.
function experiment(){
 const range=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,v)=>s+v,0),mod=(a,b)=>(a%b+b)%b,order=[1,8,3,4,9,2,7,6],fold=t=>Math.floor(t/9)%2?9-mod(t,9):mod(t,9)+1;
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 function counts(xs){let o={};for(let x of xs)o[x]=(o[x]||0)+1;return o}
 function stat(rows,keys){let m={};for(let r of rows){let k=keys.map(x=>r[x]).join("|");m[k]=(m[k]||0)+1}return{keys,count:Object.keys(m).length,multiplicity:counts(Object.values(m))}}
 function best(rows,key,label){let g={};for(let r of rows){let k=key(r),v=label(r);g[k]??={};g[k][v]=(g[k][v]||0)+1}return sum(Object.values(g).map(x=>Math.max(...Object.values(x))))}
 function model(lengths){
 let starts=[0];for(let d of lengths)starts.push(starts.at(-1)+d);let N=starts.at(-1);
 let rows=range(N).map(t=>{let i=lengths.findIndex((_,k)=>t>=starts[k]&&t<starts[k+1]),local=t-starts[i],p=mod(t,9)+1;return{t,i,annual:order[i],p,localP:local%9+1,q:Math.floor(local/9),fold:fold(t),localFold:fold(local)}});
 return {N,lengths,starts,startPalaces:starts.map(t=>mod(t,9)+1),yearShift:N%9,yearsToRepeat:9/gcd(N,9),joint:stat(rows,["annual","p"]),localJoint:stat(rows,["annual","localP"]),full:stat(rows,["annual","q","localP"]),globalVsLocal:rows.filter(r=>r.p===r.localP).length,globalFoldSame:rows.filter(r=>r.p===r.fold).length,localFoldSame:rows.filter(r=>r.localP===r.localFold).length,bestFoldFromAnnualDaily:best(rows,r=>r.annual+"|"+r.p,r=>r.fold)};
 }
 const rows=range(360).map(t=>{
 let spring=mod(t-45,360),season=Math.floor(spring/90),within=spring%90,block=Math.floor(within/18);
 return{t,a:Math.floor(t/45),p:t%9+1,k:Math.floor(t/9),s:season,block,globalBlock:season*5+block,phase:within<36?0:within<72?1:2,h:season*3+(within<36?0:within<72?1:2),month:Math.floor(spring/30),term:Math.floor(spring/15),hou:Math.floor(spring/5)};
 });
 const y4=[365,365,365,366],phase4=[0];for(let d of y4)phase4.push((phase4.at(-1)+d)%9);
 let candidates=[];for(let mask=0;mask<256;mask++){let a=range(8).map(i=>45+((mask>>i)&1));if(sum(a)===365){let m=model(a);candidates.push({lengths:a,globalVsLocal:m.globalVsLocal,starts:m.startPalaces})}}
 const m360=model(Array(8).fill(45)),m366=model([46,46,46,45,46,46,46,45]),m365=model([46,46,46,45,46,46,45,45]);
 return {sourceModels:{m360,m366,m365},idealJoint:[["a","p"],["globalBlock","p"],["a","globalBlock"],["a","globalBlock","p"],["a","h"],["a","h","p"],["a","s","p"],["k","p"],["a","month","p"],["a","term","p"]].map(k=>stat(rows,k)),idealBest:{seasonBlockFromAnnualDaily:best(rows,r=>r.a+"|"+r.p,r=>r.globalBlock),phaseFromAnnualDaily:best(rows,r=>r.a+"|"+r.p,r=>r.h)},boundary:{eight:range(8).map(i=>i*45),eighteen:range(20).map(i=>mod(45+i*18,360)).sort((a,b)=>a-b),coincident:range(8).map(i=>i*45).filter(t=>mod(t-45,18)===0)},fourYear:{lengths:y4,phase4,days:sum(y4),shift:sum(y4)%9,yearsToRepeat:4*9/gcd(sum(y4),9)},candidates365:{count:candidates.length,localGlobalMatchMin:Math.min(...candidates.map(r=>r.globalVsLocal)),localGlobalMatchMax:Math.max(...candidates.map(r=>r.globalVsLocal)),candidates},note:"360 ideal with spring start offset 45 from winter; 365 arrangement provisional secondary transcription; 366 literal Lingshu. No historical waste-day implementation assumed. Four-year lengths are ideal quarter-day model."};
}
console.log(JSON.stringify(experiment(),null,2));
