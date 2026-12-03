// Static staged quantization audit, no production calendar.
const U=10000n,R=500n*U,den=1375n*U*U,R2=R*R;
const out=[];
for(const [name,Q] of [["纪元",909486n],["金元",909484n]])for(const step of [1n,100n]){
 let modes=["finalOnly","floorCorrection","floorIntermediate","nearestCorrection"],prev={},rows={},counts={};
 for(const m of modes){rows[m]={differences:0,up:0,down:0,maxDifference:0,reversals:0,firstReverse:null,peakCount:0,peakLo:null,peakHi:null};counts[m]=Array(602).fill(0)}
 for(let x=0n;x<=Q;x+=step){const d=x*(Q-x),u=x*R-d;
 const ref=u*(2n*Q*R-u)*100n/(den*R2);
 const corrFloor=(d/(R*100n))*100n, corrNear=((2n*d+R*100n)/(2n*R*100n))*100n;
 const us={floorCorrection:x-corrFloor,floorIntermediate:(u/(R*100n))*100n,nearestCorrection:x-corrNear};
 const vals={finalOnly:ref};for(const [m,w] of Object.entries(us)) vals[m]=w*(2n*Q-w)*100n/den;
 for(const m of modes){let z=Number(vals[m]),d=z-Number(ref),r=rows[m];counts[m][z]++;if(d){r.differences++;if(d>0)r.up++;else r.down++;r.maxDifference=Math.max(r.maxDifference,Math.abs(d))}if(prev[m]!==undefined&&z<prev[m]){r.reversals++;if(!r.firstReverse)r.firstReverse={x:Number(x)/10000,previous:prev[m]/100,current:z/100}}prev[m]=z;if(z===601){r.peakCount++;if(r.peakLo===null)r.peakLo=Number(x)/10000;r.peakHi=Number(x)/10000}}
 }
 const total=Number(Q/step+1n);for(const m of modes)if(counts[m].reduce((a,b)=>a+b,0)!==total)throw Error("coverage");
 out.push({name,step:Number(step)/10000,total,rows,counts});
}
const C=3652572n,J=3637944n,h=C-J;
const bridge={C:Number(C)/10000,J:Number(J)/10000,h:Number(h)/10000,quarter:Number(h)/40000,half:Number(h)/20000,normalizedScale:Number(C)/Number(J)};
const result={out,bridge};console.log(JSON.stringify(result,null,2));