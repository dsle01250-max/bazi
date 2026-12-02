// GZ565 V8 experiment consolidation; standalone CLI not run.
const U=10590,Y=3867940/U,C=3868065.02/U,q=Y/24,q0=487/32,mod=(a,b)=>((a%b)+b)%b;
const S=[7347,6021,4696,3396,2070,757,-757,-2070,-3396,-4696,-6021,-7347,-7347,-6021,-4696,-3396,-2070,-757,757,2070,3396,4696,6021,7347];let E=[0];for(let s of S)E.push(E.at(-1)+s);
const oldE=E.slice();oldE[2]=13568;oldE[10]=13367;oldE[22]=-12368;let oldS=S.slice();oldS[5]=775;
console.log("verified electronic table mismatches",oldS.map((s,i)=>oldE[i+1]-oldE[i]-s).filter(x=>x!==0).length);
const f=Number((97556360n*3867940n)%10590n)/U,rw=[12,9,15,5,5,18,11,26,8,12,10+C-365,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17];let R=[0];for(let x of rw)R.push(R.at(-1)+x);
const Z=mod(128-97556360*125.02/U,C),Q=C/4,G=x=>{let u=mod(x-Z,C),j=Math.floor(u/Q),d=u-j*Q;d=Math.min(d,Q-d);return x+(j%2===0?-1:1)*d*(125-d)/1200};
const H=R.map(x=>G(x)-G(0));function lin(x,a,b){let k=Math.floor(x/C),z=mod(x,C),j=a.findIndex((v,i)=>i>0&&v>z)-1;if(j<0)j=27;return k*C+b[j]+(z-a[j])*(b[j+1]-b[j])/(a[j+1]-a[j])}
const idx=[7,9,11,14,16,18,21,23,25,27,1,5],v=[5.84,5.92,15.49,2.04,1.53,5.96,8.4,5.28,12.23,4.93,4.46,.5],o=idx.map((j,i)=>H[7]+v[0]+mod(H[j]+v[i]-H[7]-v[0],C)),d1=[4,1,1,3,5,5,6,3,4,8,10,8],d2=[4,1,2,3,5,5,6,3,7,8,10,8],rb=Array.from({length:12},(_,i)=>128-C/8+i*C/12);
function rate(round){const m=S.map(s=>round(s/q0));return m.map((x,i)=>{let dif=i%6===5?x-m[mod(i-1,24)]:m[(i+1)%24]-x,a=x-round(dif/2),b=round(dif/q0);return {a,b,end:a+b*q}})}
function calc(r,i,t){let a=t>=0?r[2*i]:r[mod(2*i-1,24)];return t+((t>=0?a.a:a.end)*t+a.b*t*t/2)/10000}
const range=a=>[Math.max(...a.map(x=>x[0])),Math.min(...a.map(x=>x[1]))];
function check(a){let tr=range(a.slice(0,6)),te=range(a.slice(6)),full=range(a),b=(tr[0]+tr[1])/2,dist=x=>Math.max(0,x[0]-b,b-x[1]);return {tr,te,full,gap:full[0]-full[1],b,hit:a.slice(6).filter(x=>dist(x)<1e-9).length,testMAE:a.slice(6).reduce((s,x)=>s+dist(x),0)/6,best:Math.max(...a.flatMap(x=>x).map(p=>a.filter(x=>x[0]<=p&&p<=x[1]).length)),zeroHit:a.filter(x=>x[0]<=0&&x[1]>=0).length)}}
const shapes={redG:rb.map(x=>G(x)-G(0)),redRatio:rb.map(x=>lin(x,R,H)),yellow:rb.map((_,i)=>i*C/12)};
console.log("projection delta",shapes.redRatio.map((x,i)=>x-shapes.redG[i]));
for(let [name,d] of [["first",d1],["second",d2]])for(let den of [Infinity,U])for(let [shape,p] of Object.entries(shapes)){let r=rate(x=>x),a=d.map((n,i)=>{let t=f+2*i*q,lo=Math.floor(t-E[2*i]/den)-t+n;return [lo,lo+1].map(s=>o[i]+calc(r,i,s)-p[i])});console.log({name,den,shape,...check(a),intervals:a})}
for(let [name,d] of [["first",d1],["second",d2]])for(let [round,fn] of [["exact",x=>x],["truncate",Math.trunc],["nearest",x=>Math.sign(x)*Math.round(Math.abs(x))],["half",x=>Math.trunc(2*x)/2]])for(let den of [Infinity,U,10000]){let r=rate(fn),a=d.map((n,i)=>{let t=f+2*i*q,lo=Math.floor(t-E[2*i]/den)-t+n;return [lo,lo+1].map(s=>lin(o[i]+calc(r,i,s),H,R)-rb[i])});console.log({name,round,den,...check(a)})}
