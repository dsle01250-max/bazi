import {readFileSync} from 'node:fs';
function run(old){
let checks=0;const check=x=>{if(!x)throw Error("check "+checks);checks++};
const mod=(x,m)=>(x%m+m)%m, date=d=>new Date((d-2440588)*86400000).toISOString().slice(0,10),jd=(y,m,d)=>Date.UTC(y,m-1,d)/86400000+2440588;
const A=old.anchor;check(A===jd(1796,12,21));
const rad=Math.PI/180,lon=j=>{let D=j-2451545,g=mod(357.529+0.98560028*D,360),q=mod(280.459+0.98564736*D,360);return mod(q+1.915*Math.sin(g*rad)+0.020*Math.sin(2*g*rad),360)};
function solar(y,m,d,L){let c=jd(y,m,d)-.5,lo=c-5,hi=c+5;const f=x=>mod(lon(x)-L+180,360)-180;check(f(lo)<0&&f(hi)>0);for(let i=0;i<45;i++){let mid=(lo+hi)/2;if(f(mid)<0)lo=mid;else hi=mid}return (lo+hi)/2}
let terms=[];for(let y=1797;y<=1899;y++){for(let winter of [false,true]){let t=winter?solar(y,12,21,270):solar(y,6,21,90),small=winter?solar(y,11,22,240):solar(y,5,21,60),large=winter?solar(y+1,1,20,300):solar(y,7,23,120);terms.push({y,winter,t,small,large})}}
function sim(model,guard,zone=8){let cur=A,rows=[];for(let [i,t] of terms.entries()){let sol,small,big;if(model==="mean"){sol=Math.floor(A+(i+1)*365.25/2);small=sol-30;big=sol+30}else{let civil=j=>Math.floor(j+.5+zone/24);sol=civil(t.t);small=civil(t.small);big=civil(t.large)}
let early=cur+180,late=early+60,need=early<small-guard,allow=late<big,leap=need&&allow;cur=leap?late:early;check(mod(cur-A,60)===0);rows.push({y:t.y,winter:t.winter,sol:date(sol),small:date(small),big:date(big),early:date(early),late:date(late),start:date(cur),delta:cur-sol,leap,need,allow,earlyMargin:early-small,lateMargin:late-big})}
let leaps=rows.filter(x=>x.leap);return {model,guard,zone,leaps:leaps.map(x=>({y:x.y,winter:x.winter,sol:x.sol,early:x.early,start:x.start,delta:x.delta,earlyMargin:x.earlyMargin,lateMargin:x.lateMargin})),count:leaps.length,winter:leaps.filter(x=>x.winter).length,summer:leaps.filter(x=>!x.winter).length,final:rows[rows.length-1],maxAbs:Math.max(...rows.map(x=>Math.abs(x.delta))),rows}}
let sims=[sim("mean",0),sim("mean",1),sim("solar",0,8),sim("solar",1,8),sim("solar",1,7.76),sim("solar",1,0)];
let anchorApprox=solar(1796,12,21,270),end=terms[terms.length-1].t,span=end-anchorApprox;
const known=[{y:1807,d:22,h:17+1/60+12/3600},{y:1819,d:22,h:15+2/60+9/3600},{y:1899,d:22,h:56/60+15/3600}].map(x=>{let t=terms.find(v=>v.y===x.y&&v.winter).t;return {y:x.y,reference:jd(x.y,12,x.d)-.5+x.h/24,approx:t,deltaMinutes:(t-(jd(x.y,12,x.d)-.5+x.h/24))*1440}});
let arr=old.rows.slice(0,90).map(z=>({i:z.d,c:z.center===5}));check(arr.filter(z=>z.c).length===18);
let stable=arr.filter(x=>!x.c).concat(arr.filter(x=>x.c)), inv=0;for(let i=0;i<90;i++)for(let j=i+1;j<90;j++)if(stable[i].i>stable[j].i)inv++;check(inv===648);
let col=[];for(let c of [1,2,3,4,5,6,7,8,0,9])for(let q=0;q<9;q++)col.push(q*10+c);check(new Set(col).size===90);check(col.slice(72).every(i=>arr[i].c));let colInv=0;for(let i=0;i<90;i++)for(let j=i+1;j<90;j++)if(col[i]>col[j])colInv++;
let mask=arr.map(z=>+z.c),edges=mask.filter((v,i)=>v!==mask[(i+1)%90]).length;check(edges===18);
let best=[];for(let k=0;k<90;k++)if(k%2&&k%3&&k%5){for(let o=0;o<90;o++){let n=0;for(let i=0;i<90;i++)if(arr[i].c&&mod(k*i+o,90)>=72)n++;best.push({k,o,n})}}let max=Math.max(...best.map(x=>x.n));check(max<18);
return {scope:"Approximate apparent solar longitude USNO formula extrapolated to 1796–1899, not native Qing ephemeris. +8 or +7.76 hours civil proxy, no delta-T correction; guard0/1 conditional readings of source. Mean model anchored civil day, not actual terms. Source threshold early < small minus guard AND late < big. Stable partition and affine permutations diagnostic only.",checks,anchor:A,anchorApprox,span,meanExcess:103*5.25,solarExcess:span-103*360,known,sims,reorder:{stable:stable.map(x=>x.i),col,inv,colInv,edges,maxAffine:max,affineWitness:best.filter(x=>x.n===max).slice(0,16),numAffine:best.length}};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],'utf8')))));
