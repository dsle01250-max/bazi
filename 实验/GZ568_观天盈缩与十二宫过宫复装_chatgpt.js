// GZ568 actual V8 blocks consolidated. Standalone CLI NOT_RUN.
const U=12030,Y=4393880/U,T=Y/2,L=88+10958/U,M=93+8552/U,C=365.2564,A=5944808,mod=(x,m)=>((x%m)+m)%m,sum=a=>a.reduce((s,x)=>s+x,0),cum=a=>[0,...a.map((_,i)=>sum(a.slice(0,i+1)))],D=x=>3*x*(400-3*x)/12000,p=(l,x,d)=>x*(2*l-x)/d;
const rw=[12,9,15,5,5,18,11,26,8,12,10.2564,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17],hw=[13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.2564,17.75,17.25,9.75,17.75,12.75,14.5,11.75,16,1,9.25,30,2.75,14.25,7,18.75,19.5,18.75],R=cum(rw),fixed=hw.slice();fixed[17]-=1;
const z=80.4657165419784,q=C/4,G=x=>{let u=mod(x-z,C),j=Math.floor(u/q),d=u-j*q;d=Math.min(d,q-d);return x+(j%2===0?-1:1)*D(d)},Hg=R.map(x=>G(x)-G(0)),gen=Hg.slice(1).map((x,i)=>x-Hg[i]),rounded=gen.map(x=>Math.round(x*4)/4);rounded[10]+=.0064;
const raw=Number((BigInt(A)*4393880n)%BigInt(60*U))/U,f=mod(raw,1);
function E(t){let u=mod(t,Y),first=u<T,x=first?u:u-T,a=first?L:M,b=first?M:L,da=first?3294:3659,db=first?3659:3294;return (first?1:-1)*(x<=a?p(a,x,da):p(b,T-x,db))}
const idx=[7,9,11,14,16,18,21,23,25,27,2,5],v=[9,6.25,15.25,3.5,5.5,10.5,12,7.5,17.25,12,3.25,8],names="丑子亥戌酉申未午巳辰卯寅".split("");
const zs=z+T,j=R.findIndex(x=>x>zs)-1,w0=z-R[7]-D(z-R[7]),wS=zs-R[j]-D(zs-R[j]);
function root(fn,target,lo,hi){if(fn(lo)>target||fn(hi)<target)throw Error("root bracket");for(let k=0;k<70;k++){let mid=(lo+hi)/2;if(fn(mid)<target)lo=mid;else hi=mid}return (lo+hi)/2}
const J=(y,m,d)=>{let a=Math.floor((14-m)/12),yy=y+4800-a,mm=m+12*a-3;return d+Math.floor((153*mm+2)/5)+365*yy+Math.floor(yy/4)-32083};
let days=Array.from({length:31},(_,i)=>i+1).filter(d=>mod(J(1091,12,d)+49,60)===Math.floor(raw));
function date(n){let y=1091,m=12,d=16+n;while(d>[31,y%4===0?29:28,31,30,31,30,31,31,30,31,30,31][m-1]){d-=[31,y%4===0?29:28,31,30,31,30,31,31,30,31,30,31][m-1];if(++m===13){m=1;y++}}return [y,m,d]}
console.log({Y,T,L,M,raw,days,winter:w0,summerRed:zs-R[j],summerYellow:wS,max:[p(L,L,3294),p(M,M,3659)],timeMax:[p(L,L,366)*100/U,p(M,M,407)*100/U],ratio:[3294/366,3659/407]});
for(let [tag,w] of [["raw",hw],["corrected",fixed],["generated",gen],["rounded",rounded]]){let H=cum(w),period=H.at(-1),y0=H[7]+w0,ys=H[j]+wS,summerDiff=ys-y0-T,b=idx.map((h,i)=>y0+mod(H[h]+v[i]-y0,period));
function loc(t,mode){if(mode==="winterContinuous")return y0+t+E(t);if(mode==="twoContinuous")return (t<T?y0:ys)+(t<T?t:t-T)+E(t);let base=t<T?0:T,anchor=t<T?y0:ys,ff=mod(f+base,1),n=Math.floor(t-base+ff),frac=t-base+ff-n,day=k=>E(base+k+1)-E(base+k),start=anchor-ff*(1+day(0));return start+n+E(base+n)-E(base)+frac*(1+day(n))}
for(let mode of ["winterContinuous","twoContinuous","twoDaily"]){let rows=b.map((target,i)=>{let c=i*Y/12,t=root(x=>loc(x,mode),target,Math.max(0,c-12),c+20),n=Math.floor(f+t);return {palace:names[i],t,delay:t-c,fromPrintedFixed:t-c-E(c),fromInverseApprox:t-c+E(c),civil:n,date:date(n),clock:mod(f+t,1)*24,dayLag:n-Math.floor(f+c),printedDayLag:n-Math.floor(f+c+E(c)),inverseApproxDayLag:n-Math.floor(f+c-E(c)),res:loc(t,mode)-target}});console.log({tag,mode,period,summerDiff,rows})}}
console.log(Array.from({length:12},(_,i)=>{let t=i*Y/12,x=root(v=>v+E(v),t,t-4,t+4);return {i,E:E(t),inverse:x-t,approxError:x-(t-E(t)),dayDiff:Math.floor(f+t+E(t))-Math.floor(f+x)}}));
