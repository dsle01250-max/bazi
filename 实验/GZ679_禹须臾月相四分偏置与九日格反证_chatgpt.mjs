import fs from 'node:fs';
function run(old,cal){
 const dirs=["西","北","东","南"],mod=(n,m)=>(n%m+m)%m,D=cal.stats.D,M=cal.stats.M;
 const starts=[0,3,10,18,25],state=d=>d<3?0:d<10?3:d<18?2:d<25?1:0;
 const rows=Array.from({length:30},(_,d)=>({day:d+1,q:state(d),dirs:Array.from({length:4},(_,s)=>dirs[mod(state(d)+s,4)])}));
 const rawA=rows.map(r=>({day:r.day,dirs:r.dirs.slice()}));rawA[3].dirs[0]="西";rawA[3].dirs[1]="南";for(let d=6;d<10;d++)rawA[d].dirs[3]="南";rawA[10].dirs[2]="北";
 const diffs=rawA.flatMap((r,d)=>r.dirs.map((v,s)=>({day:d+1,s,v,expected:rows[d].dirs[s]})).filter(x=>x.v!==x.expected));
 const floorDiv=(a,b)=>Math.floor(a/b),scale=8*D;
 const calc=(d,a,P)=>mod(-floorDiv(4*(d*scale+a)+P*4,8*P),4);
 const models=[{name:"mean Dayan",P:M},{name:"fixed30",P:30*D},{name:"fixed29",P:29*D}].map(({name,P})=>{
   const bounds=[1,3,5,7].map((k,i)=>({k,b:starts[i+1],low:k*P-starts[i+1]*scale,high:k*P-(starts[i+1]-1)*scale}));
   const lo=Math.max(...bounds.map(x=>x.low)),hi=Math.min(...bounds.map(x=>x.high));
   let hist={},best=-1,bestA=[],physicalBest=-1,physicalFull=0,freeFull=0,shortPhysicalBest=-1,shortPhysicalFull=0;
   for(let a=0;a<2*scale;a++){const n=rows.reduce((s,r,d)=>s+ +(calc(d,a,P)===r.q),0);hist[n]=(hist[n]||0)+1;if(n>best){best=n;bestA=[a,a]}else if(n===best)bestA[1]=a;if(a<scale){physicalBest=Math.max(physicalBest,n);physicalFull+=+(n===30);const short=n- +(calc(29,a,P)===rows[29].q);shortPhysicalBest=Math.max(shortPhysicalBest,short);shortPhysicalFull+=+(short===29)}freeFull+=+(n===30)}
   return {name,P,lo,hi,loDays:lo/scale,hiDays:hi/scale,freeFull,physicalFull,physicalBest,best,bestA,hist,bounds,shortPhysicalBest,shortPhysicalFull};
 });
 const fit=models[0],witness=rows.map((r,d)=>({day:r.day,observed:r.q,atNoon:calc(d,scale/2,M),free:calc(d,fit.lo,M),continuousLunarPhase:(d+fit.lo/scale)/(M/D)*360}));
 const grid=[5,6,7,8,9,10].map(k=>({k,phases:Array.from({length:k},(_,p)=>{const cells={};for(let d=0;d<30;d++){const c=floorDiv(d+p,k);let a=cells[c]??=[0,0,0,0];a[rows[d].q]++}return {p,best:Object.values(cells).reduce((s,a)=>s+Math.max(...a),0),boundaries:starts.slice(1).filter(b=>mod(b+p,k)===0).length}})}));
 const compare=[];for(let phase=0;phase<4;phase++)for(let dir of [1,-1]){let same=0;for(let m=0;m<12;m++)for(let d=0;d<30;d++){const x=old.annual[m*30+d].state; same+=+(state(d)===mod(dir*x+phase,4))}compare.push({phase,dir,same});}
 const checks=[rows.length===30,rows.every(r=>new Set(r.dirs).size===4),diffs.length===7,rows.filter(r=>r.q===0).length===8,rows.filter(r=>r.q===1).length===7,rows.filter(r=>r.q===2).length===8,rows.filter(r=>r.q===3).length===7,models.every(x=>x.freeFull===x.hi-x.lo),fit.best===30,fit.physicalFull===0,fit.physicalBest===29,models[1].physicalFull===0,models[2].physicalFull>0,witness.every(x=>x.observed===x.free),grid.find(x=>x.k===9).phases.every(x=>x.best<30),old.pairs.length===12,models[2].shortPhysicalFull===models[2].physicalFull,compare.every(x=>x.same===90)];
 if(!checks.every(Boolean))throw Error(JSON.stringify({checks,models,grid,compare}));return {scope:"Fangmatan A and Ren Pan's corrected model, month ordinal 1..30, not prediction. Dayan mean lunar month is an independent later scale for diagnostic calculation, not Qin historical ephemeris. Uniform phase and nearest quadrant only; exact day sample offset a measured from conjunction relative to civil day index zero; physical sample interval [0,1) is a chosen bound, not all possible ancient conventions. Fixed29 evaluated on 30-address template only; truncated 29-day results separately recorded. State grids use retrospective majority as upper bound.",checks:checks.length,D,M,scale,rows,rawA,diffs,models,witness,grid,compare};
}
const paths=["原始证据/GZ678_天地三旬双盘与银雀山五音历日反证实际输出_chatgpt.json","原始证据/GZ663_大衍中央五六双母生成与遁数反证实际输出_chatgpt.json"];console.log(JSON.stringify(run(...paths.map((path,i)=>JSON.parse(fs.readFileSync(process.argv[i+2]??path,'utf8'))))));
