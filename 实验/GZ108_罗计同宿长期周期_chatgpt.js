// GZ108: conditional same-mansion comparisons, no modern ephemeris.
const groups=[{name:"R5",s:-1,a:[24,22,21,19,17,16,14,13,11,9,8,6]},{name:"R61",s:-1,a:[20,18,17,15,13,12,10,9,7,5,4,3]},{name:"K40",s:1,a:[3,6,9,12,16,19,23,26,29]},{name:"K58",s:1,a:[11,15,18,22,25,28]}];
const wrap=(x,C=360)=>((x+C/2)%C+C)%C-C/2;
const w=[17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10];
console.log("Ch",w.reduce((a,b)=>a+b,0));
for(const C of [360,365.25])console.log({C,R18:C-18*58/3,R93:93*58/3-5*C,K9:9*40.7-C,K62:62*40.7-7*C});
for(const s of [-1,1]){let g=groups.filter(x=>x.s===s);let rates=s===-1?[1.6,58/36,1800/1116,365.25/360*1800/1116,365.25/19/12]:[3.4,40.7/12,2520/744,365.25/360*2520/744,365.25/9/12];console.log(s,rates.map(rate=>{let e=g.flatMap(({a})=>a.slice(1).map((v,i)=>s*(v-a[0])-rate*(i+1)));return{rate,n:e.length,rmse:Math.sqrt(e.reduce((a,b)=>a+b*b,0)/e.length),max:Math.max(...e.map(Math.abs))}}));}
for(const p of [{name:"R5→R61",months:672,actual:-4,rates:[-1.6,-58/36,-1800/1116,-365.25/19/12]},{name:"K40→K58",months:215,actual:8,rates:[3.4,40.7/12,2520/744,365.25/9/12]}])console.log(p.name,p.rates.map(rate=>({rate,variants:[360,365,365.25].map(C=>({C,pred:wrap(p.months*rate,C),err:wrap(p.months*rate-p.actual,C)}))})));
console.log({relativePeriod:360/(58/3+40.7),ideal:1/(5/93+7/62),relativeDrift60:60*(58/3+40.7)-3600});
for(const x of [{year:806,R:177.6,K:291.7,node:175.74,apo:284.67},{year:1113,R:.97,K:181.16,node:359.3,apo:173.5},{year:1268,R:232.3,K:30.3,node:230.7,apo:23.36}])console.log({...x,Rerr:wrap(x.R-x.node),Kapo:wrap(x.K-x.apo),Knode:wrap(x.K-x.node-180),Kopp:wrap(x.K-x.R-180),Kperi:wrap(x.K-x.apo-180)});
