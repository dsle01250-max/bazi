// GZ583 candidate source contract; NOT registered, NOT an authorized historical run.
// Inputs are explicit synthetic rational strings, not historical reconstruction.
export function jiyuanAnchorContract(i){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
  const q=(n,d=1n)=>{if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]};
  const parse=s=>{if(typeof s!=="string"||!/^[-]?(0|[1-9][0-9]{0,29})(\/[1-9][0-9]{0,29})?$/.test(s))throw Error("exact rational string required");let [a,b="1"]=s.split("/");return q(BigInt(a),BigInt(b))};
  const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],wrap=(a,c)=>{let n=a[0]*c[1],d=a[1]*c[0],k=n/d;if(n<0n&&n%d!==0n)k--;return sub(a,mul(q(k),c))},fmt=a=>a[0]+"/"+a[1];
  if(!i||Object.keys(i).sort().join(",")!=="A,P,W,d,frame"||i.frame!=="jiyuan.S79.L477_L482.same_epoch_ancient_degrees")throw Error("BLOCKED missing or wrong reference frame");
  const v=q(72900n,5453n),C=q(213018017n,583200n),J=q(1818972n,5000n),T=q(198377088n,7290000n),S=q(215278n,7290n);
  const d=parse(i.d),A=parse(i.A),W=parse(i.W),P=parse(i.P);
  // Conservative declared domain of the candidate; not a claimed historical input range.
  if(cmp(d,q(0n))<0n||cmp(d,S)>=0n||cmp(A,q(0n))<0n||cmp(A,C)>=0n||cmp(W,q(0n))<0n||cmp(W,C)>=0n)throw Error("BLOCKED input outside declared half-open coordinate domain");
  const tc=sub(d,mul(P,q(1n,7290n))),l0=wrap(add(add(W,A),mul(v,d)),C),l1=wrap(add(l0,J),C);
  return {scope:"CONDITIONAL_CONTINUOUS_SOURCE_CONTRACT_ONLY",meanRelativeDays:fmt(d),correctedRelativeDays:fmt(tc),initialAncientLongitude:fmt(l0),nextAncientLongitude:fmt(l1),periodBridgeResidual:fmt(sub(mul(v,T),J)),cycle:fmt(C),crossesMeanMonth:cmp(tc,q(0n))<0n||cmp(tc,S)>=0n};
}
export function syntheticContractChecks(){
  const f=jiyuanAnchorContract,i={frame:"jiyuan.S79.L477_L482.same_epoch_ancient_degrees",d:"1",A:"20",W:"5",P:"0"};
  let a=f(i),b=f({...i,P:"729"}),c=f({...i,P:"-729"}),d=f({...i,d:"0",A:"0",W:"0",P:"1"}),e=f({...i,W:"365",A:"0",d:"1"});
  let checks={pNoAngle:a.initialAncientLongitude===b.initialAncientLongitude&&a.initialAncientLongitude===c.initialAncientLongitude,sign:b.correctedRelativeDays==="9/10"&&c.correctedRelativeDays==="11/10",residual:a.periodBridgeResidual==="3/973750",zero:d.initialAncientLongitude==="0/1"&&d.crossesMeanMonth,wrap:e.initialAncientLongitude==="41697237299/3180189600",knownFixture:a.initialAncientLongitude==="209225/5453"&&a.nextAncientLongitude==="2934198517931/79504740000"};
  for(const [key,patch] of Object.entries({wrongFrame:{frame:"gt"},badD:{d:"30"},badNumber:{d:1},invalidW:{W:"366"},extra:{extra:"0"}})){try{f({...i,...patch});checks[key]=false}catch{checks[key]=true}}
  return {checks,fixtures:{a,b,c,d,e}};
}
// For manual source QA only: import this module and call syntheticContractChecks.
// No CLI registration; no production result or cache. No epoch, lunar table, historical rounding or nine-road restoration.

// Actual V8 synthetic QA: {"checks":{"pNoAngle":true,"sign":true,"residual":true,"zero":true,"wrap":true,"knownFixture":true,"wrongFrame":true,"badD":true,"badNumber":true,"invalidW":true,"extra":true},"fixtures":{"a":{"scope":"CONDITIONAL_CONTINUOUS_SOURCE_CONTRACT_ONLY","meanRelativeDays":"1/1","correctedRelativeDays":"1/1","initialAncientLongitude":"209225/5453","nextAncientLongitude":"2934198517931/79504740000","periodBridgeResidual":"3/973750","cycle":"213018017/583200","crossesMeanMonth":false},"b":{"scope":"CONDITIONAL_CONTINUOUS_SOURCE_CONTRACT_ONLY","meanRelativeDays":"1/1","correctedRelativeDays":"9/10","initialAncientLongitude":"209225/5453","nextAncientLongitude":"2934198517931/79504740000","periodBridgeResidual":"3/973750","cycle":"213018017/583200","crossesMeanMonth":false},"c":{"scope":"CONDITIONAL_CONTINUOUS_SOURCE_CONTRACT_ONLY","meanRelativeDays":"1/1","correctedRelativeDays":"11/10","initialAncientLongitude":"209225/5453","nextAncientLongitude":"2934198517931/79504740000","periodBridgeResidual":"3/973750","cycle":"213018017/583200","crossesMeanMonth":false},"d":{"scope":"CONDITIONAL_CONTINUOUS_SOURCE_CONTRACT_ONLY","meanRelativeDays":"0/1","correctedRelativeDays":"-1/7290","initialAncientLongitude":"0/1","nextAncientLongitude":"454743/1250","periodBridgeResidual":"3/973750","cycle":"213018017/583200","crossesMeanMonth":true},"e":{"scope":"CONDITIONAL_CONTINUOUS_SOURCE_CONTRACT_ONLY","meanRelativeDays":"1/1","correctedRelativeDays":"1/1","initialAncientLongitude":"41697237299/3180189600","nextAncientLongitude":"463064475203/39752370000","periodBridgeResidual":"3/973750","cycle":"213018017/583200","crossesMeanMonth":false}}}
