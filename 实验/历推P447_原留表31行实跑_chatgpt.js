function run(input){
const D=Math.PI/180, m=.5240597113554527,n=.46157556708676273,r=39.5,s=m+n;
const sin=x=>Math.sin(D*x),cos=x=>Math.cos(D*x),w=x=>(x%360+360)%360,z=x=>w(x+180)-180, arg=(x,y)=>Math.atan2(y,x)/D,sex=(a,b)=>a+b/60;
const vals=input.split(" ").map(t=>{const [a,b]=t.split(":").map(Number);return sex(a,b)});
function center(k){let c=cos(k),h=sin(k),S=Math.sqrt(3600-36*h*h),rho=-6*c+S,p=6*h-36*h*c/S,x=12+rho*c,y=rho*h,dx=m*(p*c-rho*h),dy=m*(p*h+rho*c),d=Math.hypot(x,y),q=z(arg(x,y)-k),ang=(x*dy-y*dx)/(d*d),rad=(x*dx+y*dy)/d;return {d,q,ang,rad,x,y,dx,dy}}
function v(k,a,omitRad=false){let g=center(k),b=a-g.q, u=g.ang, dr=omitRad?0:g.rad, x=g.d+r*cos(b),y=r*sin(b);return (u*g.d*g.d+s*r*r+(u+s)*g.d*r*cos(b)-dr*r*sin(b))/(x*x+y*y)}
function bis(f,lo,hi){let fl=f(lo);if(fl*f(hi)>0)throw Error("bracket");for(let i=0;i<55;i++){let mid=(lo+hi)/2,fm=f(mid);if(fl*fm<=0)hi=mid;else{lo=mid;fl=fm}}return (lo+hi)/2}
function interp(k){let t=Math.abs(z(k))/6,i=Math.floor(t);return i>=30?vals[30]:vals[i]+(vals[i+1]-vals[i])*(t-i)}
function ancient(k){let d=center(k).d;return d>=60?sex(163,9)-(d-60)/6*sex(5,41):sex(163,9)+(60-d)/6*6}
function roots(k,omit=false){return [bis(a=>v(k,a,omit),90,180),bis(a=>v(k,a,omit),180,270)]}
function stat(a){return {mae:a.reduce((t,x)=>t+Math.abs(x),0)/a.length,rmse:Math.sqrt(a.reduce((t,x)=>t+x*x,0)/a.length),max:a.reduce((t,x)=>Math.max(t,Math.abs(x)),0),bias:a.reduce((t,x)=>t+x,0)/a.length}}
const rows=vals.map((obs,i)=>{let k=i*6,g=center(k),[a,b]=roots(k),[c,d]=roots(k,true),f=a-g.q,l=b-g.q,p=ancient(k);return {k,obs,second:360-obs,distance:g.d,q:g.q,rad:g.rad,linear:p,linearErr:60*(p-obs),mean1:a,mean2:b,true1:f,true2:l,noRad1:c-g.q,noRad2:d-g.q,sym:f+l-360,exactErr1:(f-obs)*60,exactErr2:(l-(360-obs))*60,meanErr1:(a-obs)*60,meanErr2:(b-(360-obs))*60,noRadErr1:(c-g.q-obs)*60,noRadErr2:(d-g.q-360+obs)*60}});
const stats={linear:stat(rows.map(x=>x.linearErr)),true:stat(rows.flatMap(x=>[x.exactErr1,x.exactErr2])),mean:stat(rows.flatMap(x=>[x.meanErr1,x.meanErr2])),noRad:stat(rows.flatMap(x=>[x.noRadErr1,x.noRadErr2])),sym:stat(rows.map(x=>x.sym)),alt138:60*(rows[23].linear-sex(167,10)),at30:rows[5]};
let maxSym=rows.reduce((a,b)=>Math.abs(a.sym)>Math.abs(b.sym)?a:b);
function event(k0,kind){let f=t=>{let k=k0+m*t,a=180+n*t;if(kind===0)return v(k,a);let b=kind===1?a-center(k).q:a,lim=interp(k);return Math.abs(z(b-180))-(180-lim)};let x=bis(f,-100,0),y=bis(f,0,100);return {x,y,d:y-x}}
const events=Array.from({length:360},(_,k)=>{let e=event(k,0),t=event(k,1),b=event(k,2);return {k,e,t,b}});
const evStats=[1,2].map((_,i)=>{let key=i===0?"t":"b";return {first:stat(events.map(x=>x[key].x-x.e.x)),second:stat(events.map(x=>x[key].y-x.e.y)),duration:stat(events.map(x=>x[key].d-x.e.d))}});
let mirrorMax=0;for(let k=0;k<360;k+=6){let a=roots(k),b=roots(w(-k));mirrorMax=Math.max(mirrorMax,Math.abs(a[0]+b[1]-360),Math.abs(a[1]+b[0]-360))}
if(vals.length!==31||!Number.isFinite(stats.linear.mae)||Math.abs(stats.at30.linear-sex(158,2))>1/60||mirrorMax>1e-8)throw Error("regression");
return {stats,maxSym,evStats,mirrorMax,rows,events}
}
const input="157:28 157:29 157:34 157:41 157:50 158:02 158:18 158:34 158:55 159:17 159:42 160:10 160:39 161:10 161:44 162:18 162:54 163:31 164:09 164:47 165:25 166:03 166:37 167:08 167:39 168:04 168:28 168:46 168:59 169:08 169:09";const a=run(input),b=run(input);if(JSON.stringify(a)!==JSON.stringify(b))throw Error('repeat');console.log(JSON.stringify(a,null,2));
