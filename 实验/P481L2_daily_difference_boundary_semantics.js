// P481L2: nominal tables, magnitude of speed; not a recovered historical rule.
// Columns: planet, stage, duration in chen ticks, arc in chen divisions, signed q, h.
// Transcribed New Tang shu 28 lower, lines 381-486. Venus disputed q signs follow literal new text.
const U=760;
const rows=[];
function pair(p,a,b,d,v,q,h=1,reverse=true){rows.push([p,a,d,v,q,h],[p,b,d,v,reverse?-q:q,h]);}
pair("木","合后伏","合前伏",17*U+332,3*U+332,9,2);
rows.push(["木","前顺",112*U,18*U+656,-6,5],["木","后顺",112*U,18*U+65,6,5]);
pair("木","前退","后退",43*U,5*U+369,11,6);
rows.push(["火","合后伏",71*U+735,54*U+735,-7,5],["火","合前伏",71*U+736,54*U+736,7,5]);
pair("火","前疾","后疾",214*U,136*U,-4,9);
pair("火","前迟","后迟",60*U,25*U,-4);
pair("火","前退","后退",31*U,8*U+473,5,6);
pair("土","合后伏","合前伏",18*U+415,U+415,9,2);
pair("土","前顺","后顺",83*U,7*U+241,-5,6);
pair("土","前退","后退",50*U,2*U+334,1,7);
pair("金","晨合后伏","晨合前伏",41*U+719,52*U+719,16,3);
pair("金","夕疾","晨疾",171*U,206*U,-9,5);
pair("金","夕迟","晨迟",42*U,31*U,-10);
pair("金","夕退","晨退",10*U,5*U,9);
pair("金","夕合前伏","夕合后伏",6*U,5*U,-15);
pair("水","晨合后伏","晨合前伏",16*U+715,33*U+715,22);
pair("水","夕疾","晨疾",12*U,17*U,-50);
pair("水","夕迟","晨迟",6*U,4*U,-76);
pair("水","夕合前伏","夕合后伏",11*U,6*U,31);
function audit(row) {
 const [planet,stage,T,A,q,h]=row;
 const t=BigInt(T),a=BigInt(A),b=BigInt(q),j=BigInt(h),u=760n;
 const den=2n*j*t*u*u;
 let sum=0n,left=0n,first=null,last=null,intervals=0;
 for(let p=0n;p<t;){
  const r=p+u>t?t:p+u,w=r-p;
  // Integral: M*w/U + s*(midpoint-D/2)*w/U; both in chen arc divisions.
  const term=2n*j*a*w*u*u+b*(t-u)*(p+r-t)*w;
  const leftTerm=2n*j*a*w*u*u+b*(t-u)*(2n*p-t)*w;
  sum+=term;left+=leftTerm; intervals++;
  if(first===null)first=Number(term)/Number(den)/Number(w)*U;
  last=Number(term)/Number(den)/Number(w)*U;
  p=r;
 }
 const D=T/U,M=A/D,s0=q/h,s=s0*(D-1)/D;
 const bound0=M-s*D/2,bound1=M+s*D/2;
 return {planet,stage,D,A:A/U,q,h,intervals,integer:T%U===0,exact:sum===a*den,
  leftResidual:(Number(left-a*den)/Number(den))/U,first,last,bound0,bound1,
  fullSpan:s*D,oldSpan:s0*(D-1),spanError:s*D-s0*(D-1),
  redefinedQ:q*D/(D-1),slopeRatio:s/s0};
}
const results=rows.map(audit);
const ints=results.filter(r=>r.integer), frac=results.filter(r=>!r.integer);
if(!results.every(r=>r.exact))throw Error("exact midpoint failed");
const report={rows:results.length,integer:ints.length,fractional:frac.length,exact:results.filter(r=>r.exact).length,
 integerLeftMAE:ints.reduce((a,r)=>a+Math.abs(r.leftResidual),0)/ints.length,
 fracLeftMAE:frac.reduce((a,r)=>a+Math.abs(r.leftResidual),0)/frac.length,
 maxSpanError:Math.max(...results.map(r=>Math.abs(r.spanError))),
 byPlanet:Object.fromEntries([...new Set(results.map(r=>r.planet))].map(p=>{const x=results.filter(r=>r.planet===p);return [p,{rows:x.length,exact:x.filter(r=>r.exact).length,minRatio:Math.min(...x.map(r=>r.slopeRatio)),maxRatio:Math.max(...x.map(r=>r.slopeRatio)),leftMax:Math.max(...x.map(r=>Math.abs(r.leftResidual)))}]})),
 results};

console.log(JSON.stringify(report,null,2));
