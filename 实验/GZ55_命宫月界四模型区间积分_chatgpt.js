// GZ55 V8/Node-compatible; GZ54 frozen continuous proxy, no fitting
const m=(x,n)=>(x%n+n)%n,Y=3867940/10590,L=Y/24,F=10590,E=[0,7347,13568,18064,21460,23530,24287,23530,21460,18064,13367,7347,0,-7347,-13368,-18064,-21460,-23530,-24287,-23530,-21460,-18064,-12368,-7347,0],D=[5.322526409443679,2.2143202013493397,1.3625900212081024,4.809984592889263,6.727196655850708,6.9228445498249584,6.842658220209444,2.069724129727766,.7204363428904625,3.4282525928523753,6.976482812434806,6.7248822048683845],T=E.map((v,i)=>i*L-v/F),cross=D.map((v,k)=>T[2*k]+v),branch="子丑寅卯辰巳午未申酉戌亥";
function idx(t,b){let n=b.findLastIndex(x=>x<=t);return n<0?11:n%12}
let mid=T.filter((_,i)=>i%2===0).slice(0,12),jie=[T[1],T[3],T[5],T[7],T[9],T[11],T[13],T[15],T[17],T[19],T[21],T[23]];let events=[0,Y,...mid,...cross,...jie].sort((a,b)=>a-b).filter((a,i,arr)=>!i||a!==arr[i-1]);let totals={};
for(let i=0;i<events.length-1;i++){let t=(events[i]+events[i+1])/2,dt=events[i+1]-events[i],k=idx(t,mid),a=idx(t,cross),j=idx(t,jie),M=m(1-k,12),A=m(1-a,12),J=m(-j,12);
let models={mid:M,midOffset:m(M+1,12),jie:J,jieOffset:m(J+1,12)};for(let [name,v] of Object.entries(models)){totals[name]??={same:0,offsets:{}};let diff=m(v-A,12);totals[name].same+=diff===0?dt:0;totals[name].offsets[diff]=(totals[name].offsets[diff]||0)+dt}}
let checks={listExample:branch[m(12-3+3-10,12)],workedExample:branch[m(13-3+3-10,12)],sum:D.reduce((a,b)=>a+b),year:Y,totals,allHours:0};
for(let M=0;M<12;M++)for(let h=0;h<12;h++){checks.allHours+=m(M+3-h,12)===m(m(M-h,12)+3,12)}
console.log(JSON.stringify(checks,null,2));
if(checks.allHours!==144||checks.listExample!=="寅"||checks.workedExample!=="卯"||Math.abs(checks.sum-54.121898733549294)>1e-9||Math.abs(totals.mid.same+totals.midOffset.same-Y)>1e-9||Math.abs(totals.jie.same+totals.jieOffset.same-Y)>1e-9)throw Error("GZ55 regression");
