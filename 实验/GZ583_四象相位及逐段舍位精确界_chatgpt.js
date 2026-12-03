// Static frozen-node audit; not a calendrical operator.
const raw=[{"day":1,"j":0,"x":"0","P":0,"A":0},{"day":15,"j":2,"x":"6493802","P":164,"A":30},{"day":28,"j":3,"x":"16172396","P":409,"A":75},{"day":14,"j":1,"x":"22666198","P":562,"A":103},{"day":2,"j":0,"x":"29160000","P":714,"A":131},{"day":16,"j":2,"x":"35653802","P":867,"A":159},{"day":27,"j":3,"x":"45332396","P":1096,"A":201},{"day":13,"j":1,"x":"51826198","P":1232,"A":226},{"day":3,"j":0,"x":"58320000","P":1368,"A":251},{"day":17,"j":2,"x":"64813802","P":1510,"A":277},{"day":26,"j":3,"x":"74492396","P":1707,"A":313},{"day":12,"j":1,"x":"80986198","P":1827,"A":335},{"day":4,"j":0,"x":"87480000","P":1941,"A":356},{"day":18,"j":2,"x":"93973802","P":2061,"A":378},{"day":25,"j":3,"x":"103652396","P":2219,"A":407},{"day":11,"j":1,"x":"110146198","P":2317,"A":425},{"day":5,"j":0,"x":"116640000","P":2405,"A":441},{"day":19,"j":2,"x":"123133802","P":2492,"A":457},{"day":24,"j":3,"x":"132812396","P":2607,"A":478},{"day":10,"j":1,"x":"139306198","P":2677,"A":491},{"day":6,"j":0,"x":"145800000","P":2743,"A":503},{"day":20,"j":2,"x":"152293802","P":2797,"A":513},{"day":23,"j":3,"x":"161972396","P":2863,"A":525},{"day":9,"j":1,"x":"168466198","P":2906,"A":533},{"day":7,"j":0,"x":"174960000","P":2939,"A":539},{"day":21,"j":2,"x":"181453802","P":2961,"A":543},{"day":22,"j":3,"x":"191132396","P":2983,"A":547},{"day":8,"j":1,"x":"197626198","P":2994,"A":549}];
const Q=200873099n,D=29160000n,shift=[0n,30n,27n,56n];
const n=raw.map(a=>({...a,x:BigInt(a.x)+4000n*shift[a.j]}));n.push({day:29,j:4,x:Q,P:2999,A:550});
const lo=a=>BigInt(100*a.P-(a.day===1||a.day===29?0:49)),hi=a=>BigInt(100*a.P+(a.day===1||a.day===29?0:49));
let worstN=null,worstD=1n,worst=null,viol=0,ordered=true,angleBox=true;
for(let i=0;i<n.length;i++){if(i&&n[i].x<=n[i-1].x)ordered=false;if(lo(n[i])*20n<5453n*BigInt(2*n[i].A-1)||hi(n[i])*20n>5453n*BigInt(2*n[i].A+1))angleBox=false;}
for(let i=0;i<n.length;i++)for(let j=i+1;j<n.length;j++)for(let k=j+1;k<n.length;k++){const a=n[i],b=n[j],c=n[k],u=b.x-a.x,v=c.x-b.x,N=lo(a)*v+lo(c)*u-hi(b)*(u+v),den=100n*(u+v);if(N>0n)viol++;if(worstN===null||N*worstD>worstN*den){worstN=N;worstD=den;worst=[a.day,b.day,c.day]}}
const get=d=>raw.find(a=>a.day===d), x=d=>BigInt(get(d).x);
const K1=154n*(x(27)-x(16))-228n*(x(16)-x(2));
const K2=141n*(x(3)-x(27))-273n*(x(17)-x(3));
const phaseN=382n*K2-273n*K1,phaseD=4000n*(382n*141n+273n*154n);
const rN=x(16)-x(2),rD=x(27)-x(2),kN=rD+2n*rN,kD=rD;
const segN=382n*kN-676n*kD,segD=5n*kD+3n*kN;
const gcd=(a,b)=>b===0n?a:gcd(b,a%b),red=(a,b)=>{const g=gcd(a,b);return [String(a/g),String(b/g)]};
const result={shift:shift.map(String),ordered,angleBox,triples:3654,viol,worst,worstGap:Number(worstN)/Number(worstD),phaseLowerBound: red(phaseN,phaseD),phaseLowerBoundNumber:Number(phaseN)/Number(phaseD),segErrorLowerBound:red(segN,segD),segErrorLowerBoundNumber:Number(segN)/Number(segD),nominalQuarterErrors:[0.27475,0.5495,0.82425,0.099]};
console.log(JSON.stringify(result,null,2));
