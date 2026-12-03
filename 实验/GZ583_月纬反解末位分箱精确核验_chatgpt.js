// Frozen Song/Gold-Yuan latitude inverse bins, exact integer arithmetic; no production.
const U=10000n,den=1375n*U*U*500n*U*500n*U;
const results=[];
for(const [name,Q] of [["纪元",909486n],["金元",909484n]]){
 const R=500n*U;
 const num=x=>{let u=x*(R-Q+x);return u*(2n*Q*R-u)};
 const bin=x=>num(x)*100n/den;
 function lower(k){let l=0n,r=Q+1n;while(l<r){let m=(l+r)/2n;if(bin(m)>=k)r=m;else l=m+1n}return l}
 let rows=[];let max=bin(Q);for(let k=0n;k<=max;k++){let a=lower(k),b=lower(k+1n);rows.push({bin:Number(k)/100,lo:Number(a)/10000,hi:Number(b-1n)/10000,count:Number(b-a)})}
 const sum=rows.reduce((s,r)=>s+r.count,0);if(sum!==Number(Q+1n))throw Error("coverage");
 const maxRow=rows.reduce((a,b)=>a.count>b.count?a:b);
 const selections=[0,100,300,500,590,600,601].map(k=>rows[k]);
 const fullRingCounts=rows.map((r,k)=>4*r.count-(k===0?2:0)-(k===Number(max)?2:0));
 if(fullRingCounts.reduce((a,b)=>a+b,0)!==4*Number(Q))throw Error("full ring coverage");
 results.push({name,Q:Number(Q)/10000,peak:Number(num(Q))/Number(den),bins:rows.length,sum,maxRow,first:rows[0],last:rows.at(-1),selections,fullRingPeakCount:fullRingCounts.at(-1),fullRingZeroCount:fullRingCounts[0],rows});
}
console.log(JSON.stringify(results,null,2));