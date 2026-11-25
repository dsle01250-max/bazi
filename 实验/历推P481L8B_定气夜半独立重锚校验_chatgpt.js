// Standalone; duplicates exact arithmetic from sibling to isolate L147 anchor check.
// P481L8B: exact solar rate candidates. All angular surplus values in tongfa divisions.
const U=3040n,S=1110343n,N=96961740n,A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0].map(BigInt);
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t;}return a;}
function rat(a,b=1n){if(b===0n)throw Error("den");if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return [a/g,b/g];}
const add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),neg=x=>[-x[0],x[1]],sub=(x,y)=>add(x,neg(y)),mul=(x,y)=>rat(x[0]*y[0],x[1]*y[1]),div=(x,y)=>rat(x[0]*y[1],x[1]*y[0]),eq=(x,y)=>x[0]*y[1]===y[0]*x[1],num=x=>Number(x[0])/Number(x[1]),floor=x=>x[0]/x[1]-(x[0]%x[1]<0n?1n:0n),min=(x,y)=>x[0]*y[1]<=y[0]*x[1]?x:y,max=(x,y)=>x[0]*y[1]>=y[0]*x[1]?x:y;
const R=x=>rat(BigInt(x)),half=rat(1n,2n),zero=R(0),one=R(1);
function round100(x){let a=abs(x[0])*100n,b=x[1];return rat((x[0]<0n?-1n:1n)*((2n*a+b)/(2n*b)),100n);}
const Y=rat(S,U),E=A.slice(0,24).map((x,i)=>R(x-A[i+1])),H=E.map(e=>div(sub(rat(S,24n),e),R(U)));
let knots=[zero];for(let h of H)knots.push(add(knots.at(-1),h));
if(!eq(knots.at(-1),Y))throw Error("year time");
function make(chen,scale){
 const h=H.map(x=>chen==="exact"?x:rat(floor(mul(x,R(120))),120n));
 const r=E.map((e,i)=>div(e,h[i])),v=[],s=[];
 for(let i=0;i<24;i++){
  let j=i%6===5?i-1:i,hp=add(h[j],h[j+1]),m=div(add(E[j],E[j+1]),hp),d=sub(r[j],r[j+1]);
  let slope=div(mul(R(-scale),d),hp),start=add(m,d);
  v[i]=i%6===5?add(start,mul(slope,h[j])):start;s[i]=slope;
 }
 return {v,s,h};
}
function integral(v,s,a,b){return mul(sub(b,a),add(v,mul(s,mul(add(a,b),half))));}
const modes=["exactIntegral","midpointTerm","midpointTerm100","midpointCivil","midpointCivil100","civilIndex100","civilIndexParam100"];
function sumTerm(model,i,phase,mode){
 const {v,s}=model,H0=H[i];
 if(mode==="exactIntegral")return integral(v[i],s[i],zero,H0);
 let civil=mode.startsWith("midpointCivil")||mode.startsWith("civilIndex"),p=zero,total=zero;
 while(!eq(p,H0)){
  const left=civil?add(phase,p):p,day=floor(left),end=min(H0,sub(R(day+1n),civil?phase:zero));
  if(eq(p,end))throw Error("empty");
  let t=mode.startsWith("civilIndex")?add(R(day),half):sub(add(R(day),half),civil?phase:zero);
  let value=mode==="civilIndexParam100"?add(round100(add(v[i],mul(s[i],half))),mul(round100(s[i]),R(day))):add(v[i],mul(s[i],t));
  if(mode.endsWith("100")&&mode!=="civilIndexParam100")value=round100(value);
  total=add(total,mul(sub(end,p),value));p=end;
 }
 return total;
}
function acc(){return {n:0,zero:0,mae:0,max:0,bias:0};}
function rec(g,x){let n=num(x);g.n++;g.zero+=+(x[0]===0n);g.mae+=Math.abs(n);g.max=Math.max(g.max,Math.abs(n));g.bias+=n;}
function finish(g){g.mae/=g.n;g.bias/=g.n;return g;}
// L147 candidate: independent term anchor back-projection and civil-day arithmetic progression.
const eps=rat(539n,3840n),K=add(rat(S,24n),eps);
const result=[];
for(let chen of ["exact","tenthTrunc"])for(let scale of [2,1]){
 const M=make(chen,scale),stats={};
 for(let kind of ["civilIndex100","civilIndexParam100","midpointCivil100"]){
  let g={termJump:acc(),midnightJump:acc(),annualDrift:acc(),resetMax:acc(),directChecks:0};
  for(let y=-3;y<=123;y++){
   const f=rat(((N+BigInt(y))*S)%U,U);let drift=zero,worst=zero;
   for(let i=0;i<24;i++){
    const t=add(f,knots[i]),p=sub(t,R(floor(t))),t2=add(f,knots[i+1]),p2=sub(t2,R(floor(t2))),n=floor(t2)-floor(t),next=(i+1)%24;
    const rate=(j,k,phase)=>{if(kind==="civilIndexParam100")return add(round100(add(M.v[j],mul(M.s[j],half))),mul(round100(M.s[j]),R(k)));let off=kind==="midpointCivil100"?phase:zero;return round100(add(M.v[j],mul(M.s[j],sub(add(R(k),half),off))));};
    // At current midnight, term anchor minus phase*(1+daily surplus/U), in tong divisions.
    const dayArc=(j,k,phase)=>add(R(U),rate(j,k,phase));
    let prev=neg(mul(p,dayArc(i,0n,p)));
    for(let k=0n;k<n;k++)prev=add(prev,dayArc(i,k,p));
    const termEnd=add(prev,mul(p2,dayArc(i,n,p)));
    const expected=add(mul(H[i],R(U)),sumTerm(M,i,p,kind));
    if(!eq(termEnd,expected))throw Error("L147 equivalent");
    g.directChecks++;
    const nextMid=sub(K,mul(p2,dayArc(next,0n,p2)));
    const midJump=sub(prev,nextMid),termJump=sub(termEnd,K);
    rec(g.midnightJump,midJump);rec(g.termJump,termJump);
    drift=add(drift,termJump);
    if(abs(midJump[0])*worst[1]>abs(worst[0])*midJump[1])worst=rat(abs(midJump[0]),midJump[1]);
   }
   rec(g.annualDrift,drift);rec(g.resetMax,worst);
  }
  for(let k of ["termJump","midnightJump","annualDrift","resetMax"])finish(g[k]);
  stats[kind]=g;
 }
 result.push({chen,scale,stats});
}
const extraReport={years:127,termAnchorStep:num(K),annualCorrection:num(mul(eps,R(24))),result};

console.log(JSON.stringify(extraReport,null,2));
