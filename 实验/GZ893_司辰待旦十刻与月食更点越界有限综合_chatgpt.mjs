// GZ893 independent experiment; GZ892 frozen six-row slice.
const frozen=[
  {
    "term": "冬至",
    "N": 59.95887408459031,
    "watchS": 8.991774816918063,
    "watchY": 10.991774816918063,
    "angleS": 82.48312594059679,
    "stepS": 32.93302962376128
  },
  {
    "term": "立春",
    "N": 57.01001361490288,
    "watchS": 8.402002722980576,
    "watchY": 10.402002722980576,
    "angleS": 87.88334093979904,
    "stepS": 30.772943624080384
  },
  {
    "term": "春分",
    "N": 50,
    "watchS": 7,
    "watchY": 9,
    "angleS": 100.7207,
    "stepS": 25.638
  },
  {
    "term": "立夏",
    "N": 43.13162565487282,
    "watchS": 5.626325130974564,
    "watchY": 7.626325130974564,
    "angleS": 113.29867665910693,
    "stepS": 20.606809336357227
  },
  {
    "term": "夏至",
    "N": 40.04112591540969,
    "watchS": 5.0082251830819375,
    "watchY": 7.0082251830819375,
    "angleS": 118.9582740594032,
    "stepS": 18.34297037623872
  },
  {
    "term": "秋分",
    "N": 50,
    "watchS": 7,
    "watchY": 9,
    "angleS": 100.7207,
    "stepS": 25.638
  }
];
function run(frozen){
 const rows=frozen.map(r=>{const C=(r.N-5)/2,E=100-C,G=r.watchS,W=r.watchY,end=E+5*G, dawn=100+C, classify=(t,g)=>{const u=((t%100)+100)%100;const x=u<=C+1e-10?u+C:u>=E-1e-10?u-E:null;if(x===null)return null;const q=Math.floor(x/g+1e-9),p=Math.floor((x-q*g)/(g/5)+1e-8);return {elapsed:x,q,p,watch:q+1,valid:q<5};};
 return {...r,C,E,end,endMod:end%100,dawn,gap:dawn-end,midnight:classify(0,G),postEnd:classify(end+.01,G),nearDawn:classify(dawn-.01,G),ordinaryNearDawn:classify(dawn-.01,W),firstEnd:classify(end,G),institutionFixedPan:25-8,modelPan:end%100,deltaPan:(end%100)-17,arcPerKe:r.stepS/G,angleGap:36.6257};});
 const P=366.2572, Q=365.2572, song77=36.525;const angles={song77,jiYuan:36.6257,difference:36.6257-song77,dayRing77:Q/10,siderealProxy79:P/10,residual77:song77-Q/10,residual79:36.6257-P/10};const checks={six:rows.length===6,tenKe:rows.every(r=>Math.abs(r.gap-10)<1e-9),overflowAfterEnd:rows.every(r=>!r.postEnd.valid),ordinaryCovers:rows.every(r=>r.ordinaryNearDawn.valid),midnightPreserved:rows.every(r=>r.midnight.valid),arcScale:rows.every(r=>Math.abs(r.arcPerKe-P/100)<.0001),fixedPanNotUniversal:rows.some(r=>Math.abs(r.deltaPan)>1),angleRegistersDifferent:Math.abs(angles.difference-.1007)<1e-9};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {scope:"six frozen conditional night lengths; zero-based arithmetic quotient, not attested historical event label",rows,angles,checks};
}
console.log(JSON.stringify(run(frozen),null,2));
