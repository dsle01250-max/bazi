// GZ569 actual V8 experiment consolidated, standalone CLI NOT_RUN.
const U=12030,Y=4393880/U,T=Y/2,L=88+10958/U,M=93+8552/U,f=2320/U,mod=(x,m)=>((x%m)+m)%m,p=(l,x,d)=>x*(2*l-x)/d;
function E(t){let u=mod(t,Y),a=u<T?L:M,b=u<T?M:L,x=u<T?u:u-T;return (u<T?1:-1)*(x<=a?p(a,x,u<T?3294:3659):p(b,T-x,u<T?3659:3294))}
const moon=13+36/100+87.5/10000,velocities=[U*366/(100*3294),U*407/(100*3659)];
console.log({moon,relative:moon-1,velocities,deltaMoon:velocities.map(v=>v-moon),deltaRelative:velocities.map(v=>v-(moon-1)),variant:[L*L/366/100/U,M*M/407/100/U],implicitSpeed:[U*366*100/3294,U*407*100/3659]});
const common=Array.from({length:12},(_,i)=>i*Y/12),actual=[3.855259249000482,30.932678941705674,60.910121767048466,93.6819301442508,126.56672264799565,157.72668770835543,186.82388237678776,216.26420905298943,248.01709139385292,281.2137378594799,313.29044633966566,342.36694359608805];
const inverse=common.map(c=>{let lo=c-4,hi=c+4;for(let k=0;k<60;k++){let x=(lo+hi)/2;if(x+E(x)<c)lo=x;else hi=x}return (lo+hi)/2});inverse[0]=0;
const modes={actual,common,printed:common.map(c=>c+E(c)),inverse,day:actual.map(t=>Math.floor(f+t)-f)};
const label=(a,t)=>{let k=-1;for(let i=0;i<12;i++)if(t>=a[i])k=i;return mod(1-k,12)};
function disagreement(a,b){let edges=[...new Set([0,Y,...a,...b].filter(t=>t>=0&&t<=Y))].sort((x,y)=>x-y),dur=0;for(let i=1;i<edges.length;i++){let t=(edges[i]+edges[i-1])/2;if(label(a,t)!==label(b,t))dur+=edges[i]-edges[i-1]}return dur}
for(let [name,b] of Object.entries(modes)){let dur=disagreement(actual,b),mismatch=0,n=0,rot=0;for(let t=1/48;t<Y;t+=1/24){let h=mod(Math.floor(12*mod(t+f+1/24,1)),12),m1=label(actual,t),m2=label(b,t);n++;if(m1!==m2){mismatch++;for(let g=0;g<12;g++)if(mod(g+m1-h,12)!==mod(g+m2-h,12))rot++}}console.log({name,dur,pct:100*dur/Y,n,mismatch,changedCells:rot,delays:actual.map((t,i)=>t-b[i])})}
for(let [n,a] of Object.entries(modes))for(let [m,b] of Object.entries(modes))if(n<m)console.log({n,m,dur:disagreement(a,b)});
for(let K of [1203,1303]){let total=0,nonmono=0,max=0;for(let s=0;s<U;s++){let h=Math.floor(2*s/2005),r=2*s%2005,v=5*r/K,unwrapped=h*100/12+v,ideal=s*100/U;max=Math.max(max,Math.abs(unwrapped-ideal));if(s>0&&unwrapped<total)nonmono++;total=unwrapped}console.log({K,perChen:10025/K,perDay:12*10025/K,maxKerror:max,nonmono,examples:actual.map(t=>{let s=mod(t+f,1)*U,h=Math.floor(2*s/2005),r=2*s-h*2005;return {h,k:Math.floor(5*r/K),rem:5*r%K}})})}
let t=(actual[2]+common[2])/2,h=mod(Math.floor(12*mod(t+f+1/24,1)),12),m1=label(actual,t),m2=label(common,t);console.log({example:{t,h,m1,m2,clock:mod(t+f,1)*24,actualPlate:Array.from({length:12},(_,g)=>mod(g+m1-h,12)),commonPlate:Array.from({length:12},(_,g)=>mod(g+m2-h,12))}});
