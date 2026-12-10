function run(){
const raw=[198,232,290,351,260,358],base=[1670,1795,1935],r=Math.PI/180;
const F=(l,p,e)=>Math.atan2(Math.cos(e*r)*Math.sin(l*r),Math.cos(l*r))/r-Math.asin(Math.tan(p*r)*Math.tan(Math.asin(Math.sin(e*r)*Math.sin(l*r))))/r;
const pred=(p,e)=>raw.map((_,i)=>10*(F((i+1)*30,p,e)-F(i*30,p,e)));
const pair=base.map((b,i)=>({i:i+1,obs:raw[i]+raw[5-i],expected:b/3,res:raw[i]+raw[5-i]-b/3}));
const candidates=[260,360,366,371].map(v=>{let a=raw.slice();a[4]=v;let p=pred(35,24);return {v,sum:a.reduce((s,x)=>s+x,0),full:2*a.reduce((s,x)=>s+x,0),pair:a.slice(0,3).map((x,i)=>x+a[5-i]-base[i]/3),res:a.map((x,i)=>x-p[i]),mae:a.reduce((s,x,i)=>s+Math.abs(x-p[i]),0)/6}});
const pp=pred(35,24);
const fit=[];for(let i of [0,1,2,3,5]){let lo=0,hi=60;const asc=pred(0,24)[i]<pred(60,24)[i];for(let j=0;j<60;j++){let m=(lo+hi)/2;if((pred(m,24)[i]<raw[i])===asc)lo=m;else hi=m;}let p=(lo+hi)/2;fit.push({i:i+1,p,pred5:pred(p,24)[4]});}
const checks=[raw.reduce((s,x)=>s+x,0)===1689,Math.abs(pair[1].res)>100,Math.abs(pair[0].res)<1,Math.abs(pair[2].res)===4,Math.abs(pp.reduce((s,x)=>s+x,0)-1800)<1e-8,candidates.at(-1).sum===1800,fit.every(x=>x.p>30&&x.p<40),candidates[2].mae<candidates[0].mae];return {raw,base,pair,pp,candidates,fit,checks,passed:checks.filter(Boolean).length}
}
const out=run();if(out.passed!==8)throw Error("assertions");console.log(JSON.stringify(out,null,2));
