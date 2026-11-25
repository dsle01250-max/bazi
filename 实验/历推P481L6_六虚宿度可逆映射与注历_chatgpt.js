// P481L6 exact tagged mansion conversion; conditional solar anchor, not calibrated ancient absolute longitude.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,sun,C,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches,sun,C}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492||branches.length!==192)throw Error("freeze");
const names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split(" ");
const eq=[26,8,12,10,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17,12,9,15,5,5,18,11];
const ec4=[94,30,45,40,71,69,39,70,51,59,44,65,4,37,120,11,57,27,75,77,75,52,38,63,20,19,68,41];
// One integer unit = 1/12160 ancient degree = 1/16 chen division = 1/4 tong division.
const U=12160n,delta=79n,eqdelta=3119n,P=4441519n;
const ra=eq.map((v,i)=>BigInt(v)*U+(i===3?eqdelta:0n));
const nominal=ec4.map(v=>BigInt(v)*U/4n),actual=nominal.map((v,i)=>v+(i===3?delta:0n));
function sum(a){return a.reduce((x,y)=>x+y,0n);}
if(sum(ra)!==P||sum(actual)!==P||sum(nominal)!==P-delta)throw Error("closure");
const prefix=a=>{let b=[0n];for(let x of a)b.push(b.at(-1)+x);return b;};
const bounds=prefix(actual),base=prefix(nominal),B=bounds[4],nomP=P-delta;
function floor(a,b){let q=a/b;return a%b<0n?q-1n:q;}
const mod=(x,y)=>x-floor(x,y)*y,abs=x=>x<0n?-x:x;
function encode(x){let k=floor(x,P),y=mod(x,P),j=0;while(y>=bounds[j+1])j++;return [k,j,y-bounds[j]];}
function decode(t){let [k,j,r]=t;if(j<0||j>=28||r<0n||r>=actual[j])throw Error("label");return k*P+bounds[j]+r;}
function nCross(x){return floor(x-B,P)+1n;}
function flat(x){let [k,j,r]=encode(x);return k*nomP+base[j]+r;}
function walk(x,d){const y=x+d,n=nCross(y)-nCross(x);if(flat(y)-flat(x)!==d-delta*n)throw Error("walk");return n;}
let exact=0,reverse=0,loops=0,flatCollision=0,boundaryTest=0;
for(let j=0;j<28;j++)for(let k of [-2n,-1n,0n,1n,2n])for(let eps of [-80n,-79n,-1n,0n,1n,78n,79n,80n]){
 const x=k*P+bounds[j]+eps;
 if(decode(encode(x))!==x)throw Error("roundtrip");boundaryTest++;
 for(let d of [-3n*P-1n,-P,-U,-80n,-79n,-1n,0n,1n,79n,80n,U,P,3n*P+1n]){
  let n=walk(x,d),r=walk(x+d,-d);if(n+r!==0n||decode(encode(x+d-d))!==x)throw Error("reverse");reverse++;
  if(d===P||d===-P){if(n!==(d/P)||encode(x)[1]!==encode(x+d)[1]||encode(x)[2]!==encode(x+d)[2])throw Error("loop");loops++;}
 }
}
for(let i=0n;i<P;i+=16n){if(decode(encode(i))!==i)throw Error("grid");exact++;}
for(let i=0n;i<delta;i++){let x=B-delta+i,y=B+i;if(flat(x)!==flat(y)||encode(x)[1]===encode(y)[1])throw Error("collision");flatCollision++;}
const a0=BigInt(Math.round(8.573381990*Number(U))); // P410 conditional winter solstice: Dou 8.573381990 zero-origin proxy
const anchors=seq.map(e=>a0+BigInt(Math.round((sun(e.t)-270)*Number(P)/360)));
function block(){return {n:0,stages:0,forward:0,backward:0,net:0,halfCross:0,halfNetZeroCross:0,roundtrip:0,omitCorrectionSum:0,omitCorrectionMax:0,halfOmitSum:0,halfOmitMax:0,absoluteOut10Sum:0,absoluteOut10Max:0,absoluteOut760Sum:0,absoluteOut760Max:0,outputLabelChanged10:0,outputLabelChanged760:0};}
for(let i=0;i<28;i++){const x=bounds[i],t=encode(x);if(t[1]!==i||t[2]!==0n)throw Error("halfopen");}
const stats=[];
for(let rows of [baseRows,...allRows]){
 let g=block();
 for(let i=0;i<cases.length;i++){
  let x=anchors[cases[i].i],x0=x,nf=0,nb=0;g.n++;
  for(let v of rows[i].V){
   const d=BigInt(v)*16n,y=x+d,n=walk(x,d);
   if(decode(encode(y))!==y||walk(y,-d)!==-n)throw Error("frozen reverse");
   g.stages++;g.roundtrip++;if(n>0n)nf+=Number(n);if(n<0n)nb-=Number(n);
   let err=Number(abs(n)*delta)/16;g.omitCorrectionSum+=err;g.omitCorrectionMax=Math.max(g.omitCorrectionMax,err);
   x=y;
  }
  g.forward+=nf;g.backward+=nb;g.net+=nf-nb;g.halfCross+=+(nf+nb>0);g.halfNetZeroCross+=+(nf+nb>0&&nf===nb);
  if(BigInt(nf-nb)!==nCross(x)-nCross(x0))throw Error("telescope");
  let e=Number(abs(BigInt(nf-nb))*delta)/16;g.halfOmitSum+=e;g.halfOmitMax=Math.max(g.halfOmitMax,e);
  // Local mansion output truncation (not uniform global coordinate rounding).
  const [k,j,r]=encode(x),r10=floor(r,160n)*160n,r760=floor(r,U)*U;
  const x10=decode([k,j,r10]),x760=decode([k,j,r760]);
  const d10=Number(x-x10)/16,d760=Number(x-x760)/16;
  g.absoluteOut10Sum+=d10;g.absoluteOut10Max=Math.max(g.absoluteOut10Max,d10);g.absoluteOut760Sum+=d760;g.absoluteOut760Max=Math.max(g.absoluteOut760Max,d760);
  // Compare wrong operation: quantize global origin before decoding.
  g.outputLabelChanged10+=+(encode(floor(x,160n)*160n)[1]!==j);
  g.outputLabelChanged760+=+(encode(floor(x,U)*U)[1]!==j);
 }
 g.stageOmitMAE=g.omitCorrectionSum/g.stages;g.halfOmitMAE=g.halfOmitSum/g.n;g.out10MAE=g.absoluteOut10Sum/g.n;g.out760MAE=g.absoluteOut760Sum/g.n;stats.push(g);
}
let range={};for(let k of Object.keys(stats[0])){let a=stats.slice(1).map(x=>x[k]);range[k]=[Math.min(...a),Math.max(...a)];}
return {counts:z.counts,constants:{eqNom:Number(sum(ra)-eqdelta)/Number(U),ecNom:Number(nomP)/Number(U),eqdelta:Number(eqdelta)/Number(U),delta:Number(delta)/Number(U),chen:Number(delta)/16,turn:Number(delta)/160,C:Number(P)/Number(U),widths:names.map((name,j)=>[name,Number(nominal[j])/Number(U),Number(actual[j])/Number(U)])},exact,boundaryTest,reverse,loops,flatCollision,anchor:Number(a0)/Number(U),base:stats[0],range,stats,labels:branches.map(b=>b.label)};
}

const fs=require('fs');console.log(JSON.stringify(audit(fs.readFileSync(process.argv[2],'utf8')),null,2));
