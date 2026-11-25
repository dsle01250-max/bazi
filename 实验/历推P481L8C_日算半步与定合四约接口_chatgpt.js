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

const M=make("exact",2);
let algebra=0,partial=0,dayIndex=acc(),fractionPiece=acc(),oldDoubledShared=acc(),oldDoubledSlopeOnly=acc(),four={boundary:acc(),lastFullMean:acc(),lastPartialMean:acc()};
for(let i=0;i<24;i++){
 let j=i%6===5?i-1:i,hp=add(H[j],H[j+1]),m=div(add(E[j],E[j+1]),hp),d=sub(div(E[j],H[j]),div(E[j+1],H[j+1]));
 let oldSlope=div(mul(R(-1),mul(R(2),d)),hp);
 if(!eq(oldSlope,M.s[i]))throw Error("slope");
 let oldStart=add(m,mul(R(2),d));if(i%6===5)oldStart=add(oldStart,mul(oldSlope,H[j]));
 rec(oldDoubledShared,sub(integral(oldStart,oldSlope,zero,H[i]),E[i]));
 rec(oldDoubledSlopeOnly,sub(integral(M.v[i],oldSlope,zero,H[i]),E[i]));
 for(let n=0n;n<=15n;n++)for(let f=0n;f<120n;f++){
  let t=add(R(n),rat(f,120n));if(num(t)>num(H[i]))continue;
  let first=add(M.v[i],mul(M.s[i],half));
  let formula=mul(t,add(first,mul(M.s[i],mul(sub(t,one),half))));
  let exact=integral(M.v[i],M.s[i],zero,t);
  if(!eq(formula,exact))throw Error("算外 identity");
  let wrong=mul(t,add(first,mul(M.s[i],mul(t,half))));
  rec(dayIndex,sub(wrong,exact));algebra++;
  let w=rat(f,120n),fixed=add(integral(M.v[i],M.s[i],zero,R(n)),mul(w,add(first,mul(M.s[i],R(n)))));
  if(!eq(sub(fixed,exact),mul(M.s[i],mul(mul(w,sub(one,w)),half))))throw Error("fraction");
  rec(fractionPiece,sub(fixed,exact));partial++;
 }
 if(i%6===5){
  let prev=i-1,n=floor(H[prev]),v=M.v[prev],s=M.s[prev],last=add(v,mul(s,H[prev]));
  let full=add(v,mul(s,sub(R(n),half))),pm=add(v,mul(s,mul(add(R(n),H[prev]),half)));
  for(let [k,a] of [["boundary",last],["lastFullMean",full],["lastPartialMean",pm]])rec(four[k],sub(integral(a,s,zero,H[i]),E[i]));
 }
}
const source=require('fs').readFileSync(process.argv[2],'utf8');
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)();if(z.counts.truth!==186||z.cases.length!==1492||z.branches.length!==192)throw Error("freeze");
const C=rat(4441519n,12160n),P=rat(147n,12160n),K=add(rat(S,24n),rat(539n,3840n)),winter0=rat(109n*115331n-5n*12160n,120n*12160n);
const frac0=rat(N*S%U,U);
function winter(y){return sub(winter0,mul(rat(109n,120n),mul(P,R(y))));}
function solar(t){
 let yr=Math.floor((num(t)-num(frac0))/num(Y)),x=sub(sub(t,frac0),mul(R(yr),Y));while(num(x)<0){yr--;x=add(x,Y);}while(num(x)>=num(Y)){yr++;x=sub(x,Y);}
 let i=0;while(i<23&&num(x)>=num(knots[i+1]))i++;
 let phase=sub(add(add(frac0,mul(R(yr),Y)),knots[i]),R(floor(add(add(frac0,mul(R(yr),Y)),knots[i]))));
 let term=add(add(frac0,mul(R(yr),Y)),knots[i]),day=floor(t),d=day-floor(term);
 let rate=k=>round100(add(M.v[i],mul(M.s[i],sub(add(R(k),half),phase))));
 let G=add(mul(winter(yr),R(U)),mul(R(i),K)),mid=sub(G,mul(phase,add(R(U),rate(0n))));
 for(let k=0n;k<d;k++)mid=add(mid,add(R(U),rate(k)));
 return {mid,rate:rate(d),f:sub(t,R(day))};
}
const q4=x=>div(x,R(4)),trunc=x=>R(x[0]/x[1]),floorR=x=>R(floor(x)),nearest=x=>{let a=abs(x[0]),b=x[1];return R((x[0]<0n?-1n:1n)*((2n*a+b)/(2n*b)));};
const widths=[94,30,45,40,71,69,39,70,51,59,44,65,4,37,120,11,57,27,75,77,75,52,38,63,20,19,68,41].map((x,i)=>x/4+(i===3?79/12160:0)),bounds=[0];for(let w of widths)bounds.push(bounds.at(-1)+w);
function label(x){x=num(div(x,R(760)));x=((x%num(C))+num(C))%num(C);let j=0;while(j<27&&x>=bounds[j+1])j++;return j;}
const keys=["exact","lateFloor","earlyFloor","earlyNearest","mixedUnits","timeQuantOnly"];
const by={},ids=[...new Set(z.cases.map(x=>x.i))],anchors={};let interfaceChecks=0;
for(let i of ids){
 const t=rat(BigInt(Math.round(z.seq[i].t*3040)),3040n),a=solar(t),p=mul(a.f,R(U)),r=q4(p),m=q4(a.mid),e=q4(a.rate);
 // Exact 4-conversion in time, rate, and midnight position. Input source is candidate, not actual ancient observation.
 const ref=add(m,add(r,div(mul(r,e),R(760))));
 const sun=add(a.mid,mul(a.f,add(R(U),a.rate)));if(!eq(ref,q4(sun)))throw Error("4 commutes");interfaceChecks++;
 const rF=floorR(r),mF=floorR(m),eF=trunc(e),rN=nearest(r),mN=nearest(m),eN=nearest(e);
 const earlyFloor=add(mF,add(rF,trunc(div(mul(rF,eF),R(760)))));
 const earlyNearest=add(mN,add(rN,nearest(div(mul(rN,eN),R(760)))));
 const vals={exact:ref,lateFloor:floorR(ref),earlyFloor,earlyNearest,mixedUnits:add(m,add(r,div(mul(r,a.rate),R(760)))),timeQuantOnly:add(m,add(rF,div(mul(rF,e),R(760))))};
 anchors[i]=vals;
 let lo=z.cases.find(x=>x.i===i).lo;if(!by[lo])by[lo]=Object.fromEntries(keys.map(k=>[k,{...acc(),changed:0}]));
 for(let k of keys){rec(by[lo][k],sub(vals[k],ref));by[lo][k].changed+=+(label(vals[k])!==label(ref));}
}
for(let g of Object.values(by))for(let k of keys)finish(g[k]);
function count(rows){
 const g=Object.fromEntries(keys.map(k=>[k,{start:0,end:0,cross:0,n:0}]));
 const cross=x=>Math.floor((num(div(x,R(760)))-bounds[4])/num(C));
 for(let i=0;i<z.cases.length;i++){
  const a=anchors[z.cases[i].i],v=rows[i].V;
  for(let k of keys){let x=a[k],y=a.exact,changed=false;g[k].n++;g[k].start+=+(label(x)!==label(y));
   for(let d of v){let xx=add(x,R(d)),yy=add(y,R(d));g[k].end+=+(label(xx)!==label(yy));changed||=cross(xx)-cross(x)!==cross(yy)-cross(y);x=xx;y=yy;}g[k].cross+=+changed;}
 }
 return g;
}
const stats=[z.baseRows,...z.allRows].map(count),range={};for(let k of keys){range[k]={};for(let f of ["start","end","cross","n"]){let ar=stats.slice(1).map(g=>g[k][f]);range[k][f]=[Math.min(...ar),Math.max(...ar)];}}
const report={algebra,partial,dayIndex:finish(dayIndex),fractionPiece:finish(fractionPiece),oldDoubledShared:finish(oldDoubledShared),oldDoubledSlopeOnly:finish(oldDoubledSlopeOnly),four:Object.fromEntries(Object.entries(four).map(([k,a])=>[k,finish(a)])),interfaceChecks,by,base:stats[0],range,stats,counts:z.counts};

console.log(JSON.stringify(report,null,2));
