// GZ74: finite time encoding and exact Gregorian date collisions.
// HKO solar-term days are source inputs; samples avoid the boundary day.
// No modern ephemeris is assumed. GZ66 rates only as continuous-model counterexample.
const mod=(a,b)=>(a%b+b)%b,wrap=a=>mod(a+180,360)-180;
const s="甲乙丙丁戊己庚辛壬癸",b="子丑寅卯辰巳午未申酉戌亥";
const gz=i=>s[mod(i,10)]+b[mod(i,12)];
function jdn(y,m,d){let a=Math.floor((14-m)/12),z=y+4800-a,c=m+12*a-3;return d+Math.floor((153*c+2)/5)+365*z+Math.floor(z/4)-Math.floor(z/100)+Math.floor(z/400)-32045}
function pillars(y,mon,d,solarYear,m,h=6){let j=jdn(y,mon,d),Y=solarYear-4,D=mod(j+49,60);return {date:[y,mon,d],j,year:gz(Y),month:s[mod(2*Y+m+2,10)]+b[mod(m+2,12)],day:gz(D),hour:s[mod(2*D+h,10)]+b[h],solarYear,m,h}}
const boundaries=[[2018,2,3,2017,11,2017],[2018,2,5,2018,0,2017],[2018,2,15,2018,0,2017],[2018,2,17,2018,0,2018]].map(([y,m,d,sy,k,ly])=>({...pillars(y,m,d,sy,k),lunarYear:gz(ly-4)}));
const pairs=[[[1958,2,24,1958,0],[2018,2,9,2018,0]],[[1958,3,22,1958,1],[2018,3,7,2018,1]]].map(xs=>{let p=xs.map(x=>pillars(...x)),dt=p[1].j-p[0].j;return {p,dt,match:["year","month","day","hour"].every(k=>p[0][k]===p[1][k]),phase:{sunMean:wrap(dt*360/365.2425),node:wrap(-dt*360/6793.4432),apogee:wrap(dt*360/3231.9684),zi:wrap(dt*360/10227.1792)},table:p.map(x=>{let y=x.solarYear-806,t=12*y+x.m,q=Math.floor(t/744),r=mod(t,744);return {y,rahu:12*mod(y,93)+x.m,ketuFixed:r,ketuLinear:mod(r+q,744),ketuRow:r-r%12+mod(r%12+q,12),q}})}});
const monthSet=new Set(),yearMonthSet=new Set(),tupleSet=new Set();for(let y=0;y<60;y++)for(let m=0;m<12;m++){let M=s[mod(2*y+m+2,10)]+b[mod(m+2,12)];monthSet.add(M);yearMonthSet.add(gz(y)+M);for(let d=0;d<60;d++)for(let h=0;h<12;h++)tupleSet.add(gz(y)+M+gz(d)+s[mod(2*d+h,10)]+b[h])}
const out={boundaries,pairs,monthStates:monthSet.size,yearMonthStates:yearMonthSet.size,fourPillarUpperBound:tupleSet.size,independentHourStates:12,naive:60**4};
if(pairs.some(x=>!x.match||x.dt!==21900)||tupleSet.size!==518400||monthSet.size!==60)throw Error("GZ74 regression");console.log(JSON.stringify(out,null,2));