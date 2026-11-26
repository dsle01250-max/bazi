// P481L8F2aj: node this.js frozen-F2x.js. V8 core executed twice; CLI NOT_RUN.
function fine(ctx){
 const {A,DAY,S,P,Y,start,end,mt,solar,lerp,mod}=ctx;
 const U=8400,H=Number(A)/Number(DAY),nodes=mt.map(([t,v])=>[Number(t)/Number(DAY),Number(v)/Number(S)]);
 const seg=nodes.slice(0,-1).map(([t,v],i)=>({t,v,w:nodes[i+1][0]-t,d:nodes[i+1][1]-v}));
 const regular=s=>Math.abs(s.w-1)<1e-10;
 let literal=[],quadCount=0;
 for(let i=0;i<seg.length;i++){
  let s=seg[i],p=seg[(i+seg.length-1)%seg.length],n=seg[(i+1)%seg.length];
  s.c=0;
  if(regular(s)&&regular(n)&&s.d*n.d>0&&Math.abs(s.d)>=Math.abs(n.d)){s.c=(s.d-n.d)/2;quadCount++;}
  else if(regular(s)&&regular(p)&&s.d*p.d>0&&Math.abs(s.d)>Math.abs(p.d)){s.c=(p.d-s.d)/2;quadCount++;}
  if(regular(s)&&regular(n)&&s.d*n.d>0){let a=Math.abs(s.d),b=Math.abs(n.d),r=(a+b)/2,d=Math.abs(a-b),end=r+d/2;literal.push({i,a,b,endResidual:Math.sign(s.d)*(end-a)});}
 }
 const wrap=t=>((t%H)+H)%H;
 function at(t){let x=wrap(t),i=seg.findIndex(s=>x<s.t+s.w-1e-12);if(i<0)i=seg.length-1;let s=seg[i],f=Math.max(0,Math.min(1,(x-s.t)/s.w));return {i,v:s.v+s.d*f+s.c*f*(1-f),local:s.d*f+s.c*f*(1-f)};}
 const modes=["quadratic","halfLocal","halfLocalReverse","halfWhole","halfWholeReverse"];
 const g=Object.fromEntries(modes.map(m=>[m,Array.from({length:4},()=>({n:0,sum:0,abs:0,max:0,day:0,cross:0,sq:0,dot:0,refSq:0}))]));
 let max=null;
 for(let k=start;k<=end;k++)for(let q=0;q<(k===end?1:4);q++){
  let t=k*P+BigInt(q)*P/4n,x=Number(mod(t,A))/Number(DAY),lin=Number(lerp(mt,mod(t,A)))/Number(S),sm=Number(lerp(solar,mod(t,Y)))/Number(S),b=at(x);
  let shifts=[0,b.local/(2*U),-b.local/(2*U),b.v/(2*U),-b.v/(2*U)];
  let ref=q%2?2.548*Math.sin(2*Math.PI*x/H)/(360/(Number(P)/Number(DAY)))*1440:0;
  for(let i=0;i<modes.length;i++){let s=g[modes[i]][q],p=at(x+shifts[i]),d=(p.v-lin)*1440/U,f=Number(mod(t,DAY))/Number(DAY);s.n++;s.sum+=d;s.abs+=Math.abs(d);s.max=Math.max(s.max,Math.abs(d));s.sq+=d*d;s.dot+=d*ref;s.refSq+=ref*ref;s.day+=+(Math.floor(f+(sm+lin)/U)!==Math.floor(f+(sm+p.v)/U));s.cross+=+(b.i!==p.i);if(!max||Math.abs(d)>Math.abs(max.d))max={k:String(k),q,mode:modes[i],d,x,lin,corrected:p.v};}
 }
 for(let gs of Object.values(g))for(let s of gs){s.mae=s.abs/s.n;s.bias=s.sum/s.n;s.cosine=s.refSq?s.dot/Math.sqrt(s.refSq*s.sq):null;}
 return {H,quadCount,segments:seg.length,ordinarySegments:seg.filter(regular).length,literalChecks:literal.length,literalNonzero:literal.filter(s=>s.endResidual!==0).length,literalMax:Math.max(...literal.map(s=>Math.abs(s.endResidual))),maxShape:Math.max(...seg.map(s=>Math.abs(s.c)/4)),literal,seg,groups:g,max,seven:{phaseFraction:H/4-6,printed:7465/8400,deltaSec:(H/4-6-7465/8400)*86400,halfFraction:H/2-13,halfPrinted:6529/8400,halfDeltaSec:(H/2-13-6529/8400)*86400}};
}
function audit(source){let src=source.replace("return result;\n}",`result.fine=(${fine.toString()})({A,DAY,S,P,Y,start,end,mt,solar,lerp,mod});return result;\n}`).replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);/,"return run();");let r=new Function(src)().fine;if(r.groups.quadratic[0].n!==879||r.literalNonzero!==10||Math.abs(r.max.d)>14.85)throw Error("regression");return r;}
const fs=require('fs');console.log(JSON.stringify(audit(fs.readFileSync(process.argv[2],'utf8')),null,2));
