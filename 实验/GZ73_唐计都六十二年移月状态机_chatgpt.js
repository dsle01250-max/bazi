// GZ73: T1308 cycle-boundary anchors, competing carry models.
// New evidence: https://www.putixia.org/fojing/read_7058_7.html lines 97–101
// and read_7058_8.html lines 75–83. Only first three and last two slots needed.
const mod=(x,n)=>(x%n+n)%n,gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a*b/gcd(a,b);
const A={0:"牛5",1:"女初",2:"女4",10:"危10",11:"危14",742:"牛2",743:"牛5"};
const idx=(t,kind)=>{const q=Math.floor(t/744),r=mod(t,744);if(kind==="fixed")return r;if(kind==="linear+")return mod(r+q,744);if(kind==="linear-")return mod(r-q,744);if(kind==="row+")return r-r%12+mod(r%12+q,12);if(kind==="row-")return r-r%12+mod(r%12-q,12);throw Error(kind)};
const observed=["牛5","女初","女4"];
const boundary=["fixed","linear+","linear-","row+","row-"].map(kind=>{let ix=[0,744,1488].map(t=>idx(t,kind)),values=ix.map(i=>A[i]??"untranscribed");return {kind,ix,values,matches:values.filter((v,i)=>v===observed[i]).length}});
const periods=[["fixed",62],["row+",62*12],["linear+",62*744],["additive_3.4_deg",62*1800]].map(([kind,K])=>{let joint=lcm(lcm(K,93),60),pair=new Set(),states=new Set();for(let y=0;y<joint;y+=60){let r=mod(y,93),q=Math.floor(y/62),k=mod(y,62),v=kind==="additive_3.4_deg"?k+":"+mod(17*q,1800):idx(12*y,kind);pair.add(r+":"+v);states.add(r+":"+k+":"+mod(q,kind==="fixed"?1:kind==="row+"?12:kind==="linear+"?744:1800))}return {kind,K,joint,aliasStates:states.size,distinctIndexPairs:pair.size,bits:Math.log2(states.size)}});
const wCow=7.5,C=363.8;const jumps=[0,1,4].map((d,i)=>i===0?0:(wCow+d-5)*360/C);
const leap={solarSlots:19*12,lunarSlots:235,extra:7,ketuNominal:7*3.4,rahuNominal:-7*1.6};
// Boundary direction is supported by explicit anchors; carry across a row not distinguished.
const out={boundary,periods,jumps,leap,edge:{year806:0,year868:62,year930:124},crossRowExample:[11,12,13].map(t=>({t,linear:idx(744+t,"linear+"),row:idx(744+t,"row+")})),literalConflict:"改前牛五为二月 would imply backward relabeling if 前 means first cell; explicit Jan anchors support forward lookup instead."};
if(boundary[1].matches!==3||boundary[3].matches!==3||periods.some(x=>x.aliasStates!==x.joint/60))throw Error("GZ73 regression");
console.log(JSON.stringify(out,null,2));