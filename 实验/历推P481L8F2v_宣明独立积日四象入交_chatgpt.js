// P481L8F2v: standalone BigInt epoch and mean-phase replay. V8 executed; CLI not independently run.
function run(){
const U=8400n,S=40000n,Y=3068055n*S,P=248057n*S,J=2285826512n*4n,A=23145819n*400n,N=7070138n,D=(P-J)/2n,DAY=U*S;
const mod=(a,b)=>((a%b)+b)%b,div=(a,b)=>(a-mod(a,b))/b,num=a=>Number(a)/Number(DAY);
const epoch=N*Y,offset=2021279n-div(epoch,DAY);
const yr=n=>{let w=n*Y,k=div(w,P),r=mod(w,P);if(r!==mod(n*91371n,248057n)*S)throw Error("intercalation");return {w,k,r};};
const basic=[N,N-8n,N-1n,N+1n].map(n=>{let {w,k,r}=yr(n);return {n:String(n),year:Number(n%60n),winterDay:Number(div(w,DAY)%60n),winterKe:num(mod(w,DAY))*100,k:String(k),rem:Number(r/S),newDay:Number(div(k*P,DAY)%60n),newFrac:num(mod(k*P,DAY))};});
const rates=[60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60];
let K=[0n];for(let r of rates)K.push(K.at(-1)+Y/24n-BigInt(r)*100n*S);if(K.at(-1)!==Y)throw Error("year");
const C=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0];
const a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646],a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646];
const r1=[830,726,606,471,337,202,46,-82,-224,-366,-509,-643,-748,-646],r2=[830,726,598,464,329,195,46,-82,-225,-366,-501,-628,-740,-646];
const residual=(a,r)=>a.map((v,i)=>(a[i+1]??0)-v-r[i]);const old=a2.slice();old[8]=3006;const korea=old.slice();korea[1]=820;
const mtable=ar=>{let out=[];for(let side=0;side<2;side++){const h=side?A/2n:0n,v=side?ar:a1,sign=side?-1n:1n;for(let i=0;i<v.length;i++)out.push([h+BigInt(i)*DAY,BigInt(v[i])*S*sign]);out.push([h+A/4n,BigInt(v[6]+53)*S*sign]);}out.push([A,0n]);return out.sort((a,b)=>a[0]<b[0]?-1:1);};
const mt=mtable(a2),mo=mtable(old);
const lerp=(table,x)=>{let i=0;while(i<table.length-2&&x>=table[i+1][0])i++;let [l,a]=table[i],[h,b]=table[i+1];return a+(b-a)*(x-l)/(h-l);};
const solar=K.map((v,i)=>[v,BigInt(C[i])*S]),start=yr(N).k,end=yr(N+71n).k;
const phase=Array.from({length:4},()=>({n:0,early:0,same:0,late:0,oldDayDiff:0,oldMaxMinutes:0}));
let gates={new:{n:0,near:0,yin:0,mean:0,diff:0},full:{n:0,near:0,yin:0,mean:0,diff:0}},checks={year:0,month:0,phase:0,anomaly:0,join:0},months=[],examples=[];
for(let i=0n;i<71n;i++){const {k,w,r}=yr(N+i),yy=yr(N+i+1n);checks.year++;months.push(Number(yy.k-k));if(w-r!==k*P)throw Error("year month");}
const ng=z=>{let p=mod(z,J/2n);return p<=D||p>=J/2n-D;};
for(let k=start;k<end;k++){checks.month++;for(let q=0;q<4;q++){const t=k*P+BigInt(q)*P/4n,sm=lerp(solar,mod(t,Y)),lm=lerp(mt,mod(t,A)),lo=lerp(mo,mod(t,A)),dt=t+sm+lm,oldT=t+sm+lo;const g=phase[q];g.n++;const diff=div(dt,DAY)-div(t,DAY);g[diff<0n?"early":diff>0n?"late":"same"]++;g.oldDayDiff+=+(div(dt,DAY)!==div(oldT,DAY));g.oldMaxMinutes=Math.max(g.oldMaxMinutes,Math.abs(num(lm-lo))*1440);checks.phase++;if(mod(t+P,A)!==mod(mod(t,A)+(P-A),A))throw Error("anomaly");checks.anomaly++;
if(q===0||q===2){const z=mod(t,J),zz=mod(t+sm+lm*202n/2573n,J),g=gates[q===0?"new":"full"];const gm=ng(z)&&(q===2||z>J/2n),gf=ng(zz)&&(q===2||zz>J/2n);g.n++;g.near+=+ng(zz);g.yin+=+gf;g.mean+=+gm;g.diff+=+(gm!==gf);if(mod(z+P,J)!==mod(t+P,J))throw Error("join");checks.join++;if(gm!==gf&&examples.length<6)examples.push({k:String(k),q,jdn:String(div(dt,DAY)+offset),mean:num(z),corrected:num(zz)});}
}}
const result={basic,anchor:{winterJDN:2021279,offset:String(offset),winterFraction:num(mod(epoch,DAY)),firstNewJDN:String(div(start*P,DAY)+offset)},constants:{Y:num(Y),P:num(P),A:num(A),J:num(J),D:num(D),chapterLeap:Number((Y-12n*P)/S)},residuals:{forward:residual(a1,r1),retro:residual(a2,r2),old:residual(old,r2),korea:residual(korea,r2)},counts:{months:Number(end-start),years:months.length,leap:months.filter(x=>x===13).length,months12:months.filter(x=>x===12).length},phase,gates,checks,examples};if(result.counts.months!==878||checks.phase!==3512||gates.new.yin!==77||gates.full.yin!==151||result.residuals.retro.some(Boolean))throw Error("regression");return result;
}
console.log(JSON.stringify(run(),null,2));
