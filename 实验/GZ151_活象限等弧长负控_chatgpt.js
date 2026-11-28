const R=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,0.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3];
function run(R){
 const C=365.2575,Q=C/4,k=360/C,mod=(x,m)=>((x%m)+m)%m,rb=R.map((_,i)=>R.slice(0,i).reduce((a,b)=>a+b,0)),r0=mod(rb[10]+6+315.1075,C);
 const Ns=[0,19,313,166,319,95,241,47,287,62,222];
 const dr=n=>{let j=Math.floor(n/100);return (mod(n*(3652425-j)+3151075,3652575+j)-3151075)/10000};
 const delta=(a,K)=>{let j=Math.floor(mod(a,C)/Q),u=mod(a,Q),x=Math.min(u,Q-u);return (j%2?-1:1)*x*(K-x)/1000};
 const F=(a,N,K)=>a+delta(a-N,K);
 let E={sameSpan:[],newOnly:[],shared:[],sharedTrunc:[],sharedNearest:[]},diff={trunc:[],nearest:[]},invalid=0,changed={trunc:0,nearest:0};
 for(let n of Ns)for(let j=0;j<360;j++){
  const old=j*C/360,newN=old-1.46408,a=old-Q,K=98+24*Math.cos(j*Math.PI/180),K2=98+24*Math.cos((j-1.46408*k)*Math.PI/180),goal=newN,ref=F(goal,old,K)-F(a,old,K);
  const getb=d=>Math.max(...rb.map(b=>{let x=mod(b-r0-d,C);return x+C*Math.floor((goal-x)/C)}));
  let b=getb(dr(n)),bt=getb(Math.trunc(dr(n))),bn=getb(Math.round(dr(n)));
  invalid+=Number(b<a||bt<a||bn<a);changed.trunc+=Number(Math.abs(b-bt)>1);changed.nearest+=Number(Math.abs(b-bn)>1);
  const bridge=b=>F(b,old,K)-F(a,old,K)+F(goal,newN,K2)-F(b,newN,K2);
  let q=bridge(b);E.sameSpan.push((goal-a-ref)*k);E.newOnly.push((F(goal,newN,K2)-F(a,newN,K2)-ref)*k);E.shared.push((q-ref)*k);E.sharedTrunc.push((bridge(bt)-ref)*k);E.sharedNearest.push((bridge(bn)-ref)*k);diff.trunc.push((bridge(bt)-q)*k);diff.nearest.push((bridge(bn)-q)*k)
 }
 const stat=a=>({n:a.length,rmse:Math.sqrt(a.reduce((s,x)=>s+x*x,0)/a.length),max:Math.max(...a.map(Math.abs))});
 return {scope:"synthetic node phase / K cosine; old chart extension is comparison reference, not historical observation",invalid,changed,E:Object.fromEntries(Object.entries(E).map(([k,a])=>[k,stat(a)])),stepEffect:Object.fromEntries(Object.entries(diff).map(([k,a])=>[k,stat(a)]))};
}
console.log(JSON.stringify(run(R),null,2));
