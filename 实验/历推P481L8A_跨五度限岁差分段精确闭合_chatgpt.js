// P481L8A exact conditional P410 mapping across five-degree limits.
// units: 1/48640 ancient degree (quarter period integral), H numerator /120.
const U=48640n,C=17766076n,P=588n,Y=C-P,S=1110343n,N0=96961740n,Q=C/4n,W=5n*U;
const abs=x=>x<0n?-x:x, min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function floor(a,b){let q=a/b;return a%b<0n?q-1n:q;}
const mod=(a,b)=>a-floor(a,b)*b;
function J(t){let j=0n;for(let i=0n;i<9n;i++)j+=min(W,max(0n,t-i*W))*(12n-i);return j;}
function diff(x){x=mod(x,C);let q=x/Q,t=x%Q;return (q%2n===0n?-1n:1n)*J(min(t,Q-t));}
function H(x){return 120n*x-diff(-x);}
function k(x){return 120n-(H(x+1n)-H(x));}
const breaks=new Set([0n,C]);
for(let i=0n;i<4n;i++)for(let j=0n;j<=9n;j++){
 for(let z of [i*Q+j*W,(i+1n)*Q-j*W])breaks.add(mod(-z,C));
}
const bs=[...breaks].sort((a,b)=>a<b?-1:a>b?1:0);
function integrate(a,b){ // a <= b, cut at actual slope changes; annual arc shorter than a degree
 let cuts=[a,b];
 for(let n=floor(a,C)-1n;n<=floor(b,C)+1n;n++)for(let x of bs){let t=n*C+x;if(t>a&&t<b)cuts.push(t);}
 cuts=[...new Set(cuts)].sort((x,y)=>x<y?-1:x>y?1:0);
 let sum=0n,parts=[];
 for(let i=1;i<cuts.length;i++){let l=cuts[i-1],r=cuts[i],coef=k(l);sum+=(r-l)*coef;parts.push([l,r,coef]);}
 return {sum,parts};
}
function check(x){
 let a=x-P,b=x,old=k(b-1n),next=k(a),rightOld=k(b),rightNew=k(a),w=integrate(a,b);
 let target=120n*C+H(a)-H(b)-120n*Y;
 if(target!==w.sum)throw Error("weighted closure");
 let changed=w.parts.some(t=>t[2]!==w.parts[0][2]);
 return {x,a,old,next,rightOld,rightNew,weighted:w.sum,oldErr:old*P-target,newErr:next*P-target,rightOldErr:rightOld*P-target,changed,parts:w.parts};
}
const deg=x=>Number(x)/Number(U),err=x=>Number(x)/Number(120n*U),sec=x=>err(x)*3040*24/24;
function row(r){return {oldRA:deg(mod(r.x,C)),newRA:deg(mod(r.a,C)),oldK:Number(r.old),newK:Number(r.next),rightOldK:Number(r.rightOld),parts:r.parts.map(([l,h,k])=>({width:deg(h-l),k:Number(k)})),exactNumerator:String(r.weighted),denominator:String(120n*U),oldErr:err(r.oldErr),newErr:err(r.newErr),rightOldErr:err(r.rightOldErr)};}
let synthetic=0,syntheticCross=0,maxOld=0n,maxNew=0n,endpoint=0,active=0,examples=[];
for(let b of bs){if(b===C)continue; if(k(b-1n)===k(b))continue;active++;
 for(let w=0n;w<=P;w++){
  let r=check(b+w);synthetic++;syntheticCross+=+r.changed;endpoint+=+(w===0n||w===P);maxOld=max(maxOld,abs(r.oldErr));maxNew=max(maxNew,abs(r.newErr));
  if(w===P/2n)examples.push({boundary:deg(b),...row(r)});
 }
}
function anchor(n,o){return mod((46n+BigInt(o))*U+n*16n*S,C);}
const bands=[];
for(let [label,n0,o] of [["new8",N0,8],["new9",N0,9],["old8",96661740n,8],["old9",96661740n,9]]){
 // ~one full drift circuit, arithmetic extension not historical applicability.
 let total=30215,changes=0,oldBad=0,newBad=0,rightOldBad=0,oldSum=0n,newSum=0n,oldMax=0n,newMax=0n,oldBias=0n,newBias=0n,events=[],local=[];
 for(let i=0;i<total;i++){
  let year=724+i,r=check(anchor(n0+BigInt(i),o));
  if(r.changed){changes++;events.push({year,...row(r)});}
  oldBad+=+(r.oldErr!==0n);newBad+=+(r.newErr!==0n);rightOldBad+=+(r.rightOldErr!==0n);
  oldSum+=abs(r.oldErr);newSum+=abs(r.newErr);oldBias+=r.oldErr;newBias+=r.newErr;
  oldMax=max(oldMax,abs(r.oldErr));newMax=max(newMax,abs(r.newErr));
 }
 // Actual arithmetic candidates within 1 CE..2000, independent from above extension.
 for(let year=1;year<=2000;year++){
  let r=check(anchor(n0+BigInt(year-724),o));if(r.changed)local.push({year,...row(r)});
 }
 bands.push({label,total,changes,oldBad,newBad,rightOldBad,oldMAE:err(oldSum)/total,newMAE:err(newSum)/total,oldCrossMAE:err(oldSum)/changes,newCrossMAE:err(newSum)/changes,oldMax:err(oldMax),newMax:err(newMax),oldBias:err(oldBias),newBias:err(newBias),events,local});
}
const report={units:String(U),period:String(C),annualShift:String(P),breakpoints:bs.map(deg),active,synthetic,syntheticCross,endpoint,maxOld:err(maxOld),maxNew:err(maxNew),examples,bands};

console.log(JSON.stringify(report,null,2));
