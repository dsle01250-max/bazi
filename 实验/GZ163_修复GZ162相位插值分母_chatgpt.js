// GZ162: compare ecliptic node and equatorial intersection as distinct geometries. Fixed i=5.145 deg, historic eps=23.9 ancient degrees, no independent ephemeris.
const rr=[0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.597,8.6793,9.7605,10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.423,20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.874,28.9196,29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,48.3059,49.301,50.2935,51.2836,52.2712,53.2563,54.239,55.2193,56.1973,57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,65.8485,66.8014,67.7523,68.701,69.648,70.593,71.5357,72.4769,73.4161,74.3546,75.2899,76.2242,77.1571,78.0886,79.019,79.9476,80.8751,81.8016,82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.263,89.184,90.1044,91.0248];
function run(rr){
const C=365.2575,Q=C/4,Y=365.2425,S=29.530593,J=27.212224,T=27.5546,M=13.36875,k=360/C,mod=(x,m)=>((x%m)+m)%m,wrap=(x,m)=>mod(x+m/2,m)-m/2,sum=a=>a.reduce((s,x)=>s+x,0),rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI;
const xx=rr.concat(Q),yy=rr.map((_,i)=>i).concat(Q);
function interp(a,x,y){let i=1;while(i<x.length-1&&x[i]<a)i++;return y[i-1]+(a-x[i-1])*(y[i]-y[i-1])/(x[i]-x[i-1])}
const ri=a=>{let n=Math.floor(a/Q),u=a-n*Q;return n*Q+(mod(n,2)===0?interp(u,yy,xx):Q-interp(Q-u,yy,xx))};
const p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=x=>.11081575-.0005815*x-.00000975*x*(x-1),lunar=u=>{u=mod(u,T);let z=T/2;return u<6.888?-p(u/.082):u<z?-p((z-u)/.082):u<z+6.888?p((u-z)/.082):p((T-u)/.082)},v=u=>{u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)};
const solar=t=>{t=mod(t,Y);let z=Y/2,ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8;return t<=88.909225?ps(t):t<z?ns(z-t):t<=z+93.712025?-ns(t-z):-ps(Y-t)};
function bisect(f,l,r){let fl=f(l);if(fl*f(r)>0)throw Error("unbracketed");for(let j=0;j<48;j++){let m=(l+r)/2;if(m===l||m===r)return m;let fm=f(m);if(fl*fm<=0)r=m;else{l=m;fl=fm}}return(l+r)/2}
function node(y){let z=mod(y,C),winter=z<C/2,u=mod(z,C/2),initial=u<=Q,x=initial?u:C/2-u,d=14.66*x/Q,L=14.66-d,K=98+(winter?-1:1)*24*x/Q,N=winter?Q+(initial?L:-L):3*Q+(initial?-L:L);return {N,K}}
const eps=rad(23.9*k), inc=rad(5.145);
function geom(y,asc=false){
 const O=rad(270+y*k-(asc?0:180)),nx=Math.sin(inc)*Math.sin(O),ny=-Math.sin(inc)*Math.cos(O),nz=Math.cos(inc),ye=ny*Math.cos(eps)-nz*Math.sin(eps),ze=ny*Math.sin(eps)+nz*Math.cos(eps);
 let ra=Math.atan2(nx,-ye),N=mod((deg(ra)-270)/k,C),I=deg(Math.acos(ze));
 let vx=Math.cos(ra),vy=Math.sin(ra)*Math.cos(eps),vz=-Math.sin(ra)*Math.sin(eps);
 return {N,I,lambda:mod((deg(Math.atan2(vy,vx))-270)/k,C),beta:deg(Math.asin(vz)),planeResidual:nx*vx+ny*vy+nz*vz};
}
const stat=a=>({n:a.length,rmse:Math.sqrt(sum(a.map(x=>x*x))/a.length),max:Math.max(...a.map(Math.abs)),bias:sum(a)/a.length,min:Math.min(...a),high:Math.max(...a)});
const out={};
for(let mode of ["none","india"]){
let rows=[],result={};
for(let N of [0,19,313,166,319,95,241,47,287,62,222])for(let [Rp,U,E] of [[20.185,13.1904,26.018786],[20.205,13.0205,26.0388]]){
let mid=N*(3652425-Math.floor(N/100))/1e4,start=mid-mod(mid+Rp,S),ts0=i=>start+i*S/4,d1=i=>{let t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)};
const corr=t=>mode==="none"?0:(2+29/60)*Math.sin(2*Math.PI*(t-start)/S)*Math.cos(2*Math.PI*((t-start)/S-(t+U)/T));
const at=i=>{let t=ts0(i),tt=d1(i);if(mode==="none")return tt;let f=x=>(x-t)*360/S-(solar(x-mid)+lunar(x+U))*k;return bisect(x=>f(x)-f(tt)+corr(x),t-.9,t+.9)};
const shape=x=>M*x-lunar(x+U)+corr(x)/k,ia=Array.from({length:93},(_,i)=>i-18),ats=ia.map(at),off=ia.map((i,j)=>ats[j]-mid+solar(ats[j]-mid)+i*Q-shape(ats[j]));
const H=t=>{let j=1;while(j<ats.length-1&&ats[j]<t)j++;return shape(t)+off[j-1]+(t-ats[j-1])*(off[j]-off[j-1])/(ats[j]-ats[j-1])};
for(let j=Math.ceil((mid+E-70)/J);j<Math.ceil((mid+Y+E+70)/J);j++){
let t=j*J-E,m=Math.floor((t-start)/S),s=start+m*S,tt=t+.082*lunar(t+U)/v(t+U),y=s-mid+M*(t-s),e=node(y),g=geom(y),ga=geom(y,true),gActual=geom(H(tt)),r=ri(H(tt)),n0=e.N+C*Math.round((r-e.N)/C);
let target=g.lambda+C/2*Math.round((H(tt)-g.lambda)/(C/2)),tau=bisect(x=>H(x)-target,tt-8,tt+8);
rows.push({N,Rp,j,core:t>=mid&&t<mid+Y,t,tt,y,Hmean:H(t),Hcorrected:H(tt),axis:e.N,geoAxis:g.N,geoBeta:g.beta,geoLambda:g.lambda,planeResidual:g.planeResidual,naive:(r-n0)*k,naiveLine:wrap(r-e.N,C/2)*k,meanEcl:wrap(H(t)-y,C)*k,correctedEcl:wrap(H(tt)-y,C)*k,sourceVsGeo:wrap(e.N-g.N,C/2)*k,wrongDirection:wrap(e.N-ga.N,C/2)*k,geoActual:wrap(e.N-gActual.N,C/2)*k,timeOffset:tau-tt,geoAtRedCross:wrap(ri(H(tau))-g.N,C/2)*k});
}}
for(let scope of ["expanded","core"]){let a=rows.filter(x=>scope==="expanded"||x.core);result[scope]=Object.fromEntries(["naive","naiveLine","meanEcl","correctedEcl","sourceVsGeo","wrongDirection","geoActual","timeOffset","geoBeta","geoAtRedCross","planeResidual"].map(n=>[n,stat(a.map(x=>x[n]))]))}
out[mode]={...result,rows};
}
return out;
}
console.log(JSON.stringify(run(rr),null,2));
