function run(){
const mod=(x,n=360)=>(x%n+n)%n,Y=365.2422,U=365.25/360,e=.0167,peri=282.9,rad=Math.PI/180;
function mean(l){const v=mod(l-peri)*rad,E=Math.atan2(Math.sqrt(1-e*e)*Math.sin(v),e+Math.cos(v));return mod((E-e*Math.sin(E))/rad)}
const time=(l,d,s)=>mod(s*(mean(l+s*d)-mean(l)))*Y/360;
const dist=(l,o,s)=>mod(s*(o-l),30);
let same=[],shift=[],mixed=[],sign={},examples=[];
for(let i=0;i<1440;i++){let l=(i+.5)/4;for(let s of [1,-1]){let dj=dist(l,15,s),dq=dist(l,0,s),tj=time(l,dj,s),tq=time(l,dq,s);same.push(U*dj/3-tj/3);shift.push((tq-tj)/3);mixed.push(U*dq/3-tj/3);let k=Math.sign(tq-tj);sign[k]=(sign[k]||0)+1;}}
const stats=a=>({n:a.length,min:Math.min(...a),max:Math.max(...a),mae:a.reduce((s,x)=>s+Math.abs(x),0)/a.length,rms:Math.sqrt(a.reduce((s,x)=>s+x*x,0)/a.length)});
for(let l of [0.125,90.125,180.125,270.125]){let j=dist(l,15,1),q=dist(l,0,1);examples.push({l,j,q,bazi:time(l,j,1)/3,qi:time(l,q,1)/3})}
const obs=[[42,0],[43,1],[44,2],[45,3],[46,4],[47,5],[48,6],[50,8],[51,9],[52,10],[53,11],[54,0],[55,1],[56,2],[40,7]];
const fit=(a,o)=>obs.filter(([age,z])=>mod(a*(age-1)+o,12)===z).length;
let all=[];for(let a of [-1,1])for(let o=0;o<12;o++)all.push({a,o,n:fit(a,o)});all.sort((a,b)=>b.n-a.n);
let inferred=obs.map(([a,z])=>({age:a,z,offset:mod(z-a+1,12),fixedNatal:mod(7+a-1,12)}));
const H=(y,b)=>mod(2*y+2+mod(b-2,12),10),F="火孛木金土月水炁計羅";let stem={total:0,same:0,valid:0};for(let y=0;y<10;y++)for(let j=0;j<12;j++)for(let a=0;a<2;a++){let B=j+2,S=mod(2-B-a,12),m=H(y,B),p=H(y,S);stem.total++;stem.same+=+(F[m]===F[p]);stem.valid+=+(mod(p,2)===mod(S,2))}
return {same:stats(same),shift:stats(shift),mixed:stats(mixed),sign,examples,annual:{n:obs.length,fit:all.slice(0,3),natalFit:fit(1,7),inferred},stem}}
console.log(JSON.stringify(run(),null,2));
