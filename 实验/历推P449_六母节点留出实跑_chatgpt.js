function run(data){
const rows=data.trim().split("\n").slice(1).map(l=>{let [x,g,b,k]=l.split(",").map(Number);return {x,g,b,k}});
const modes=["linear","quadraticLeft","quadraticRight","quadraticMean","C1endZero","C1startSecant","cubicEndZero","cosinePhysical"];
function stats(a){return {n:a.length,mae:a.reduce((s,v)=>s+Math.abs(v),0)/a.length,rmse:Math.sqrt(a.reduce((s,v)=>s+v*v,0)/a.length),max:a.reduce((s,v)=>Math.max(s,Math.abs(v)),0),withinHalf:a.filter(v=>Math.abs(v)<=.5+1e-9).length,exact:a.filter(v=>Math.abs(v)<1e-9).length}}
function lag(points,x){return points.reduce((s,[a,b],i)=>s+b*points.reduce((p,[q],j)=>j===i?p:p*(x-q)/(a-q),1),0)}
function make(a){
let y=a.map(v=>v[1]),d=y.slice(1).map((v,i)=>v-y[i]),n=y.length,back=Array(n).fill(0),front=Array(n).fill(0),cubic=Array(n).fill(0);front[0]=d[0];for(let i=n-2;i>=0;i--)back[i]=2*d[i]-back[i+1];for(let i=0;i<n-1;i++)front[i+1]=2*d[i]-front[i];
cubic[0]=(3*d[0]-d[1])/2;for(let i=1;i<n-1;i++)cubic[i]=(d[i-1]+d[i])/2;
const p=(x,mode)=>{let j=Math.max(0,Math.min(n-2,Math.floor((x-30)/30))),t=(x-a[j][0])/30,l=y[j],r=y[j+1],s=d[j];let left=lag(a.slice(Math.max(0,j-1),Math.max(0,j-1)+3),x),right=lag(a.slice(Math.min(n-3,j),Math.min(n-3,j)+3),x);
if(mode==="linear")return l+t*s;
if(mode==="quadraticLeft")return left;
if(mode==="quadraticRight")return right;
if(mode==="quadraticMean")return (left+right)/2;
if(mode==="C1endZero")return l+back[j]*t+(s-back[j])*t*t;
if(mode==="C1startSecant")return l+front[j]*t+(s-front[j])*t*t;
if(mode==="cubicEndZero")return (2*t**3-3*t*t+1)*l+(t**3-2*t*t+t)*cubic[j]+(-2*t**3+3*t*t)*r+(t**3-t*t)*cubic[j+1];
if(mode==="cosinePhysical"){let u=v=>Math.cos(v*Math.PI/180);return l+s*(u(x)-u(a[j][0]))/(u(a[j+1][0])-u(a[j][0]));}
throw Error("mode")};return {p,back,front,cubic,second:back.slice(0,-1).map((v,i)=>2*(d[i]-v)/25)};
}
const hold=rows.filter(x=>x.x>=30&&x.x%30!==0),out=rows.filter(x=>x.x<30);
const anchorSets=[["K",x=>x.k],["B_print",x=>x.b],["B_90_variant",x=>x.b+(x.x===90?3:0)]];
const all=anchorSets.map(([name,get])=>{let a=rows.filter(x=>x.x%30===0).map(x=>[x.x,get(x)]),m=make(a);let result=modes.map(mode=>({mode,inside:stats(hold.map(x=>m.p(x.x,mode)-x.k)),outside:stats(out.map(x=>m.p(x.x,mode)-x.k)),roundedInside:stats(hold.map(x=>Math.round(m.p(x.x,mode))-x.k))}));let pred0=x=>a[0][1]-m.back[0]/2*(1-(x/30)**2);return {name,a,slopes:m.back,second:m.second,results:result,zeroSlope0:stats(out.map(x=>pred0(x.x)-x.k)),zeroSlope0value:pred0(0),predictions:rows.map(x=>({x:x.x,k:x.k,...Object.fromEntries(modes.map(mode=>[mode,m.p(x.x,mode)])),zeroSlope0:x.x<30?pred0(x.x):null}))}});
const own12=rows.filter(x=>x.x%12===6&&x.x>6&&x.x<180);let b12=stats(own12.map(x=>x.b-(rows[x.x/6-2].b+rows[x.x/6].b)/2));
let common12=own12.filter(x=>x.x>=30&&x.x%30!==0);let k12=stats(common12.map(x=>x.k-(rows[x.x/6-2].k+rows[x.x/6].k)/2));
const handbook=[{x:90,handy:163*60+25},{x:180,handy:169*60+14}].map(o=>({...o,...rows.find(x=>x.x===o.x)}));
let bump=10/((.5)**2*(1-.5)**2),maxBump=bump*.5**2*.5**2;
let anchorResidual=Math.max(...all.flatMap(a=>a.a.flatMap(([x,y])=>modes.map(mode=>Math.abs(a.predictions.find(r=>r.x===x)[mode]-y)))));
if(hold.length!==20||out.length!==4||anchorResidual>1e-8||Math.abs(maxBump-10)>1e-8)throw Error("regression");
return {insideN:hold.length,outsideN:out.length,all,b12,k12,handbook,anchorResidual,c1Counterexample:{coefficient:bump,midpointArcmin:maxBump,endpointDerivative:0}}
}
const data="argument_deg,Almagest_arcmin,Battani_arcmin,Kushyar_arcmin,B_minus_G,K_minus_G,K_minus_B\n6,9449,9453,9455,4,6,2\n12,9454,9457,9462,3,8,5\n18,9461,9467,9471,6,10,4\n24,9470,9477,9482,7,12,5\n30,9482,9495,9495,13,13,0\n36,9498,9513,9512,15,14,-1\n42,9514,9537,9533,23,19,-4\n48,9535,9561,9559,26,24,-2\n54,9557,9591,9588,34,31,-3\n60,9582,9621,9621,39,39,0\n66,9610,9656,9656,46,46,0\n72,9639,9691,9692,52,53,1\n78,9670,9729,9728,59,58,-1\n84,9704,9767,9766,63,62,-1\n90,9738,9802,9805,64,67,3\n96,9774,9837,9842,63,68,5\n102,9811,9871,9877,60,66,6\n108,9849,9905,9911,56,62,6\n114,9887,9939,9942,52,55,3\n120,9925,9971,9971,46,46,0\n126,9963,10001,9999,38,36,-2\n132,9997,10031,10026,34,29,-5\n138,10028,10057,10052,29,24,-5\n144,10059,10081,10077,22,18,-4\n150,10084,10101,10101,17,17,0\n156,10108,10121,10120,13,12,-1\n162,10126,10133,10134,7,8,1\n168,10139,10145,10145,6,6,0\n174,10148,10150,10152,2,4,2\n180,10149,10154,10155,5,6,1\n";
const a=run(data),b=run(data);if(JSON.stringify(a)!==JSON.stringify(b))throw Error('repeat');console.log(JSON.stringify(a,null,2));
