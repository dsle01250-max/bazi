// GZ139: source-conditioned coordinate conversion; P273 input arrays frozen.
const run=()=>{
const C=365.2575,Q=C/4,H=C/2,Y=365.2425,k=360/C,mod=(x,m=C)=>(x%m+m)%m,circ=(x,m=C)=>mod(x+m/2,m)-m/2,rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI;
const red=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3];
const yellow=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75];
const acc=x=>x.map((_,i)=>x.slice(0,i).reduce((a,b)=>a+b,0));
const rc=acc(red),yc=acc(yellow),w=rc[10]+6+315.1075;
const R=[0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.5970,8.6793,9.7605,10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.4230,20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.8740,28.9196,29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,48.3059,49.3010,50.2935,51.2836,52.2712,53.2563,54.2390,55.2193,56.1973,57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,65.8485,66.8014,67.7523,68.7010,69.6480,70.5930,71.5357,72.4769,73.4161,74.3546,75.2899,76.2242,77.1571,78.0886,79.0190,79.9476,80.8751,81.8016,82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.2630,89.1840,90.1044,91.0248,Q];
const X=[...Array.from({length:92},(_,i)=>i),Q];
function interp(v,x,y){let j=x.findIndex(t=>t>=v);if(j===0)return y[0];if(j<0)j=x.length-1;return y[j-1]+(y[j]-y[j-1])*(v-x[j-1])/(x[j]-x[j-1]);}
function proj(a,x,y){a=mod(a);let q=Math.floor(a/Q),u=a-q*Q;return mod(q*Q+(q%2?Q-interp(Q-u,x,y):interp(u,x,y)));}
const y0=proj(-w,R,X),anchor=proj(mod(yc[11]+12.6491+y0),X,R);
const rb=rc.map(x=>mod(x-w)),pb=Array.from({length:12},(_,j)=>mod(anchor+j*C/12));
function params(a,mode="spatial"){let h=mode==="year"?Y/2:H,a0=mod(a,2*h),s=a0>=h?1:0,u=a0-s*h,first=u<=Q,x=first?u:(mode==="literal"?u-h:h-u),d=14.66*x/Q,g=14.66-d,K=98+(s?1:-1)*24*d/14.66,I=23.9+(s?1:-1)*25/61*d,N=(s?3:1)*Q+(s?-1:1)*(first?1:-1)*g;return {N,K,I,d,g,x};}
function delta(a,K){a=mod(a);let q=Math.floor(a/Q),u=a-q*Q,x=Math.min(u,Q-u);return (q%2?-1:1)*x*(K-x)/1000;}
function F(r,p){return r+delta(r-p.N,p.K);}
function classify(r,bs){let best=Infinity,idx=-1;for(let j=0;j<bs.length;j++){let d=mod(r-bs[j]);if(d<best){best=d;idx=j}}return idx;}
function widths(bs,p){return bs.map((x,i)=>mod(F(bs[(i+1)%bs.length],p)-F(x,p)));}
const result={C,Q,H,halfYear:Y/2,anchor,redSum:red.reduce((a,b)=>a+b),ranges:{},comparison:{n:0,same28:0,same12:0,wrong28:0,wrong12:0},switch:{n:0,rmse:0,max:0,nodeCrossMansion:0,examples:[]}};
let stats={node:[],incl:[],literalK:[],yearN:[]},min28=Array(28).fill(Infinity),max28=Array(28).fill(-Infinity),min12=Infinity,max12=-Infinity;
const e=rad(23.9*k),i=rad(14.66*25/61*k);
for(let j=0;j<360;j++){let a=j*C/360,p=params(a),l=params(a,"literal"),yy=params(a,"year");stats.literalK.push(l.K);stats.yearN.push(Math.abs(circ(yy.N-p.N,H))*k);
let O=rad((a*k+270)%360),nx=-Math.sin(i)*Math.sin(O),ny=Math.cos(e)*Math.sin(i)*Math.cos(O)-Math.sin(e)*Math.cos(i),nz=Math.sin(e)*Math.sin(i)*Math.cos(O)+Math.cos(e)*Math.cos(i);
let exactN=mod((deg(Math.atan2(nx,-ny))+270)/k),exactI=deg(Math.acos(nz)); // RA origin winter: RA0 at spring Q, not +270 modern; correct offset +90 below
exactN=mod((deg(Math.atan2(nx,-ny))+90)/k);
stats.node.push(circ(p.N-exactN,H)*k);stats.incl.push(p.I*k-exactI);
let b28=rb.map(x=>F(x,p)),b12=pb.map(x=>F(x,p)),v28=widths(rb,p),v12=widths(pb,p);
for(let z=0;z<28;z++){min28[z]=Math.min(min28[z],v28[z]*k);max28[z]=Math.max(max28[z],v28[z]*k);}
min12=Math.min(min12,...v12.map(x=>x*k));max12=Math.max(max12,...v12.map(x=>x*k));
for(let z=0;z<720;z++){let r=(z+.123)*C/720,b=F(r,p),o28=classify(r,rb),o12=classify(r,pb);result.comparison.n++;result.comparison.same28+=classify(b,b28)===o28;result.comparison.same12+=classify(b,b12)===o12;result.comparison.wrong28+=classify(b,rb)!==o28;result.comparison.wrong12+=classify(b,pb)!==o12;}
const newp=params(a-1.46408),oldNode=classify(p.N,rb),newNode=classify(newp.N,rb);if(oldNode!==newNode){result.switch.nodeCrossMansion++;if(result.switch.examples.length<6)result.switch.examples.push({a,oldNode,newNode,oldN:p.N,newN:newp.N});}
for(let z=0;z<28;z++){let r=rb[z],d=(F(r,newp)-F(r,p))*k;result.switch.n++;result.switch.rmse+=d*d;result.switch.max=Math.max(result.switch.max,Math.abs(d));}
}
const rms=x=>Math.sqrt(x.reduce((s,v)=>s+v*v,0)/x.length),maxabs=x=>Math.max(...x.map(Math.abs));
result.ranges={K_literal:[Math.min(...stats.literalK),Math.max(...stats.literalK)],yearSpatialNodeMaxDeg:maxabs(stats.yearN),nodeExactPlaneRMSE:rms(stats.node),nodeExactPlaneMax:maxabs(stats.node),inclExactPlaneRMSE:rms(stats.incl),inclExactPlaneMax:maxabs(stats.incl),white28Overall:[Math.min(...min28),Math.max(...max28)],white12:[min12,max12],perMansionMin:min28,perMansionMax:max28};
result.switch.rmse=Math.sqrt(result.switch.rmse/result.switch.n);
return result;
};
console.log(JSON.stringify(run(),null,2));
