// ChatGPT-Web; BigInt rational arithmetic; no modern ephemeris or fitted coefficients.
const run = ()=>{
 const U=3040n,M=89773n,S=1110343n,N=96961737n,T=6701279n,D=80n*U;
 const rates=[297,259,220,180,139,97,42,-64,-106,-148,-189,-229,-267,-297,-289,-250,-211,-171,-130,-87,-18,73,116,157,198,237,276,165];
 const nodes=[0,297,556,776,956,1095,1192,1234,1170,1064,916,727,498,231,-66,-355,-605,-816,-987,-1117,-1204,-1222,-1149,-1033,-876,-678,-441,-165];
 const bad=new Set([6,13,20,27]),pairs=[];
 const abs=x=>x<0n?-x:x,sgn=x=>x<0n?-1n:1n;
 const check=(x,msg)=>{if(!x)throw Error(msg)};
 for(let i=0;i<27;i++)if(!bad.has(i)&&!bad.has(i+1)){check(rates[i]*rates[i+1]>0,"same sign");check(nodes[i]+rates[i]===nodes[i+1]&&nodes[i+1]+rates[i+1]===nodes[i+2],"nodes");pairs.push(i);}
 const mod=(a,b)=>(a%b+b)%b;
 const out={pairDays:pairs.map(i=>i+1),grid:{count:0,firstStageIdentity:0,quadraticMonotonic:0,linearEq:0,zAsIncrementEndpoints:0,zAsIncrementEndpointCount:0,linearDeltaMAE:0,maxDelta:0,maxPair:null,phaseShift:{tableGainLoss:{outside:0,below:0,above:0},opposite:{outside:0,below:0,above:0}},by:[]},events:[]};
 const den=2n*U*U;
 for(const i of pairs){let a=BigInt(rates[i]),b=BigInt(rates[i+1]),m=abs(a),n=abs(b),d=abs(m-n),sig=sgn(a),gain=i<7||(i>=14&&i<21),c2=m+n,prev=null,stat={day:i+1,rate:[Number(a),Number(b)],maxDelta:0};
 for(let r=0n;r<=U;r++){let znum=m>=n?d*(2n*U-r):d*r; // z denominator 2U
 let avgnum=c2*U+znum-(m<n?2n*d*U:0n);
 let qnum=2n*U*r*a+(b-a)*r*(r-U),lnum=2n*U*r*a;
 check(sig*r*avgnum===qnum,"first-stage identity");out.grid.firstStageIdentity++;out.grid.count++;
 if(prev===null||sig*(qnum-prev)>=0n)out.grid.quadraticMonotonic++;prev=qnum;
 let delta=Number(abs(qnum-lnum))/Number(den);out.grid.linearDeltaMAE+=delta;if(delta===0)out.grid.linearEq++;if(delta>out.grid.maxDelta){out.grid.maxDelta=delta;out.grid.maxPair={day:i+1,r:Number(r)}}stat.maxDelta=Math.max(stat.maxDelta,delta);
 // z as accumulated increment (explicit negative control; not asserted historical).
 if(r===0n||r===U){out.grid.zAsIncrementEndpointCount++;if(sig*znum*U===qnum)out.grid.zAsIncrementEndpoints++;}
 // "half it and add/subtract from entering remainder": two directional probes, raw time-count arithmetic.
 for(const [k,sign] of [["tableGainLoss",gain?1n:-1n],["opposite",gain?-1n:1n]]){let rn=4n*U*r+sign*znum;let o=out.grid.phaseShift[k];if(rn<0n||rn>4n*U*U){o.outside++;if(rn<0n)o.below++;else o.above++;}}
 }
 out.grid.by.push(stat);
 }
 out.grid.linearDeltaMAE/=out.grid.count;
 // Correct M, lunar-only calendar diagnostic, ordinary pairs only, 1610 lunations × 4 phases.
 let A=N*S;A-=mod(A,M);
 const floor=(a,b)=>(a-mod(a,b))/b;
 const groups=Array.from({length:4},()=>({n:0,skipped:0,mae:0,max:0,dateChanged:0,advance:0,delay:0,examples:[]}));
 for(let j=0;j<6440;j++){let absTime=80n*A+BigInt(j)*20n*M,phase=mod(absTime,T),i=Number(phase/D),r=phase% D,g=groups[j%4];if(!pairs.includes(i)){g.skipped++;continue;}
 // use exact phase as fraction r/D; corrections are historical count units / U day.
 let a=BigInt(rates[i]),b=BigInt(rates[i+1]),base=BigInt(nodes[i]),den2=2n*D*D,lin=base*den2+2n*D*r*a,quad=lin+(b-a)*r*(r-D);
 let delta=Number(abs(quad-lin))/Number(den2);g.n++;g.mae+=delta;g.max=Math.max(g.max,delta);
 let lday=floor(absTime*den2+80n*lin,D*den2),qday=floor(absTime*den2+80n*quad,D*den2);
 if(lday!==qday){g.dateChanged++;if(qday>lday)g.delay++;else g.advance++;if(g.examples.length<3)g.examples.push({lunation:Math.floor(j/4),quarter:j%4,turnDay:i+1,phase:Number(r)/Number(D),linearDay:String(lday),quadraticDay:String(qday),deltaCounts:Number(quad-lin)/Number(den2)});}
 }
 for(const g of groups)g.mae/=g.n;
 out.events=groups;return out;
};
console.log(JSON.stringify(run(),null,2));
