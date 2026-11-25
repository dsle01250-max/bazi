// P481L7: annual ancient winter anchors and solar daily-rate candidates, no modern ephemeris.
// P410 piecewise yellow-red transform, frozen P479B1 conjunction times and stage arcs.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,sun,C,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches,sun,C}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492||branches.length!==192)throw Error("freeze");
const U=3040,S=1110343,N=96961740,Y=S/U,P=4441519n,B=12160n,mod=(x,y)=>((x%y)+y)%y,wrap=x=>mod(x+C/2,C)-C/2;
const names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split(" ");
const widths=[94,30,45,40,71,69,39,70,51,59,44,65,4,37,120,11,57,27,75,77,75,52,38,63,20,19,68,41].map((x,i)=>x/4+(i===3?79/12160:0));
let bounds=[0];for(let w of widths)bounds.push(bounds.at(-1)+w);
if(Math.abs(bounds.at(-1)-C)>1e-10)throw Error("width");
function locate(x){x=mod(x,C);let j=0;while(j<27&&x>=bounds[j+1])j++;return {j,name:names[j],r:x-bounds[j],distance:Math.min(x-bounds[j],bounds[j+1]-x)};}
function winterRA(n,o=8){let r=(BigInt(n)*BigInt(S)*4n)%P;return Number((BigInt(46+o)*B+r)%P)/Number(B);}
function J(x){let z=0;for(let i=0;i<9;i++)z+=Math.min(5,Math.max(0,x-5*i))*(12-i)/120;return z;}
function diff(x){x=mod(x,C);let q=Math.floor(x/(C/4)),t=x-q*C/4;return (q%2===0?-1:1)*J(Math.min(t,C/4-t,45));}
function winter(n,o=8){let w=winterRA(n,o);return mod(w-diff(-w),C);}
const base=winter(N),frac=Number((BigInt(N)*BigInt(S))%BigInt(U))/U;
if(Math.abs(base-8.573381990)>1e-8)throw Error("P410 base "+base);
const A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0];
const H=A.slice(0,24).map((a,i)=>Y/24+(A[i+1]-a)/U),E=A.slice(0,24).map((a,i)=>(a-A[i+1])/U),r=E.map((a,i)=>a/H[i]),v=[],s=[];
const knots=[0];for(let h of H)knots.push(knots.at(-1)+h);
for(let i=0;i<24;i++){
 let j=i%6===5?i-1:i,m=(E[j]+E[j+1])/(H[j]+H[j+1]),d=r[j]-r[j+1];
 s[i]=-2*d/(H[j]+H[j+1]);v[i]=i%6===5?m+d+s[i]*H[j]:m+d;
 if(Math.abs(v[i]*H[i]+s[i]*H[i]*H[i]/2-E[i])>1e-12)throw Error("rate closure");
}
// Native daily unit: one ancient degree/day plus signed daily surplus/deficit.
// Fixed annual nodes j*Y/24, quadratic surplus from P412 continuous reconstruction.
function info(t){let k=Math.floor((t-frac)/Y),x=t-frac-k*Y;if(x<0){k--;x+=Y;}if(x>=Y){k++;x-=Y;}let i=0;while(i<23&&x>=knots[i+1])i++;return {k,x,i,u:x-knots[i]};}
function solar(t,kind){
 const {k,x,i,u}=info(t),w=winter(N+k);
 const linear=x-(A[i]+(A[i+1]-A[i])*u/H[i])/U;
 const quad=i*Y/24+u+v[i]*u+s[i]*u*u/2;
 if(kind==="fixed")return base+mod(sun(t)-270,360)*C/360;
 if(kind==="dynamicC")return w+linear*C/Y;
 if(kind==="dynamicY")return w+linear;
 if(kind==="quadY")return w+quad;
 // Diagnostic annual endpoint closure: distribute difference uniformly, NOT literal L146.
 const shift=wrap(winter(N+k+1)-w)+C-Y;
 return w+quad+shift*quad/Y;
}
const kinds=["fixed","dynamicC","dynamicY","quadY","quadClosed","daily100","dailyLiteral"];
function midnight(t,kind){
 // On absolute ancient day grid. For midnight on either side of annual boundary,
 // unwrap relative to preceding value. 'daily100' rounds full civil-day surplus to hundredth tong division.
 const m=Math.floor(t),f=t-m,a=solar(m,kind==="dailyLiteral"?"quadY":"quadClosed");
 if(kind==="dailyLiteral"){
  // L147 re-anchor at each term's containing midnight and use day-rate sample at midnight.
  // L374 fraction of that rate, no 100-mother rounding in this branch.
  const it=info(t),term=frac+it.k*Y+knots[it.i],md=Math.floor(term),tau=term-md;
  const w=winter(N+it.k)+it.i*Y/24;
  const rateAt=d=>1+v[it.i]+s[it.i]*(d-term);
  let b=w-tau*rateAt(md);for(let d=md;d<m;d++)b+=rateAt(d);
  return b+f*rateAt(m);
 }
 const b=solar(m+1,"quadClosed"),dr=mod(b-a,C);
 const step=1+Math.round((dr-1)*U*100)/(U*100);
 return a+f*step;
}
function angle(t,k){return k.startsWith("daily")?midnight(t,k):solar(t,k);}
function newstat(){return {n:0,mae:0,max:0,changed:0,nearBoundary:0};}
function rec(g,x,ref){const e=Math.abs(wrap(x-ref));g.n++;g.mae+=e;g.max=Math.max(g.max,e);let a=locate(x),b=locate(ref);g.changed+=+(a.j!==b.j);g.nearBoundary+=+(a.distance<0.05);}
function done(g){g.mae/=g.n;return g;}
let years=[];for(let k=-3;k<=123;k++){
 const a=winterRA(N+k),b=winter(N+k),an=winterRA(N+k+1),bn=winter(N+k+1);
 years.push({k,year:724+k,ra:a,h:b,ra9:winterRA(N+k,9),h9:winter(N+k,9),raStep:wrap(an-a),hStep:wrap(bn-b),closureY:wrap(b+Y-bn),closureC:wrap(b+C-bn)});
}
const raw=[...new Set(cases.map(x=>x.i))],event={};
for(let lo of [724,820]){
 const ids=[...new Set(cases.filter(x=>x.lo===lo).map(x=>x.i))];let g=Object.fromEntries(kinds.slice(1).map(k=>[k,newstat()]));
 for(let i of ids){let t=seq[i].t,ref=angle(t,"fixed");for(let k of kinds.slice(1))rec(g[k],angle(t,k),ref);}
 let local=Object.fromEntries(["quadY_vs_linearY","quadClosed_vs_quadY","daily100_vs_closed","dailyLiteral_vs_quadY"].map(k=>[k,newstat()]));
 for(let i of ids){let t=seq[i].t;rec(local.quadY_vs_linearY,angle(t,"quadY"),angle(t,"dynamicY"));rec(local.quadClosed_vs_quadY,angle(t,"quadClosed"),angle(t,"quadY"));rec(local.daily100_vs_closed,angle(t,"daily100"),angle(t,"quadClosed"));rec(local.dailyLiteral_vs_quadY,angle(t,"dailyLiteral"),angle(t,"quadY"));}
 event[lo]={n:ids.length,againstFixed:Object.fromEntries(Object.entries(g).map(([k,v])=>[k,done(v)])),local:Object.fromEntries(Object.entries(local).map(([k,v])=>[k,done(v)]))};
}
const allAnchors=seq.map(e=>Object.fromEntries(kinds.map(k=>[k,angle(e.t,k)])));
const Bvoid=bounds[4],cross=x=>Math.floor((x-Bvoid)/C);
function stageStats(rows){
 let g=Object.fromEntries(kinds.map(k=>[k,{n:0,forward:0,backward:0,changed:0,stageLabelChanges:0,halfCrossChanged:0,halfCross:0,netZero:0}]));
 for(let i=0;i<cases.length;i++){
  let a=allAnchors[cases[i].i],r=rows[i],p0=a.fixed,baseCounts=[];
  for(let V of r.V){let y=p0+V/760;baseCounts.push(cross(y)-cross(p0));p0=y;}
  for(let k of kinds){
   let p=a[k],nf=0,nb=0,changed=false;g[k].n++;g[k].changed+=+(locate(p).j!==locate(a.fixed).j);
   let ref=a.fixed;
   for(let j=0;j<r.V.length;j++){let d=r.V[j]/760,y=p+d,dy=cross(y)-cross(p);if(dy>0)nf+=dy;else nb-=dy;if(dy!==baseCounts[j])changed=true;ref+=d;g[k].stageLabelChanges+=+(locate(y).j!==locate(ref).j);p=y;}
   g[k].forward+=nf;g[k].backward+=nb;g[k].halfCrossChanged+=+changed;g[k].halfCross+=+(nf+nb>0);g[k].netZero+=+(nf+nb>0&&nf===nb);
  }
 }
 return g;
}
const stats=[baseRows,...allRows].map(stageStats),range={};
for(let k of kinds){range[k]={};for(let f of Object.keys(stats[0][k])){let a=stats.slice(1).map(x=>x[k][f]);range[k][f]=[Math.min(...a),Math.max(...a)];}}
return {counts:z.counts,constants:{Y,C,precession:C-Y,expected:36.75/3040,base,baseRA:winterRA(N),baseRA9:winterRA(N,9),oldRA:winterRA(96661740),frac},years,event,baseStats:stats[0],range,stats,labels:branches.map(b=>b.label)};
}

const fs=require('fs'); console.log(JSON.stringify(audit(fs.readFileSync(process.argv[2],'utf8')),null,2));
