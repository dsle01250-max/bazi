// GZ68 independent official Qing Zi-Qi anchor; GZ67 folk-table diagnostic frozen.
const mod=(x,n)=>(x%n+n)%n,wrap=x=>mod(x+180,360)-180;
const Y=365.2425,N=360,A=8194.9623,P=10227.1792,Cnative=P/28,C=365.2575;
const Q0=7*30+17+50/60+14.53/3600,qrate=126.720777/3600,rates={lodges:360/(C*28),cycle:360/P};
const jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),b=y+4800-a,c=m+12*a-3;return d+Math.floor((153*c+2)/5)+365*b+Math.floor(b/4)-Math.floor(b/100)+Math.floor(b/400)-32045};
const ref=jdn(1743,12,22),mf=mod(N*Y+55.0375,60),qf=mod(21*365.24233442+32.12254,60),dates=Array.from({length:61},(_,i)=>ref-30+i),mday=dates.find(j=>mod(j+49,60)===Math.floor(mf)),qday=dates.find(j=>mod(j+49,60)===Math.floor(qf));
const mW=mday+mod(mf,1),qW=qday+mod(qf,1),tq=qday+1-mW;
const rad=Math.PI/180,ra=-10*360/C;
const origin=eps=>Math.atan(Math.tan(ra*rad)*Math.cos(eps*rad))/rad;
const cases=[["no_shift",0],["minus_year",-Y],["minus_year_halfmonth",-Y+29.530593/2]];
function calc(rate,eps){return cases.map(([key,shift])=>{let ph=mod(N*Y+A+tq+shift,P),lon=mod(origin(eps)+ph*rate,360);return {key,shift,ph,lon,res:wrap(lon-Q0)}})}
const result=Object.entries(rates).flatMap(([mode,rate])=>[23,23+29/60,23.5,24].map(eps=>({mode,eps,origin:origin(eps),results:calc(rate,eps)})));
const out={Q0,mf,qf,ref,mday,qday,mW,qW,tq,Cnative,C,daysQing:360/qrate,daysMing:P,ratesArcsec:Object.fromEntries(Object.entries(rates).map(([k,v])=>[k,v*3600])),qingRate:126.720777,diffArcsec: (rates.lodges-qrate)*3600,result};
if(mday!==qday||Math.abs(out.diffArcsec)>0.000001||result.filter(x=>x.eps===23+29/60).some(x=>Math.abs(x.results[0].res)>.02||Math.abs(x.results[2].res)<12))throw Error("GZ68 regression");
console.log(JSON.stringify(out,null,2));