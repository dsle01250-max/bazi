// GZ515 actual V8 equivalent. Modern diagnostic, not a historical reconstruction.
const data={木:{t:[242.74193653603615,260.1795173094012,335.62302796079206,368.88002796079206,395.88002796079206,436.75852796079204,477.140267960792,504.140267960792,537.427237960792,620.7013013895154,638.0054682880291],l:[241.07987178657356,244.42814602675625,255.62302796079206,259.38002796079206,259.38002796079206,253.50852796079204,247.64026796079204,247.64026796079204,250.92723796079204,267.50625064653667,270.94599069260136]},土:{t:[250.98807081335121,270.2036348765929,333.37789226674914,352.39123226674917,389.39123226674917,438.46245226674915,487.5286722667492,524.5286722667491,543.5397122667492,610.2436145896838,629.4836698122037],l:[249.05716797780744,251.1622023060289,257.4928922667492,258.3862322667492,258.3862322667492,255.34245226674918,252.29867226674918,252.29867226674918,253.18971226674918,260.04565749904265,262.1706258267598]}};
for(let [star,{t,l}] of Object.entries(data)){
let T=t.slice(1).map((x,i)=>x-t[i]),A=l.slice(1).map((x,i)=>x-l[i]),a=A.map((x,i)=>x/T[i]),m=a.map(Math.abs);
let speeds=Array(11).fill(null);speeds[3]=speeds[4]=speeds[6]=speeds[7]=0;for(let i=2;i>=0;i--)speeds[i]=2*a[i]-speeds[i+1];for(let i=7;i<10;i++)speeds[i+1]=2*a[i]-speeds[i];let peaks=[2*a[4],2*a[5]],p=2*(A[4]+A[5])/(T[4]+T[5]);speeds[5]=p;
let residual=A.map((x,i)=>T[i]*(speeds[i]+speeds[i+1])/2-x);
let c=A.map((x,i)=>6*(a[i]-(speeds[i]+speeds[i+1])/2));
let maxErr=0,signfail=0,staticFail=0;
for(let i=0;i<10;i++){const u=speeds[i],v=speeds[i+1],k=c[i];function integ(z){return T[i]*(u*z+(v-u)*z*z/2+k*(z*z/2-z*z*z/3))}
for(let j=0;j<=100;j++){let z=j/100,w=u+(v-u)*z+k*z*(1-z);if(A[i]!==0&&Math.sign(A[i])*w< -1e-12)signfail++;if(A[i]===0&&Math.abs(w)>1e-12)staticFail++}
let days=[0,...Array.from({length:Math.ceil(T[i])},(_,j)=>j+1).filter(x=>x<T[i]),T[i]],sum=0;for(let j=1;j<days.length;j++)sum+=integ(days[j]/T[i])-integ(days[j-1]/T[i]);maxErr=Math.max(maxErr,Math.abs(sum-A[i]));}
let grid=[];for(let off of [0,.25,.5,.75]){let ints=t.map(x=>Math.floor(x+off));grid.push({offset:off,counts:ints.slice(1).map((x,i)=>x-ints[i]),sum:ints.at(-1)-ints[0]})}
console.log({star,means:a,peakMismatch:peaks[0]-peaks[1],peakCandidates:peaks,sharedPeak:p,continuousRates:speeds,residual,quadraticBump:c,signfail,staticFail,maxErr,grid,cycleLength:t.at(-1)-t[0]});
}
let count=0,wrong=0,max=0,wrongMax=0;for(let N=2;N<=100;N++)for(let a of [-.2,-.1,0,.1,.2])for(let h of [-.05,-.01,0,.01,.05]){let u=a-h,v=a+h,d=(v-u)/(N-1),dwrong=(v-u)/N;let x=Array.from({length:N},(_,i)=>u+i*d).reduce((p,q)=>p+q,0),y=Array.from({length:N},(_,i)=>u+i*dwrong).reduce((p,q)=>p+q,0);count++;max=Math.max(max,Math.abs(x-N*a));wrong+=Math.abs(y-N*a)>1e-10;wrongMax=Math.max(wrongMax,Math.abs(y-N*a))}
console.log({count,max,wrong,wrongMax});if(count!==2475||wrong!==1980||max>1e-10)throw Error("unexpected");
// grid offsets only test an unknown civil-day origin; not claim ancient local midnight.
