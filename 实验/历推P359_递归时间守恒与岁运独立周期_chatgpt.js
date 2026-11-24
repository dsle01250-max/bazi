// P359 V8 core executed; saved combined script not independently rerun.
const Y=[6n,10n,7n,18n,16n,19n,17n,7n,20n],N=120n;
let a=[1n];for(let d=1;d<=5;d++){a=a.flatMap(x=>Y.map(y=>x*y));let D=N**BigInt(d-1),total=a.reduce((s,x)=>s+x,0n),err=0;for(let i=0;i<a.length;i+=9){let v=a.slice(i,i+9).reduce((s,x)=>s+x,0n);if(d===1?v!==N:v!==a[i]/Y[0]*N)err++}let day=a.map(x=>Number(x*360n)/Number(D)),round=a.reduce((s,x)=>s+(2n*x*360n+D)/(2n*D),0n);console.log({d,count:a.length,conserved:total===N*D,parentErrors:err,minDay:Math.min(...day),maxDay:Math.max(...day),roundDrift:String(round-43200n)})}
const mod=(x,n)=>(x%n+n)%n;
for(let sex of [1,-1]){let cases=[];for(let b=0;b<12;b++){let s=10-3*(b%4),ds=new Set(),hits=0;for(let n=0;n<12;n++){let d=mod(s+sex*n-b-n,12);ds.add(d);hits+=d===0}cases.push({b,s,hits,diffs:ds.size})}console.log({sex,cases})}
for(let d of [1,-1])for(let a of [2,6]){let states12=new Set(),states60=new Set(),at=[];for(let n=0;n<600;n++){let g=d*Math.floor(n/10),annual=n+a;states12.add(mod(g,12)+","+mod(annual,12));states60.add(mod(g,60)+","+mod(annual,60));if(n%10===0&&n<120)at.push(mod(annual,12))}console.log({d,a,distinct12:states12.size,distinct60:states60.size,startPhases:at})}
let r=[[10,1,5,4,7],[9,1,3,12,21],[8,1,1,21,5],[11,1,6,23,17],[13,1,10,8,7],[12,1,8,17,7],[7,1,0,0,10],[12,1,8,17,3],[13,1,10,8,17],[7,1,0,0,0]];
for(let y of [360,365.25]){let err=r.map(([Y,a,m,d,h])=>24*(a*y+m*y/12+d+h/24-Y*y/7));console.log({y,err,mae:err.reduce((s,v)=>s+Math.abs(v),0)/err.length})}
