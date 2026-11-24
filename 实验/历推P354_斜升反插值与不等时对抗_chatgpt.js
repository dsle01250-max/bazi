// P354 numerical core executed in V8; consolidated script not independently run.
const r=Math.PI/180,e=23.4392911*r,mod=(x,n=360)=>((x%n)+n)%n,wrap=x=>mod(x+180)-180;
function RA(l){return mod(Math.atan2(Math.cos(e)*Math.sin(l*r),Math.cos(l*r))/r)}
function AD(l,p){return Math.asin(Math.tan(p*r)*Math.tan(Math.asin(Math.sin(e)*Math.sin(l*r))))/r}
function OA(l,p){return mod(RA(l)-AD(l,p))}
function invExact(v,p){let a=0,b=360;v=mod(v);for(let i=0;i<48;i++){let m=(a+b)/2;if(OA(m,p)<v)a=m;else b=m}return (a+b)/2}
function table(p,step,old=false){let base=[1670,1795,1935,1935,1795,1670,1670,1795,1935,1935,1795,1670];let arr=[0];for(let k=0;k<360/step;k++){let l=k*step,inc=old?base[k]/60-(AD(l+step,p)-AD(l,p)):mod(OA(l+step,p)-OA(l,p));arr.push(arr.at(-1)+inc)}return arr}
function forward(l,a,step){l=mod(l);let i=Math.floor(l/step);return a[i]+(a[i+1]-a[i])*(l-i*step)/step}
function inverse(v,a,step){v=mod(v);let k=a.findIndex(x=>x>v)-1;if(k<0)k=a.length-2;return step*(k+(v-a[k])/(a[k+1]-a[k]))}
function stats(a){return [a.reduce((s,x)=>s+Math.abs(x),0)/a.length,Math.max(...a.map(Math.abs))]}
for(let p of [0,20,40,55]){let tables=[table(p,30,true),table(p,30),table(p,10)],errors=Array.from({length:6},()=>[]),match=Array(6).fill(0),maxNode=0;
for(let k=0;k<13;k++)maxNode=Math.max(maxNode,Math.abs(tables[0][k]-tables[1][k]));
for(let l=2.5;l<360;l+=5){let ad=AD(l,p),rise=6-ad/15,set=18+ad/15;
for(let i=0;i<96;i++){let t=i/4,dt=15*(t-rise),trueA=invExact(OA(l,p)+dt,p),u=t>=rise&&t<set?12*(t-rise)/(set-rise):12+12*mod(t-set,24)/(24-set+rise);
let vals=[mod(l+15*(t-6)),mod(l+dt),mod(l+15*u),...tables.map((a,k)=>inverse(forward(l,a,k===2?10:30)+dt,a,k===2?10:30))];
for(let j=0;j<6;j++){errors[j].push(wrap(vals[j]-trueA));match[j]+=Math.floor(vals[j]/30)===Math.floor(trueA/30)}}}
console.log({p,n:errors[0].length,maxNode,stats:errors.map(stats),match,oldDur:tables[0].slice(1).map((x,i)=>(x-tables[0][i])/15)})}
const ep=(23+51/60+20/3600)*r,p1=Math.atan(Math.sin(15*r)/Math.tan(ep))/r,p2=Math.atan(Math.sin(33.75*r)/Math.tan(ep))/r,nodes=[30,60,90,120,150,180],ref=[[27+50/60,57+44/60,90,122+16/60,152+10/60,180],[20+53/60,45+5/60,75,109+37/60,145+13/60,180],[12+48/60,29+43/60,56+15/60,94+15/60,137+8/60,180]];
function ptoa(l,p){return mod((Math.atan2(Math.cos(ep)*Math.sin(l*r),Math.cos(l*r))-Math.asin(Math.tan(p*r)*Math.tan(Math.asin(Math.sin(ep)*Math.sin(l*r)))))/r)}
for(let ps of [[0,p1,p2],[0,30+22/60,51.5]])for(let i=0;i<3;i++){let p=ps[i],v=nodes.map((l,j)=>60*(ptoa(l,p)-ref[i][j]));console.log({p,res:v,stats:stats(v)})}
