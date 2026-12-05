import {readFileSync} from "node:fs";
function experiment(a,b,c){
 let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},mod=(x,n)=>(x%n+n)%n,sum=v=>v.reduce((s,x)=>s+x,0),hist=v=>v.reduce((h,x)=>(h[x]=(h[x]||0)+1,h),{});
 const names=["春","夏","秋","冬"],counts=[8,7,8,7],target=Array.from({length:360},(_,d)=>d%90>=72);let begin=0;
 const seasons=counts.map((n,i)=>{let start=begin,end=start+n*12;begin=end;return {name:names[i],n,start,end,duration:n*12,residual:n*12-72,targetEnd:(i+1)*90,delta:end-(i+1)*90};});ck(begin===360);ck(sum(seasons.map(x=>x.residual))===72);
 const residualMask=target.map((_,d)=>seasons.some(s=>d>=s.start+72&&d<s.end));let originalHits=target.filter((x,i)=>x&&residualMask[i]).length;
 const grids=[12,6,3].map(w=>{let phases=Array.from({length:w},(_,p)=>{let cells=Array.from({length:360/w},(_,i)=>({i,start:mod(p+i*w,360),hits:Array.from({length:w},(_,j)=>target[mod(p+i*w+j,360)]).filter(Boolean).length}));let selected=cells.slice().sort((x,y)=>y.hits-x.hits||x.i-y.i).slice(0,72/w);let hits=sum(selected.map(x=>x.hits));return {p,hits,misplaced:72-hits,exact:hits===72,witness:selected.map(x=>x.start),overlapHistogram:hist(cells.map(x=>x.hits))};});return {w,phases,max:Math.max(...phases.map(x=>x.hits)),exactPhases:phases.filter(x=>x.exact).map(x=>x.p)};});
 ck(grids[0].max<72);ck(grids[1].max===72&&grids[1].exactPhases.join()==="0");ck(grids[2].max===72);ck(a.perSeason.every(x=>x.segments.map(y=>y.n).join()==="7,5,18"));
 const continuous=Array.from({length:360},(_,p)=>({p,hits:Array.from({length:72},(_,j)=>target[mod(p+j,360)]).filter(Boolean).length}));ck(Math.max(...continuous.map(x=>x.hits))===18);
 const nativeSplits=seasons.map(s=>({name:s.name,whole12:s.n,half6:2*s.n,nonSoilHalf6:12,soilHalf6:s.residual/6,nominalQuarterHalf6:15,shiftEndHalf6:s.delta/6}));ck(nativeSplits.map(x=>x.soilHalf6).join()==="4,2,4,2");ck(sum(nativeSplits.map(x=>x.soilHalf6))===12);
 const yearModels=[{name:"360",n:360,half:180,residual:0,step:6},{name:"366半岁插余",n:366,half:183,residual:3,step:6},{name:"366均匀缩放",n:366,half:183,residual:0,step:6.1}];
 const phaseFromSolstice={nominalSpringStart:36,nominalLiChun:45,delta:-9};
 return {scope:"Guanzi four-season text count and excavated-text transcription of 6-day subdivisions. Nominal 360-day masks, arbitrary label selections and phase shifts are diagnostic; 366 alternatives not actual historical calendar.",checks,seasons,nativeSplits,originalHits,grids,continuousMax:Math.max(...continuous.map(x=>x.hits)),continuousHistogram:hist(continuous.map(x=>x.hits)),yearModels,phaseFromSolstice,priorResolution:b.resolution,priorCivilInputKeys:Object.keys(c)};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ736_京氏四死墓库同址与三日格人元分界反证实际输出_chatgpt.json","原始证据/GZ735_京氏气址月将二倍速可逆与季土细分容量实际输出_chatgpt.json","原始证据/GZ627_宣明没日有效计数与九日格实际输出_chatgpt.json"].map(load)),null,2));
