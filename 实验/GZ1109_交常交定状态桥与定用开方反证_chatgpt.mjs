function run(){
 const k=391.21,P=142319.930620,D=363.7936,ms=13.36875,T=27.212224;
 const closure={gComputed:P/k,gPrinted:D,gResidual:P/k-D,sComputed:T*ms,sPrinted:363.7934,sResidual:T*ms-363.7934,gSlope:5230/k,sSlope:ms};
 const bridge=[];let mx=0;
 for(const F of [1000,70000,140000])for(const S of [-300,0,300])for(const M of [-200,-50,0,50,200])for(const A of [-1,0,1]){
  const angle=(F+S+M)/k+A,phase=F+S+10*M/127;
  const residual=k*angle-phase,expected=117*M/127+k*A;
  mx=Math.max(mx,Math.abs(residual-expected));bridge.push({F,S,M,A,angle,phase,residual,expected});
 }
 const durations=Array.from({length:10001},(_,i)=>{const m=i/1000;const s=Math.sqrt(m*(20-m))/10,g=m*(30-m)/200;return{m,s,g,delta:s-g}});
 const peak=durations.reduce((a,b)=>Math.abs(b.delta)>Math.abs(a.delta)?b:a);
 const shape=durations.filter((_,i)=>i%1000===0||i===100);
 const special={candidateOverride:2100,scaled:2100/k,nominalEquinox:1744-100*(182.62835/2)**2/478,margin:2100/k-4.46,interpretation:"原文定气一词作用对象未锁；仅条件数量级，不执行覆盖/加法"};
 const seam={left:2400/248,right:3100/320,jump:3100/320-2400/248,ratioEarly:248/(.6*k),ratioLate:320/(.8*k),sEarly:.6*k,sLate:.8*k};
 const checks=[Math.abs(closure.gResidual)<.01,Math.abs(closure.sResidual)<.001,bridge.length===135,mx<1e-9,bridge.some(r=>Math.abs(r.residual)>500),bridge.filter(r=>r.M===0&&r.A===0).every(r=>Math.abs(r.residual)<1e-9),durations.length===10001,Math.abs(peak.delta)>.1,shape[0].s===0&&shape[0].g===0,Math.abs(seam.jump)>0,Math.abs(seam.ratioEarly-seam.ratioLate)>.01];
 if(!checks.every(Boolean))throw Error(JSON.stringify({checks,closure,peak,seam,mx}));
 return{closure,bridge,bridgeMaxIdentityResidual:mx,bridgeMaxMagnitude:Math.max(...bridge.map(r=>Math.abs(r.residual))),shape,peak,seam,special,checks,scope:"synthetic input state tuples; signed solar/lunar time correction and lunar angular correction not independently physically constrained; duration normalized separately at m=10 with rate frozen, no historical eclipse reproduction; no equinox exception implementation"};
}
console.log(JSON.stringify(run(),null,2));
