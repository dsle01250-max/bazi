function run(){
const gcd=(a,b)=>b?gcd(b,a%b):a;
const models=[["大衍原读",3040n,1110343n,89973n],["大衍约束重构",3040n,1110343n,89773n],["宣明",8400n,3068055n,248057n],["纪元",7290n,2662626n,215278n],["明天",39000n,14244500n,1151693n]];
const outputs=models.map(([name,D,Y,M])=>{const R=Y-360n*D,V=30n*D-M,L=24n*D,years=100n,N=24n*years,K=years*Y/M;
let solar=[],lunar=[],qhist=Array(60).fill(0),mhist=Array(60).fill(0),bad=[],mbad=[],mzero=0,exact=0,annual={},retained=0,offsetHist={},mOffsetHist={},shifted=0;
for(let j=0n;j<N;j++){const t=j*Y,r=t%L,d=t/L,len=(t+Y)/L-d;
if(len===16n){let num=Y-15n*r,o=num/R,day=d+o;solar.push(Number(day));qhist[Number(day%60n)]++;offsetHist[o]=(offsetHist[o]||0)+1;if(o>=len||o<0n)bad.push({j,d,o,len});if(num%R===0n)exact++;}}
for(let j=0n;j<K;j++){const t=j*M,r=t%D,d=t/D,len=(t+M)/D-d;if(len===29n){let o=30n*r/V,day=d+o;lunar.push(Number(day));mhist[Number(day%60n)]++;mOffsetHist[o]=(mOffsetHist[o]||0)+1;if(o>=len)mbad.push({j,d,o,len});if(o===0n)mzero++;}}
for(let y=0n;y<years;y++){let n=Number((y+1n)*Y/D-y*Y/D-360n);annual[n]=(annual[n]||0)+1}
let s=new Set(solar);
for(let d=0;d<Number(years*Y/D);d++){if(s.has(d)){shifted++;continue}if(shifted%60!==0)retained++}
const gaps=a=>{let h={};for(let i=1;i<a.length;i++){let g=a[i]-a[i-1];h[g]=(h[g]||0)+1}return h};
return {name,D,Y,M,R,V,qPeriod:L/gcd(Y,L),mPeriod:D/gcd(M,D),year:Number(Y)/Number(D),moon:Number(M)/Number(D),solarCount:solar.length,lunarCount:lunar.length,annual,offsetHist,mOffsetHist,bad,mbad,mzero,exact,overlap:lunar.filter(x=>s.has(x)).length,qhist,mhist,solarGaps:gaps(solar),lunarGaps:gaps(lunar),retained,solar,lunar}
});
return {models:outputs,dayanTextM:89973,dayanFromTwoConstants:29*3040+1613,dayanVText:1427,sourceJiYuanCheck:{thresholdQuarter:7290*4-6371,annualDiv6:2662626/6,remainderDiv6:(2662626-360*7290)/6},comparisons:outputs.slice(2).map(x=>({name:x.name,solarSameAsXuanming:x.solar.filter(v=>outputs[2].solar.includes(v)).length,lunarSameAsXuanming:x.lunar.filter(v=>outputs[2].lunar.includes(v)).length}))};
}
console.log(JSON.stringify(run(),(_,v)=>typeof v==='bigint'?v.toString():v,2));
