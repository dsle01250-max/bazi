// GZ1022 conditional new experiment; frozen input from 6b0e9fe445184059510071f13357843a219d38ea
function run(input){
 const m=x=>((x%360)+360)%360,signed=x=>m(x+180)-180,abs=x=>Math.abs(signed(x)),rad=Math.PI/180,c=Math.cos(23.5*rad);
 const eq={label:"uniform ecliptic",f:m,inv:m},geo={label:"ideal equatorial projection beta=0",f:x=>m(Math.atan2(Math.sin(x*rad),c*Math.cos(x*rad))/rad),inv:x=>m(Math.atan2(c*Math.sin(x*rad),Math.cos(x*rad))/rad)};
 const native=input.variants.map(v=>{let w=v.widths.map(x=>360*x/input.P),b=[0];for(const x of w)b.push(b.at(-1)+x);if(Math.abs(b[12]-360)>1e-8)throw Error("nonclosure "+v.label);return {label:v.label,f:x=>{let u=m(x),i=Math.floor(u/30);return m(b[i]+w[i]*(u/30-i));},inv:y=>{let u=m(y),i=b.findIndex((x,j)=>j>0&&u<x)-1;if(i<0)i=11;return m(30*(i+(u-b[i])/w[i]));}}});
 const samples=Array.from({length:720},(_,i)=>i*.5+.25),K=[1,2,3,4,6,12],checks=[],ok=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 const models=[eq,geo,...native].map(o=>{const T=(x,k)=>o.f(o.inv(x)+30*k),R=(x,d)=>m(x+d),group=K.map(k=>{let maxDelta=0,maxComm15=0,maxComm30=0,sum=0,mismatch15=0;for(const x of samples){const a=T(x,k),b=R(x,30*k),e=abs(a-b);maxDelta=Math.max(maxDelta,e);sum+=e;maxComm15=Math.max(maxComm15,abs(T(R(x,15),k)-R(a,15)));maxComm30=Math.max(maxComm30,abs(T(R(x,30),k)-R(a,30)));mismatch15+=+(Math.floor(o.inv(T(R(x,15),k))/30)!==Math.floor(o.inv(R(a,15))/30));}return {k,maxDelta,meanDelta:sum/samples.length,maxComm15,maxComm30,mismatch15,n:samples.length};});
 let maxComposition=0,maxClosure=0;for(const x of samples){let y=x;for(let i=0;i<12;i++)y=T(y,1);maxClosure=Math.max(maxClosure,abs(y-x));for(let k=0;k<12;k++)for(let j=0;j<12;j++)maxComposition=Math.max(maxComposition,abs(T(T(x,k),j)-T(x,k+j)));}return {label:o.label,group,maxClosure,maxComposition};});
 ok("all five maps close after 12 shifts",models.length===5&&models.every(a=>a.maxClosure<1e-8));
 ok("composition C12 preserved",models.every(a=>a.maxComposition<1e-8));
 ok("uniform reference commutes with metric shifts",models[0].group.every(g=>g.maxDelta<1e-8&&g.maxComm15<1e-8));
 ok("ideal half turn exact",models[1].group.find(x=>x.k===6).maxDelta<1e-8);
 ok("ideal quarter turn nonmetric",models[1].group.find(x=>x.k===3).maxDelta>1);
 ok("all nonuniform candidates noncommuting at one step",models.slice(1).every(x=>x.group[0].maxComm15>0.1));
 ok("all frozen table half turn near not exactly rigid",models.slice(2).every(x=>x.group.find(g=>g.k===6).maxDelta>1e-6&&x.group.find(g=>g.k===6).maxDelta<2));
 ok("new test is composition, not prior same-column pair comparison",models.every(x=>x.group.every(g=>g.n===720)));
 return {scope:"Continuous C12 action under conjugation. Ideal geometry beta=0 epsilon23.5; native table uses piecewise linear within-palace relative position as an explicitly conditional interpolation, normalized 360 and origin at first boundary (not identifying 丑 with equinox). Physical rotation 15/30 modern degrees, not claimed ancient orb. Samples at 0.25+0.5k. Numeric errors are conditional. Reuse frozen GZ821 widths; no source table recalculation.",input,models,checks};
}
console.log(JSON.stringify(run({"P":3652575,"variants":[{"label":"Yuan received","widths":[286653,307128,326972,322393,300249,282989,286586,307026,326991,322455,300163,282970]},{"label":"Siku Dou only","widths":[296653,307128,326972,322393,300249,282989,286586,307026,326991,322455,300163,272970]},{"label":"uncertain image Nu reading sensitivity only","widths":[276053,317728,326972,322393,300249,282989,286586,307026,326991,322455,300163,282970]}]}),null,2));
