// Actual executed V8 function; Node CLI not separately run.
function run(){
 const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
 class Q{constructor(n,d=1){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);this.n=n/g;this.d=d/g}add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d)}sub(b){return this.add(b.neg())}neg(){return new Q(-this.n,this.d)}mul(b){return new Q(this.n*b.n,this.d*b.d)}div(b){return new Q(this.n*b.d,this.d*b.n)}abs(){return this.n<0n?this.neg():this}num(){return Number(this.n)/Number(this.d)}str(){return `${this.n}/${this.d}`}eq(b){return this.n===b.n&&this.d===b.d}floor(){if(this.n>=0n)return this.n/this.d;return -((-this.n+this.d-1n)/this.d)}}
 const q=(a,b=1)=>new Q(a,b),one=q(1),two=q(2),zero=q(0),sum=a=>a.reduce((x,y)=>x.add(y),zero),mean=a=>a.reduce((x,y)=>x+y,0)/a.length;
 const tables=[];
 for(const t of ["raw","7","43"])for(const ver of ["new","old"]){
 const D=[q(41).add(q(719,760)),q(171),q(12),q(t==="43"?43:42),q(8),q(10),q(t==="7"?7:6)],V=[q(52).add(q(719,760)),q(206),q(12),q(31),zero,q(-5),q(-5)],K=[q(16,3),q(-9,5),zero,q(-10),zero,q(-9),q(ver==="new"?15:-15)].map(a=>a.div(q(760)));
 tables.push({name:`Venus/${t}/${ver}`,D:[...D,...D.slice().reverse()],V:[...V,...V.slice().reverse()],K:[...K,...K.slice().reverse().map(a=>a.neg())],parallel:[2,11],stay:[4,9]});}
 {const D=[q(16).add(q(715,760)),q(12),q(9),q(6),q(3),q(11)],V=[q(33).add(q(715,760)),q(17),q(9),q(4),zero,q(-6)],K=[q(22),q(-50),zero,q(-76),zero,q(-31)].map(a=>a.div(q(760)));tables.push({name:"Mercury/raw",D:[...D,...D.slice().reverse()],V:[...V,...V.slice().reverse()],K:[...K,...K.slice().reverse().map(a=>a.neg())],parallel:[2,9],stay:[4,7]});}
 const out=[],tot={stages:0,nonzeroK:0,integer:0,oldExact:0,newExact:0,hybridExact:0,hybridIdentity:0,integerSums:0,inverseChecks:0,inverseIdentity:0,negativeRate:0,roundScenarios:0,roundDifferent:0,roundConservation:0},details=[];
 const round=(D,rev)=>{let x=zero,prev=0n;const y=[];for(const a of rev?D.slice().reverse():D){x=x.add(a);const b=x.floor();y.push(Number(b-prev));prev=b;}return rev?y.reverse():y;};
 for(const t of tables){
 const rows=[],N=t.D.length;
 for(let i=0;i<N;i++){
 const n=t.D[i],v=t.V[i],k=t.K[i],m=v.div(n),h=n.sub(one),kn=k.mul(h).div(n);
 const a=m.sub(k.mul(h).div(two)),an=m.sub(kn.mul(h).div(two));
 const pos=(z,u,k)=>z.mul(u).add(k.mul(z).mul(z.sub(one)).div(two));
 const old=pos(n,a,k),newc=pos(n,an,kn),mix=pos(n,a,kn),res=mix.sub(v),expect=k.mul(h).neg().div(two);
 tot.stages++;if(k.n!==0n)tot.nonzeroK++;
 if(old.eq(v))tot.oldExact++;if(newc.eq(v))tot.newExact++;if(mix.eq(v))tot.hybridExact++;if(res.eq(expect))tot.hybridIdentity++;
 if(n.d===1n){tot.integer++;for(const [u,kk] of [[a,k],[an,kn]]){let z=zero;for(let j=0n;j<n.n;j++)z=z.add(u.add(kk.mul(q(j))));if(!z.eq(v))throw Error("integer sum");tot.integerSums++;}}
 for(const [u,kk] of [[a,k],[an,kn]])if(kk.n!==0n)for(let j=0;j<=20;j++){const z=n.mul(q(j,20)),x=pos(z,u,kk),r=u.mul(two).sub(kk),disc=r.mul(r).add(q(8).mul(kk).mul(x)),target=r.add(two.mul(kk).mul(z));tot.inverseChecks++;if(disc.eq(target.mul(target)))tot.inverseIdentity++;if(v.n<0n)tot.negativeRate++;}
 rows.push({i,n:n.str(),v:v.str(),k:k.str(),newK:kn.str(),oldFirst:a.str(),oldLast:a.add(k.mul(h)).str(),newFirst:an.str(),newLast:an.add(kn.mul(h)).str(),hybridResidual:res.str(),hybridResidualTicks:res.mul(q(760)).num()});
 }
 // Boundary alternatives: adjacent daily means equal versus half-step interface.
 const oldLast=rows.map((_,i)=>t.V[i].div(t.D[i]).add(t.K[i].mul(t.D[i].sub(one)).div(two)));
 const oldFirst=rows.map((_,i)=>t.V[i].div(t.D[i]).sub(t.K[i].mul(t.D[i].sub(one)).div(two)));
 const centerGap=[],interfaceGap=[];
 for(let i=0;i<N-1;i++){centerGap.push(oldFirst[i+1].sub(oldLast[i]).num());interfaceGap.push(oldFirst[i+1].sub(t.K[i+1].div(two)).sub(oldLast[i].add(t.K[i].div(two))).num());}
 const anchors=t.parallel.map((p,side)=>{const s=side===0?p+1:p-1,mu=t.V[p].div(t.D[p]),m=t.V[s].div(t.D[s]),end=m.mul(two).sub(mu),needK=side===0?m.sub(mu).mul(two).div(t.D[s].sub(one)):mu.sub(m).mul(two).div(t.D[s].sub(one));return {parallel:p,slow:s,slowFarRate:end.str(),slowFarValue:end.num(),neededK:needK.str(),nominalK:t.K[s].str(),continuousK:side===0?m.sub(mu).mul(two).div(t.D[s]).str():mu.sub(m).mul(two).div(t.D[s]).str()};});
 // Controlled paired perturbations in quarter-day units, not historical outputs. Include original table.
 const rr=[];
 for(let phase=0;phase<17;phase++){const D=t.D.slice();if(phase){for(let i=0;i<N/2;i++){const z=q(((phase*(i+1))%7)-3,4);D[i]=D[i].add(z);D[N-1-i]=D[N-1-i].sub(z);}}
 const f=round(D,false),b=round(D,true),target=Number(sum(D).floor()),conserve=f.reduce((s,x)=>s+x,0)===target&&b.reduce((s,x)=>s+x,0)===target;
 const diff=f.reduce((s,x,i)=>s+Math.abs(x-b[i]),0);tot.roundScenarios++;if(diff)tot.roundDifferent++;if(conserve)tot.roundConservation++;
 rr.push({phase,forward:f,reverse:b,target,remainder:sum(D).sub(q(target)).str(),L1:diff,maxStageDifference:Math.max(...f.map((x,i)=>Math.abs(x-b[i]))),maxAbsRounding:Math.max(...D.map((x,i)=>Math.max(Math.abs(x.num()-f[i]),Math.abs(x.num()-b[i]))))});}
 out.push({name:t.name,n:N,hybridNonzero:rows.filter(r=>r.hybridResidual!=="0/1").length,hybridMAE_ticks:mean(rows.map(r=>Math.abs(r.hybridResidualTicks))),hybridMax_ticks:Math.max(...rows.map(r=>Math.abs(r.hybridResidualTicks))),centerGapMAE:mean(centerGap.map(Math.abs)),interfaceGapMAE:mean(interfaceGap.map(Math.abs)),anchors,roundDifferent:rr.filter(r=>r.L1).length,roundMaxL1:Math.max(...rr.map(r=>r.L1)),nominalRound:rr[0]});details.push({name:t.name,rows,centerGap,interfaceGap,round:rr});
 }
 return {tot,out,details};
}
console.log(JSON.stringify(run(),null,2));
