function experiment(){
 const mod=(x,n)=>((x%n)+n)%n,Y=365,wrap=x=>mod(x+12,24)-12;
 const A=[1,3,5,5,6,3,4,8,10,8,4,1],B=[2,3,5,5,6,3,7,8,10,8,4,1],qi=["雨水","春分","谷雨","小满","夏至","大暑","处暑","秋分","霜降","小雪","冬至","大寒"];
 const q=(d,arr)=>{let i=-1;for(let k=0;k<12;k++)if(d>=k*Y/12+arr[k])i=k;return i};
 const rows=Array.from({length:600},(_,i)=>{const u=i/600,f=24*u,n=Math.floor(i/50),coarse=2*n,residual=f-coarse;return {i,f,coarse,residual,coarseOnly:coarse,fullPlus:coarse+f,fullMinus:coarse-f,residualPlus:coarse+residual}});
 const summary={};for(let key of ["coarseOnly","fullPlus","fullMinus","residualPlus"]){let err=rows.map(x=>Math.abs(wrap(x[key]-x.f)));summary[key]={mae:err.reduce((s,x)=>s+x,0)/600,max:Math.max(...err),exact:err.filter(x=>x<1e-9).length}}
 const days=Array.from({length:365},(_,d)=>{let f=24*d/Y,a=q(d,A),b=q(d,B),r=f-2*a;return{d,a,b,f,r,matched:2*a+r,mixed:2*b+r,error:2*(b-a)}});
 const differing=days.filter(x=>x.a!==x.b),windows=A.map((a,i)=>({qi:qi[i],a,b:B[i],duration:Math.abs(a-B[i])})).filter(x=>x.duration);
 const maxR=Math.max(...days.map(x=>x.r)),minR=Math.min(...days.map(x=>x.r));
 const checks={sixHundred:rows.length===600,residualExact:summary.residualPlus.exact===600,plusMismatch:summary.fullPlus.exact===50,minusMismatch:summary.fullMinus.mae>summary.coarseOnly.mae,annualResidual:days.every(x=>Math.abs(x.matched-x.f)<1e-9),mixedError:days.every(x=>Math.abs(x.mixed-x.f-x.error)<1e-9),window4:windows.reduce((s,x)=>s+x.duration,0)===4,day4:differing.length===4,resetOutside:days.some(x=>x.r>=2)};
 return {summary,windows,differing,maxR,minR,rows,days,checks,winding:{coarse:1,fullPlus:2,fullMinus:0,residualPlus:1}};
}
console.log(JSON.stringify(experiment(),null,2));
