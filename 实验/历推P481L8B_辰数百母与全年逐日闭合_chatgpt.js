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
const results=[];
for(let chen of ["exact","tenthTrunc"])for(let scale of [2,1]){
 const model=make(chen,scale);
 const nominal=E.map((e,i)=>{let a=sub(sumTerm(model,i,zero,"exactIntegral"),e);return {i,res:num(a),fraction:a.map(String),rate:num(model.v[i]),delta:num(model.s[i])};});
 if(chen==="exact"&&scale===2&&nominal.some(x=>x.res!==0))throw Error("P412");
 let stats=Object.fromEntries(modes.map(k=>[k,{term:acc(),year:acc(),prefix:acc(),reanchor:acc(),four:acc(),annualClosure:acc(),sample:null}]));
 for(let y=-3;y<=123;y++){
  const f=rat(((N+BigInt(y))*S)%U,U);
  for(let mode of modes){
   let carry=zero;
   for(let i=0;i<24;i++){
    let t=add(f,knots[i]),phase=sub(t,R(floor(t)));
    let e=sub(sumTerm(model,i,phase,mode),E[i]);carry=add(carry,e);
    rec(stats[mode].term,e);rec(stats[mode].prefix,carry);
    if(i%6===5)rec(stats[mode].four,e);
    // term reanchor: just before next anchor error = per-term error, then reset to zero.
    rec(stats[mode].reanchor,e);
   }
   rec(stats[mode].year,carry);
   // The rate table integrates Y + residual/U; next winter geometry needs Y + 11P/120.
   // 11P/120 * 3040 = 3.36875 tong divisions (annual).
   rec(stats[mode].annualClosure,sub(carry,rat(539n,160n)));
   if(y===0)stats[mode].sample={surplus:num(carry),annualResidual:num(sub(carry,rat(539n,160n)))};
  }
 }
 for(let m of modes)for(let k of ["term","year","prefix","reanchor","four","annualClosure"])finish(stats[m][k]);
 results.push({chen,scale,nominal,stats});
}
const report={years:127,terms:3048,modes,chenTenth:H.map(x=>num(mul(x,R(12)))),results};

console.log(JSON.stringify(report,null,2));
