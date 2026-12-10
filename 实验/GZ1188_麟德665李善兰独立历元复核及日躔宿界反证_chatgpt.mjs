import {readFileSync} from 'node:fs';
function calc(x){
const D=1340,H=670,q=489428/D/24,W=x.winterFromMoon;
const M0=722,M1=1340,h0=W+q,h1=W+2*q,g0=h0-M0/D,g1=h1-M1/D,n=g1-g0;
const table=[["斗",24+328/D],["牛",7],["女",11],["虚",10],["危",16],["室",18],["壁",10],["奎",17],["娄",13],["胃",15],["昴",11],["毕",16],["觜",2],["参",9],["井",30],["鬼",4],["柳",14],["星",7],["张",17],["翼",19],["轸",18],["角",13],["亢",10],["氐",16],["房",5],["心",5],["尾",18],["箕",10]];
const C=table.reduce((a,b)=>a+b[1],0);
const label=v=>{v=(v%C+C)%C;for(const [name,w] of table){if(v<w)return {name,deg:v};v-=w;}throw Error("boundary")};
const models=[
 {id:"endpoint-linear",msg:t=>M0+618*(t-g0)/n},
 {id:"endpoint-quadratic-Li-inspired",msg:t=>{let u=(t-g0)/n;return M0+670*u-52*u*u}},
 {id:"Li-11-over-10 continuous-rate diagnostic",msg:t=>{let a=t-g0,k=1.1/16;return M0+670*k*a-52*k*k*a*a}},
 {id:"literal-12/16 daily-rate diagnostic",msg:t=>{let a=t-g0,k=1/16;return M0+670*k*a-52*k*k*a*a}}
];
const common=x.saturn.commonFromMoon;
const rows=models.map(m=>{
let msg=m.msg(common),fixed=common-msg/D,mid=Math.floor(fixed)+1,sun=t=>12+t-W+m.msg(t)/D;
let sat=sun(fixed)-17+(mid-fixed)*80.5/H;
return {id:m.id,msgAtCommon:msg,fix:fixed,mid,solarAtFixed:sun(fixed),solarAtMid:sun(mid),saturnAtMid:sat,sunMansion:label(sun(mid)),saturnMansion:label(sat),endpointResidual:m.msg(g1)-M1,atSmallCold:sun(g0),atGreatCold:sun(g1),solarDistanceFromNiuNuBoundary:sun(mid)-(31+328/D)};
});
const monthDay=Number(x.meanMoonDay);
const check={liEpoch:x.A==="132087318068",liWinterDay:x.winterDay==="98572625",liWinterRem:x.winterRemainder==="568",liMoonDay:monthDay%60===41,liMoonRem:x.meanMoonRemainder==="382",nativeCircle:Math.abs(C-(365+328/D))<1e-10,endpoint0:rows.every(r=>Math.abs(r.atSmallCold-(12+q))<1e-10),endpoint1:rows.slice(0,2).every(r=>Math.abs(r.atGreatCold-(12+2*q))<1e-10),sameNight:rows.every(r=>r.mid===43),saturnMansionInvariant:rows.every(r=>r.saturnMansion.name==="斗"),solarBoundaryWitness:rows.map(r=>r.sunMansion.name).join()==="牛,牛,女,牛",mercuryGas:Math.floor(x.mercury.nextMorningFromWinter/q)===4,diagnosticNonclosure:rows.slice(2).every(r=>Math.abs(r.endpointResidual)>1)};
if(!Object.values(check).every(Boolean))throw Error(JSON.stringify({check,rows,C,q,g0,g1}));
return {scope:"endpoint-respecting interpolation candidates, not claimed exact Linde native daily rates; no absolute JDN, no moon; raw diagnostic slopes not independent historical methods; midnight labels relative to mean moon midnight",q,W,h0,h1,g0,g1,n,C,table,rows,mercuryNextMeanGasIndex:4,mercuryNextMeanGas:"启蛰",check,failedInitialAssertion:"all models Sun=牛 failed; retained as boundary counterexample; not counted as pass"};
}
console.log(JSON.stringify(calc(JSON.parse(readFileSync(process.argv[2]||"原始证据/GZ1187_麟德665五星原生平见与半总夜半接口实际输出_chatgpt.json",'utf8'))),null,2));
