// GZ578 actual V8 calculation blocks consolidated. Standalone CLI/CI NOT_RUN.
// A: fixed historical 1094 leap-4 date/hour lattice (two hourly samples per combination).
const mod=(x,b=12)=>((x%b)+b)%b,br="子丑寅卯辰巳午未申酉戌亥";
const names="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水".split(""),map={水:2,木:3,金:4,土:5,火:6};
const stem=(y,p)=>mod(2*(y%5)+2+mod(p-2),10),idx=(s,p)=>Array.from({length:60},(_,i)=>i).find(i=>i%10===s&&i%12===p),bureau=(y,p)=>map[names[Math.floor(idx(stem(y,p),p)/2)]],zw=(n,d)=>{let q=Math.ceil(d/n),r=q*n-d;return mod(1+q+(r%2?-r:r))},stars=z=>[0,-1,-3,-4,-5,-8].map(x=>mod(z+x)).concat([0,1,2,3,4,5,6,10].map(x=>mod(4-z+x)));
const table=["丑辰亥午酉","寅丑辰亥午","寅寅丑辰亥","卯巳寅丑辰","卯寅子寅丑","辰卯巳未寅","辰午寅子戌","巳卯卯巳未","巳辰丑寅子","午未午卯巳","午辰卯申寅","未巳辰丑卯","未申寅午亥","申巳未卯申","申午辰辰丑","酉酉巳酉午","酉午卯寅卯","戌未申未辰","戌戌巳辰子","亥未午巳酉","亥申辰戌寅","子亥酉卯未","子申午申辰","丑酉未巳巳","丑子巳午丑","寅酉戌亥戌","寅戌未辰卯","卯丑申酉申","卯戌午午巳","辰亥亥未午"];
let tableErrors=[];for(let d=1;d<=30;d++)for(let n=2;n<=6;n++)if(br[zw(n,d)]!==table[d-1][n-2])tableErrors.push([d,n,br[zw(n,d)],table[d-1][n-2]]);
const rows=[];for(let d=1;d<=30;d++)for(let h=0;h<12;h++){let p=[4,5].map(m=>mod(m+1-h)),b=p.map(x=>bureau(0,x)),z=b.map(n=>zw(n,d)),s=z.map(stars),delta=mod(z[1]-z[0]),diff=s[0].map((x,i)=>mod(s[1][i]-x));rows.push({d,h,p,b,z,delta,diff,rigid:diff.every(x=>x===delta),same:diff.filter(x=>x===0).length,relative:s[0].filter((x,i)=>mod(x-p[0])===mod(s[1][i]-p[1])).length})}
let hist=k=>Object.fromEntries([...new Set(rows.map(x=>x[k]))].sort((a,b)=>a-b).map(v=>[v,rows.filter(x=>x[k]===v).length]));
console.log({tableErrors,yearTable:Array.from({length:5},(_,y)=>Array.from({length:12},(_,p)=>bureau(y,p))),counters:{N:rows.length,bureauChanged:rows.filter(x=>x.b[0]!==x.b[1]).length,zwChanged:rows.filter(x=>x.delta!==0).length,rigid:rows.filter(x=>x.rigid).length,allUnchanged:rows.filter(x=>x.same===14).length,allMoved:rows.filter(x=>x.same===0).length,relativeAllSame:rows.filter(x=>x.relative===14).length,delta:hist("delta"),relative:hist("relative"),transitions:Object.fromEntries([...new Set(rows.map(x=>x.b.join("→")))].map(k=>[k,rows.filter(x=>x.b.join("→")===k).length]))},examples:rows.filter(r=>r.h===6&&[1,2,16].includes(r.d))});
// B: GZ577 five historical records, no refitting of J or phase.
const U=12030,A=5944808,Y=4393880/U,T=Y/2,L=88+10958/U,M=T-L,C=365.2564,S=355253/U,f=2320/U;
const P=[0,1187,2276,3221,3986,4546,4869,4959,4805,4436,3842,3032,2053,954,-270,-1431,-2483,-3383,-4094,-4606,-4885,-4922,-4724,-4301,-3644,-2798,-1116,-674],rate=[1187,1089,945,765,560,322,null,-154,-369,-594,-810,-979,-1099,null,-1161,-1052,-900,-711,-512,-279,null,198,423,657,846,1008,1116,null];
function lunar(x){let i=Math.floor(x),r=x-i,B=P[i];if(i===6)return B+(r<=10690/U?99*r/(10690/U):99-9*(r-10690/U)/(1340/U));if(i===13)return r<=9351/U?954-954*r/(9351/U):-270*(r-9351/U)/(2679/U);if(i===20)return B-(r<=8011/U?82*r/(8011/U):82-45*(r-8011/U)/(4019/U));if(i===27)return B+674*r/(6672.0389/U);return B+rate[i]*r}
function lim(t){let u=mod(t,Y),a=u<T?L:M,x=u<T?u:u-T,l=x<=a?a:T-a,d=x<=a?x:T-x;return {u,a,x,l,d,short:(u<T)===(x<=a)}}
function F(t){let {u,l,d,short}=lim(t),n=Math.floor(d),r=d-n,p=x=>100*x*(2*l-x)/(short?366:407);return (u<T?-1:1)*(p(n)+r*(p(n+1)-p(n)))}
function E(t){let {u,l,d,short}=lim(t);return (u<T?1:-1)*d*(2*l-d)/(short?3294:3659)}
function dawn(t){let u=mod(t,Y),x=mod(u+E(u),Y),s=mod(x,T),k=Math.min(s,T-s),z=k*k*700/9703,zz=z+z*(601.5-z)/2670;return x>=Y/4&&x<3*Y/4?2100.25+zz:3308.25-zz}
let GI=BigInt(A)*4393880n,R=GI%355253n,base=GI-R;
function data(k){let t=Number(BigInt(k)*355253n-R)/U,x=Number(((base+BigInt(k)*355253n)*10000n)%3314820389n)/10000/U,q=t+(-F(t)+lunar(x))/U,n=Math.floor(f+q),s=mod(f+q,1)*U;return {k,t,x,q,n,s}}
function td(s){let a=s-U/2;if(a<=0)return -s*(U/2-s)/36090;return a*(U/2-a)/18045}
function correction(k,J,orientation=0){let {t,x,q,n,s}=data(k),D=Number(J)/10000/U,raw=mod(Number((base+BigInt(k)*355253n)*10000n%J)/10000/U+(-F(t)+lunar(x)*183/2331)/U+orientation*D/2,D),time=td(s),e=s+time,p=Math.abs(e-U/2),sunrise=dawn(n-f+.5)+300.75,halfDay=U/2-sunrise,night=e<sunrise||e>U-sunrise;
let {u,d,short}=lim(t),spring=u>=Y/4&&u<3*Y/4,winter=u<T,am=e<U/2,initial=raw<D/4||raw>=3*D/4,gs=(spring?-1:1)*(initial?1:-1)*(night?-1:1),ks=(winter===am?1:-1)*(initial?1:-1),G0=4010-100*d*d/(short?197:219),G=G0*(1-p/halfDay),K0=100*d*(C/2-d)/209,K=K0*p/3700.5,full=mod(raw+(gs*G+ks*K+time)/U,D),only=mod(raw+time/U,D),limit=(1+1915.5028/U);
let nearest=z=>Math.min(mod(z,D/2),D/2-mod(z,D/2)),gate=z=>z>D/2&&nearest(z)<=limit;
return {k,s,h:s/U*24,time,timeMinutes:time/U*1440,foodHour:e/U*24,halfDay,night,d,raw,initial,gs,ks,G,K,gsG:gs*G,ksK:ks*K,full,only,near0:nearest(raw),near1:nearest(only),near3:nearest(full),gate0:gate(raw),gate1:gate(only),gate3:gate(full)}}
const ks=[28,40,69,104,116],J=3273619944n,results=[];
for(let [name,j] of [["raw",J],["small",J+10n],["whole",J+10000n]])for(let orientation of [0,1]){let rows=ks.map(k=>correction(k,j,orientation));results.push({name,orientation,counts:[rows.filter(x=>x.gate0).length,rows.filter(x=>x.gate1).length,rows.filter(x=>x.gate3).length],near3:rows.filter(x=>x.near3<=1+1915.5028/U).length,rows})}
console.log({timeMax:[-td(U/4),td(3*U/4)],minuteMax:[-td(U/4)/U*1440,td(3*U/4)/U*1440],results});
