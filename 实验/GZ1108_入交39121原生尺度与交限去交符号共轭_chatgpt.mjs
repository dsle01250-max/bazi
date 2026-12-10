function run(){
 const K=187000/478,k=391.21;
 // Four seasonal quadrants: winter->spring, spring->summer, summer->autumn, autumn->winter.
 const cases=[];let maxResidual=0,flips=0,wrong=0;
 for(let season=0;season<4;season++)for(const morning of [true,false])for(const node of [0,1])for(const before of [true,false])for(const N of [-1,0,2])for(const E of [0,1,3])for(const r of [.1,1,5,10]){
  const yin=node===0?before:!before, orient=node===0?-1:1, d=before?-r:r,z=orient*d;
  // Explicit Shoushi sign, from four input labels, for moving boundary.
  const first=season===0||season===3, ying=season<2;
  const sN=(first?1:-1)*(before?1:-1)*(yin?-1:1);
  const sE=(ying===morning?1:-1)*(before?1:-1)*(yin?-1:1);
  const B=sN*N+sE*E, zS=orient*(d-B);
  // Gengwu magnitude addition sign depends on initial yin/yang; signed z positive yin.
  const gN=(first?-1:1)*(yin?1:-1),gE=(ying===morning?-1:1)*(yin?1:-1);
  const signedMagnitude=r+gN*N+gE*E;
  const zG=(yin?1:-1)*signedMagnitude;
  const err=zG-zS;maxResidual=Math.max(maxResidual,Math.abs(err));
  if(signedMagnitude<0){flips++;if(Math.sign(zS)!==Math.sign(z))wrong++}
  cases.push({season,morning,node,before,N,E,r,zS,zG,err,signedMagnitude});
 }
 const anchors=[{node:"正交",shift:363.7934-357.64},{node:"中交",shift:188.05-181.8967}].map(({node,shift})=>({node,shift,peak:shift*k,outer:(shift+8)*k,inner:(shift-6)*k,zeroG0Shou:(6-shift)/.6,peakG2400Shou:Math.abs(2400/k-shift)}));
 const endpoints=[0,60,2400,2400.0001,5500].map(r=>({r,G:r<=2400?r/248:(5500-r)/320,S:Math.max(0,r/k>=anchors[0].shift?(8-(r/k-anchors[0].shift))/.8:(6-(anchors[0].shift-r/k))/.6)}));
 const checks=[cases.length===1152,maxResidual<1e-12,flips>0,wrong===flips,Math.abs(K-k)<.004,anchors.every(x=>x.inner>0),anchors.every(x=>x.peak>2400),anchors.every(x=>x.outer>5500),Math.abs(endpoints[0].S)<1e-12,endpoints[2].S>endpoints[2].G,Math.abs(endpoints[4].G)<1e-12&&endpoints[4].S>0];
 if(!checks.every(Boolean))throw Error(JSON.stringify({checks,n:cases.length,maxResidual,flips,wrong,anchors,endpoints}));
 return {K,k,relativePPM:(K/k-1)*1e6,casesCount:cases.length,maxResidual,flips,wrong,anchors,endpoints,checks,signSamples:cases.filter(c=>c.r===.1&&c.N===2&&c.E===1),scope:"normalized same N/E magnitudes, shared season gates; no literal full native agreement: Gengwu equinox special two days 2100, differing anchors, rounded kernels, distinct magnitude functions and historical time input excluded; zero tie unassigned"};
}
console.log(JSON.stringify(run(),null,2));
