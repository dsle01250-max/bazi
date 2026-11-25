// Transcribed E2 tables; exact integer residual numerators, BigInt quadratic identities; conditional diagnostics.
const run = ()=>{
const A=1242,B=2263,T=62356,M=36677,C=17037076/46644,F=52;
const v=[764,757,749,738,726,713,700,688,674,660,648,639,632,626,628,635,644,655,666,679,693,705,719,732,744,754,761,766];
const q=[-7,-8,-11,-12,-13,-13,-12,-14,-14,-12,-9,-7,-6,2,7,9,11,11,13,14,12,14,13,12,10,7,5,null];
const nodes=[0,123,234,331,408,464,496,505,492,454,391,307,207,94,-28,-148,-256,-347,-419,-471,-500,-505,-487,-446,-381,-293,-188,-70,0];
const limits=[68,61,53,42,31,18,null,-7,-21,-34,-46,-55,-62,null,-66,-59,-50,-39,-29,-16,null,10,23,36,48,58,65,null];
const vRaw=v.slice();vRaw[3]=748;vRaw[22]=729;vRaw[23]=731;
const qRaw=q.slice();qRaw[6]=-13;qRaw[20]=13;
const nRaw=nodes.slice();nRaw[2]=244;nRaw[24]=-380;
const lRaw=limits.slice();lRaw[21]=17;
const abs=x=>Math.abs(x),round=x=>Math.sign(x)*Math.round(abs(x));const stats=a=>({n:a.length,mae:a.reduce((s,x)=>s+abs(x),0)/a.length,max:Math.max(...a.map(abs)),zero:a.filter(x=>x===0).length,within1:a.filter(x=>abs(x)<=1).length});
const days=limits.flatMap((x,i)=>x===null?[]:[i]);
const speedErrors=(vv,qq)=>vv.slice(0,26).map((x,i)=>vv[i+1]-x-qq[i]);
const rows=(nn,ll)=>days.map(i=>({day:i+1,delta:nn[i+1]-nn[i],rate:ll[i],residualNumerator:(nn[i+1]-nn[i])*A-ll[i]*B,raw:nn[i+1]-nn[i]-ll[i],rounded:nn[i+1]-nn[i]-round(ll[i]*B/A)}));
const r=rows(nodes,limits),raw=rows(nRaw,lRaw),mean=F*(1+C/(M/A)),meanY=F*(1+(17037076-6095)/46644/(M/A));
const meanCandidates={exactMean:mean,roundedMean:Math.round(mean),mean694:694,mean695:695,mean696:696};
const fit=Object.fromEntries(Object.entries(meanCandidates).map(([k,m])=>[k,stats(days.map(i=>limits[i]-(v[i]-m)))]));
const upper=days.map(i=>({day:i+1,impliedMean:v[i]-limits[i]}));
const cut=[2011,1759,1507,1255],special=[];
for(let j=0;j<4;j++){let i=6+7*j,dr=nodes[i+1]-nodes[i],p=cut[j];let cand=j===0?[5,-.75]:j===1?[-56,-16]:j===2?[-3,.75]:[70*p/B,0];let pred=(cand[0]+cand[1])*B/A;let arc=[nodes[i],nodes[i]+cand[0]*B/A,nodes[i]+pred];special.push({day:i+1,printedStart:nodes[i],printedEnd:nodes[i+1],delta:dr,candidate:cand,predictedDelta:pred,residual:dr-pred,arc});}
const grid={pairs:0,n:0,secondDifferenceIdentity:0,missingBaseline:0,meanErrorNumerator:0,maxErrorNumerator:0};
for(const i of days){if(i+1>=28||limits[i+1]===null||limits[i]*limits[i+1]<=0)continue;grid.pairs++;const a=BigInt(limits[i]),b=BigInt(limits[i+1]),m=a<0n?-a:a,n=b<0n?-b:b,d=m>n?m-n:n-m,sgn=a<0n?-1n:1n,H=BigInt(B);
for(let r=0n;r<=H;r++){let z=m>=n?d*(2n*H-r):d*r;let avg=(m+n)*H+z-(m<n?2n*d*H:0n);
let ref=2n*a*r*H+(a-b)*r*(H-r);if(sgn*r*avg!==ref)throw Error("identity");grid.secondDifferenceIdentity++;grid.n++;let e=m<n?2n*d*H*r:0n;if(e)grid.missingBaseline++;grid.meanErrorNumerator+=Number(e);grid.maxErrorNumerator=Math.max(grid.maxErrorNumerator,Number(e));}}
grid.meanErrorNativeCounts=grid.meanErrorNumerator/(grid.n*2*A*B);grid.maxErrorNativeCounts=grid.maxErrorNumerator/(2*A*B);
return {constants:{A,B,T,M,C,mean,meanY},transcription:{v,q,nodes,limits,vRaw,qRaw,nRaw,lRaw,specialPrinted:["加五減秒太","減五十六加十六","加三減大","減七十 三十八少終餘 三十一太全餘"]},ordinary:{days:days.map(i=>i+1),speedCorrected:stats(speedErrors(v,q)),speedRaw:stats(speedErrors(vRaw,qRaw)),scaled:stats(r.map(x=>x.residualNumerator/A)),unscaled:stats(r.map(x=>x.raw)),nearest:stats(r.map(x=>x.rounded)),rawScaled:stats(raw.map(x=>x.residualNumerator/A)),rows:r,rawRows:raw,fit,impliedMean:upper},special,grid};
};
console.log(JSON.stringify(run(),null,2));
