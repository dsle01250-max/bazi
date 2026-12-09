function run(){
 const d=Math.PI/180,R=1/d,k=360/365.25,e=23.44*d;
 const f=a=>Math.atan(Math.tan(e)*Math.sin(a));
 const clamp=x=>Math.max(-1,Math.min(1,x));
 const rows=[];
 for(let a=0;a<360;a+=5)for(let dec=-85;dec<=85;dec+=5){let A=a*d,D=dec*d,F=f(A),W=D-F;
 let x=Math.cos(D)*Math.cos(A),y=Math.cos(D)*Math.sin(A),z=Math.sin(D),Y=y*Math.cos(e)+z*Math.sin(e),Z=z*Math.cos(e)-y*Math.sin(e),B=Math.asin(clamp(Z)),L=Math.atan2(Y,x),backY=Math.cos(B)*Math.sin(L)*Math.cos(e)-Math.sin(B)*Math.sin(e),backZ=Math.cos(B)*Math.sin(L)*Math.sin(e)+Math.sin(B)*Math.cos(e),backA=Math.atan2(backY,Math.cos(B)*Math.cos(L)),backD=Math.asin(clamp(backZ));
 rows.push({a,dec,W:W*R,B:B*R,error:Math.abs(Math.sin(B)-Math.cos(e)/Math.cos(F)*Math.sin(W)),roundTrip:Math.max(Math.abs(Math.atan2(Math.sin(backA-A),Math.cos(backA-A)))*R,Math.abs(backD-D)*R)});
 }
 const original={X:[1,32.5,53.5],Z:[2.5,40.75,57.08],T:[.75,28.75,71],G:[8,38,49],A:[2.5,58,34.25]};
 const changed={...original,X:[1,32.5,63.5],G:[8,48,49]};
 const pairResults=Object.entries({original,changed}).map(([variant,data])=>({variant,pairs:[["X","Z"],["X","T"],["G","A"]].map(([i,j])=>{let [u,q,w]=data[i],[v,p,z]=data[j],D1=(90-k*q)*d,D2=(90-k*p)*d,da=k*(u-v)*d,sep=Math.acos(clamp(Math.sin(D1)*Math.sin(D2)+Math.cos(D1)*Math.cos(D2)*Math.cos(da)))*R,req=Math.abs(w-z)*k;return {pair:i+j,sep,req,residualLowerBound:Math.max(0,req-sep)}})}));
 const holdout=[["织女",.81,.98],["帝座",-.30,.91],["候",.59,1.47],["宦者",.49,1.78],["宗正",.13,.68],["宗人",2.16,2.57],["宗",-9.45,-9.01],["东西咸",3.79,3.71],["天江",.24,.14],["建",-.96,-.95],["天弁",1.99,2.12],["河鼓",-1.05,-1.05],["离珠",1.16,1.23],["匏瓜",-.01,.18],["天苑",-8.40,-10.69],["参旗",7.80,6.96],["玉井",-18.36,-19.50],["屏",-5.48,-6.78],["厕",-1.51,-2.53],["天矢",1.19,.03],["军市",8.61,8.09],["野鸡",-.26,-.61],["狼",-2.35,-2.50],["弧",3.76,3.66],["老人",1.60,1.44],["稷",1.12,-.92]];
 function stats(a){const n=a.length,mae=i=>a.reduce((s,x)=>s+Math.abs(x[i]),0)/n,rmse=i=>Math.sqrt(a.reduce((s,x)=>s+x[i]**2,0)/n);return {n,mae:[mae(1),mae(2)],rmse:[rmse(1),rmse(2)],win:[a.filter(x=>Math.abs(x[1])<Math.abs(x[2])).length,a.filter(x=>Math.abs(x[2])<Math.abs(x[1])).length],ties:a.filter(x=>Math.abs(x[1])===Math.abs(x[2])).length};}
 const result={grid:rows.length,maxIdentity:Math.max(...rows.map(x=>x.error)),maxRoundTrip:Math.max(...rows.map(x=>x.roundTrip)),maxDifference:Math.max(...rows.map(x=>Math.abs(x.W-x.B))),over90:rows.filter(x=>Math.abs(x.W)>90).length,holdout,pairResults,statistics:{all:stats(holdout),middle:stats(holdout.slice(0,14)),outer:stats(holdout.slice(14))}};
 const checks={identity:result.maxIdentity<1e-12,roundTrip:result.maxRoundTrip<1e-9,sign:rows.every(x=>Math.abs(x.W)<1e-10||Math.sign(x.W)===Math.sign(x.B)),absBound:rows.every(x=>Math.abs(x.B)<=Math.abs(x.W)+1e-9),beyond90:result.over90>0,trueRejectXT:pairResults.every(v=>v.pairs[1].residualLowerBound>0),trueNotRejectXZ:pairResults.every(v=>v.pairs[0].residualLowerBound===0),n:holdout.length===26};if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {...result,checks};
}
console.log(JSON.stringify(run(),null,2));
