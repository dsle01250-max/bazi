// Static source-table QA only.
function audit(raw){
 const A=raw.rows.slice(0,7).map(x=>x[4]),P=raw.rows.slice(0,7).map(x=>x[6]),Q=(raw.constants.turn.whole+raw.constants.turn.second/raw.constants.turn.secondDenominator)/raw.constants.dayLaw/4,Qnom=6+raw.constants.special[0].initial/raw.constants.dayLaw;
 const diffs=a=>{const all=[a];while(a.length>1){a=a.slice(1).map((x,i)=>x-a[i]);all.push(a)}return all};
 const dA=diffs(A),dP=diffs(P),bound=k=>2**(k-1);
 const obstructions=[4,5].map(k=>({k,bound:bound(k),observed:dP[k],violations:dP[k].map((v,i)=>({i,v})).filter(x=>Math.abs(x.v)>bound(k))}));
 const rateObstructions=[3,4].map(k=>({k,bound:bound(k),observed:dP[k+1],violations:dP[k+1].map((v,i)=>({i,v})).filter(x=>Math.abs(x.v)>bound(k))}));
 const v=1/Q;
 function anchored(y,peak){const c=(y[1]/peak-(2*v-v*v))/(v*(1-v)**2),a=2+c,b=-1-2*c;const f=t=>{let u=t/Q;return peak*(a*u+b*u*u+c*u*u*u)};const rows=y.map((actual,t)=>({t,actual,pred:f(t),res:f(t)-actual}));return {a,b,c,rows,holdoutMAE:rows.slice(2).reduce((s,x)=>s+Math.abs(x.res),0)/5}}
 const witness=Array.from({length:6},(_,n)=>{const rNumerator=131000-9355*n-1945*n*n;const angle=Math.floor((rNumerator+500)/1000),time=Math.floor((angle*5453+500)/1000);return {n,rNumerator,angle,time,observedAngle:dA[1][n],observedTime:dP[1][n]}});
 function partialBounds(q){
 const partial=(r0,r1,r5)=>{const c=(r5-5*r1+4*r0)/20,b=r1-r0-c;const f=t=>r0*t+b*t*(t-1)/2+c*t*(t-1)*(2*t-1)/6;return f(q)-f(6)};
 const w=[partial(1,0,0),partial(0,1,0),partial(0,0,1)],center=partial(131,120,36),err=.5*w.reduce((s,x)=>s+Math.abs(x),0);
 return {q,w,center,err,interval:[center-err,center+err],observed:raw.rows[6][3][0],requiredNearest:[10.5,11.5],requiredEvenIndependentEndpointRounding:[10,12]};
 }
 const bounds=[partialBounds(Q),partialBounds(Qnom)];
 if(obstructions.some(x=>!x.violations.length)||rateObstructions.some(x=>!x.violations.length)||witness.some(x=>x.angle!==x.observedAngle||x.time!==x.observedTime)||bounds.some(x=>x.interval[1]>=10))throw Error("static source QA regression");
 return {scope:"Static source arithmetic; witness selected after seeing table; no production ephemeris",Q,Qnom,A,P,dA,dP,obstructions,rateObstructions,anchoredAngle:anchored(A,550),anchoredTime:anchored(P,2999),witness,bounds}
}
if(typeof require!=="undefined"&&require.main===module){const fs=require("node:fs");console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ583_纪元月离二十八行电子原表结构化_chatgpt.json","utf8"))),null,2));}
