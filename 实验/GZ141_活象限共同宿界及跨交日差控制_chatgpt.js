// GZ141 conditional model; not complete historical algorithm.
const run=()=>{
const Y=365.2425,S=29.530593,J=27.212224,T=27.5546,M=13.36875,C=365.2575,Q=C/4,H=C/2,k=360/C,mod=(x,m=C)=>(x%m+m)%m,rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI;
const p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=g=>.11081575-.0005815*g-.00000975*g*(g-1),ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8;
function lunar(u){u=mod(u,T);let h=T/2;return u<6.888?-p(u/.082):u<h?-p((h-u)/.082):u<h+6.888?p((u-h)/.082):p((T-u)/.082)}
function v(u){u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)}
function solar(t){t=mod(t,Y);let h=Y/2;return t<=88.909225?ps(t):t<h?ns(h-t):t<=h+93.712025?-ns(t-h):-ps(Y-t)}
const red=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3],rc=red.map((_,i)=>red.slice(0,i).reduce((a,b)=>a+b,0)),w=rc[10]+6+315.1075,rb=rc.map(x=>mod(x-w));
function params(a){a=mod(a);let s=a>=H?1:0,u=a-s*H,first=u<=Q,x=first?u:H-u,g=14.66*(1-x/Q);return {N:(s?3:1)*Q+(s?-1:1)*(first?1:-1)*g,K:98+(s?1:-1)*24*x/Q};}
function F(r,p){let a=mod(r-p.N),j=Math.floor(a/Q),u=a-j*Q,x=Math.min(u,Q-u);return r+(j%2?-1:1)*x*(p.K-x)/1000;}
function near(n,o){return o+mod(n-o+H/2,H)-H/2;}
function B(r){return Math.max(...rb.map(b=>b+C*Math.floor((r-b)/C)));}
function stat(a){return {n:a.length,mean:a.reduce((s,x)=>s+x,0)/a.length,rmse:Math.sqrt(a.reduce((s,x)=>s+x*x,0)/a.length),max:Math.max(...a.map(Math.abs)),min:Math.min(...a),high:Math.max(...a)};}
let seam=[],window=[];
for(let N of [0,19,313])for(let [R,U,E] of [[20.185,13.1904,26.018786],[20.205,13.0205,26.0388]]){
 let mid=N*(Y-Math.floor(N/100)*.0001),start=mid-mod(mid+R,S),events=[];
 for(let j=Math.ceil((mid-35+E)/J);j<Math.ceil((mid+Y+35+E)/J);j++){let t=j*J-E,ss=start+Math.floor((t-start)/S)*S,pa=params(ss-mid+M*(t-ss));events.push({t:t+.082*lunar(t+U)/v(t+U),mean:t,p:pa,j});}
 let ev=events.filter(e=>e.mean>=mid&&e.mean<mid+Y);
 for(let i=1;i<ev.length;i++){let old=ev[i-1].p,n=ev[i].p,N2=near(n.N,old.N),next={N:N2,K:n.K},b=B(N2),a=old.N-Q,A=F(b,old)-F(a,old)+F(N2,next)-F(b,next),geo=F(N2,old)-F(a,old);seam.push({N,R,j:ev[i].j,A,geo,fixed:(Q-geo)*k,shared:(A-geo)*k,axis:(N2-old.N)*k,valid:a<=b&&b<=N2});}
 // Historical phase anchors (GZ131 D1), continuous interpolation candidate, NOT original twilight table.
 let anchors=[];
 for(let i=-6;i<=60;i++){let t=start+i*S/4,u=t+U,tt=t+.082*(solar(t-mid)+lunar(u))/v(u),y=tt-mid+solar(tt-mid)+i*Q;anchors.push({t:tt,y});}
 function yellow(t){let j=anchors.findIndex(a=>a.t>=t);let a=anchors[j-1],b=anchors[j],f=(t-a.t)/(b.t-a.t);let base=M*(t-a.t)-lunar(t+U)+lunar(a.t+U),total=M*(b.t-a.t)-lunar(b.t+U)+lunar(a.t+U);return a.y+base+f*(b.y-a.y-total);}
 // spherical control for yellow->red, winter zero, not P273 original table.
 function redpos(t){let y=yellow(t),a=rad(y*k+270),r=deg(Math.atan2(Math.sin(a)*Math.cos(rad(23.9*k)),Math.cos(a))),z=mod(r+90,360)/k;return y+mod(z-y+H)-H;}
 function idx(t){let i=events.findIndex(e=>e.t>t);return i-1;}
 const jumps=[],offset=[0];for(let i=1;i<events.length;i++){let r=redpos(events[i].t),d=F(r,events[i].p)-F(r,events[i-1].p);offset.push(offset[i-1]-d);if(events[i].t>=mid&&events[i].t<mid+Y)jumps.push(d*k);}
 function bpos(t){let i=idx(t),r=redpos(t);return {raw:F(r,events[i].p),continuous:F(r,events[i].p)+offset[i],i};}
 let diffs=[],cross=[],steps=[],samples=0;
 for(let f of [.25,.75])for(let d=0;d<364;d++){let a=bpos(mid+d+f),b=bpos(mid+d+1+f),raw=b.raw-a.raw,con=b.continuous-a.continuous;steps.push(con*k);diffs.push((raw-con)*k);if(a.i!==b.i)cross.push((raw-con)*k);samples++;}
 window.push({N,R,events:ev.length,anchors:anchors.length,samples,jumps:stat(jumps),all:stat(diffs),cross:stat(cross),steps:stat(steps)});
}
return {seams:seam.length,valid:seam.filter(x=>x.valid).length,A:stat(seam.map(x=>x.A)),fixed:stat(seam.map(x=>x.fixed)),shared:stat(seam.map(x=>x.shared)),axis:stat(seam.map(x=>x.axis)),windows:window,rows:seam};
};
console.log(JSON.stringify(run(),null,2));
