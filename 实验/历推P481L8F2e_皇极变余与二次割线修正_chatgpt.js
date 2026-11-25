// Conditional probes; exact BigInt identities, no ephemeris.
const run = ()=>{
const U=3040n,D=80n*U,T=6701279n,M=89773n,S=1110343n,N=96961737n;
const rates=[297,259,220,180,139,97,42,-64,-106,-148,-189,-229,-267,-297,-289,-250,-211,-171,-130,-87,-18,73,116,157,198,237,276,165];
const nodes=[0,297,556,776,956,1095,1192,1234,1170,1064,916,727,498,231,-66,-355,-605,-816,-987,-1117,-1204,-1222,-1149,-1033,-876,-678,-441,-165];
const bad=new Set([6,13,20,27]),pairs=Array.from({length:27},(_,i)=>i).filter(i=>!bad.has(i)&&!bad.has(i+1));
const abs=x=>x<0n?-x:x,sgn=x=>x<0n?-1n:1n,mod=(a,b)=>(a%b+b)%b,floor=(a,b)=>(a-mod(a,b))/b,ratio=(a,b)=>Number(a)/Number(b);
const assert=(x,m)=>{if(!x)throw Error(m)};
function evalP(a,b,x,L){return 2n*a*x*L+(a-b)*x*(L-x)}
function evalPoint(i,r,H){
 const a=BigInt(rates[i]),b=BigInt(rates[i+1]),m=abs(a),n=abs(b),d=abs(m-n),s=sgn(a),A=BigInt(nodes[i]);
 const K=2n*H*H,F=evalP(a,b,r,H),z=m>=n?d*(2n*H-r):d*r;
 const L=4n*U*H*H,X=r*(L/H),fX=evalP(a,b,X,L);
 assert(fX*K===F*2n*L*L,"scale");
 // shifts in normalized phase, named probes; no clamping or extrapolation
 const shifts={local:F*2n,total:(F+A*K)*2n,halfZTable:(i<7||(i>=14&&i<21)?1n:-1n)*z*H,halfZOpposite:(i<7||(i>=14&&i<21)?-1n:1n)*z*H};
 const out={firstLiteralError:m<n?s*d*r*(K/H):0n,F,K,L,fX,results:{}};
 for(const [name,delta] of Object.entries(shifts)){
  const Y=X+delta;if(Y<0n||Y>L){out.results[name]={side:Y<0n?"below":"above"};continue;}
  const fY=evalP(a,b,Y,L),sec=2n*a*L+(a-b)*(L-X-Y);
  assert((Y-X)*sec===fY-fX,"exact secant");
  const rawSec=sec+(m<n?s*2n*d*L:0n); // positive-d literal without minus baseline in growing magnitude
  const tangent=2n*a*L+(a-b)*(L-2n*X);
  const difference=fY-fX;
  out.results[name]={difference,rawError:(Y-X)*rawSec-difference,tangentError:(Y-X)*tangent-difference,wrongMultiplierError:Y*sec-difference};
 }
 return out;
}
const mk=()=>({n:0,below:0,above:0,mae:0,max:0,rawMae:0,tangentMae:0,multiplierMae:0,changedDate:0});
const names=["local","total","halfZTable","halfZOpposite"];
const stats=Object.fromEntries(names.map(n=>[n,mk()])),events=Object.fromEntries(names.map(n=>[n,Array.from({length:4},mk)]));
let grid=0,firstLiteral={n:0,nonzero:0,mae:0,max:0};
function add(g,k,point,absTime=null,i=null){
 const v=point.results[k];if(v.side){g[v.side]++;return;}
 const den=2n*point.L*point.L,delta=ratio(abs(v.difference),den);
 g.n++;g.mae+=delta;g.max=Math.max(g.max,delta);g.rawMae+=ratio(abs(v.rawError),den);g.tangentMae+=ratio(abs(v.tangentError),den);g.multiplierMae+=ratio(abs(v.wrongMultiplierError),den);
 if(absTime!==null){let base=BigInt(nodes[i])*den+point.fX;let p=floor(absTime*den+80n*base,D*den),q=floor(absTime*den+80n*(base+v.difference),D*den);if(p!==q)g.changedDate++;}
}
for(const i of pairs)for(let r=0n;r<=U;r++){const p=evalPoint(i,r,U);grid++;let e=ratio(abs(p.firstLiteralError),p.K);firstLiteral.n++;if(e)firstLiteral.nonzero++;firstLiteral.mae+=e;firstLiteral.max=Math.max(firstLiteral.max,e);for(const k of names)add(stats[k],k,p)}
let A=N*S;A-=mod(A,M);let masks=[0,0,0,0];for(let j=0;j<6440;j++){let t=80n*A+BigInt(j)*20n*M,phase=mod(t,T),i=Number(phase/D);if(!pairs.includes(i))continue;masks[j%4]++;let p=evalPoint(i,phase%D,D);for(const k of names)add(events[k][j%4],k,p,t,i);}
function finish(g){for(const k of ["mae","rawMae","tangentMae","multiplierMae"])g[k]/=g.n;}
for(const g of Object.values(stats))finish(g);for(const ar of Object.values(events))for(const g of ar)finish(g);firstLiteral.mae/=firstLiteral.n;
return{grid,firstLiteral,stats,masks,events};
};
console.log(JSON.stringify(run(),null,2));
