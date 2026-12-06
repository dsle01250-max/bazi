import fs from 'node:fs';
function run(old){
 const P=365.255,mod=(x,p=12)=>(x%p+p)%p,bn="子丑寅卯辰巳午未申酉戌亥",w=b=>[0,6].includes(b)?30.438:30.4379,step=(b,n)=>Array.from({length:n},(_,i)=>w(mod(b-i))).reduce((a,b)=>a+b,0),wrap=x=>mod(x+P/2,P)-P/2;
 const anchor=old.examples.find(e=>e.b==="丑").implied;
 const anchors=old.examples.map(e=>{const b=bn.indexOf(e.b),n=mod(1-b),pred=mod(anchor+step(1,n),P);return {b:e.b,observed:e.implied,pred,residual:wrap(e.implied-pred)}});
 const residuals=anchors.map(e=>e.residual),range=Math.max(...residuals)-Math.min(...residuals);
 const dist=old.opposite[0].distance,shift=step(1,7),d=dist*360/P,rad=Math.PI/180,e=23.5*rad,k=Math.cos(e);
 const maxShift=Math.atan((1-k)/(2*Math.sqrt(k)))/rad;
 const counts={total:0,independentEqualsOpp:0,directEqualsOpp:0,ziweiOpp:0,ziweiTotal:0,independentByH:Array(12).fill(0)};
 for(let j=0;j<12;j++)for(let h=0;h<12;h++)for(let l=0;l<12;l++){let c=mod(j+3-h),s=mod(l+h-9),o=mod(c+6);counts.total++;if(s===o){counts.independentEqualsOpp++;counts.independentByH[h]++}if(l===o)counts.directEqualsOpp++}
 for(let m=1;m<=12;m++)for(let h=0;h<12;h++){counts.ziweiTotal++;if(mod(2*h)===6)counts.ziweiOpp++}
 const palace={raw:2*30.438+10*30.4979,parallel:step(1,12),parallelDeclared:365.205,parallelDifference:step(1,12)-365.205,anchors,range,minimax:range/2,duidu:{solarPalace:"丑",targetPalace:"午",conditionalHourByRise:[2,3,4].map(a=>bn[mod(1+a-6)]),distance:dist,sevenPalaceStep:shift,residual:dist-shift}};
 const equatorial={eps:23.5,halfResidualModern:d-180,maxSingleShift:maxShift,maxDoubleShift:2*maxShift,remainingLowerBound:d-180-2*maxShift};
 const checks=[Math.abs(palace.parallel-P)<1e-8,Math.abs(palace.raw-P-.6)<1e-8,Math.abs(palace.parallelDifference-.05)<1e-8,range>0,Math.abs(anchors[3].residual-anchors[4].residual)<1e-8,Math.abs(anchors[5].residual-anchors[6].residual)<1e-8,palace.duidu.residual>2, equatorial.remainingLowerBound>27,counts.total===1728,counts.independentEqualsOpp===144,counts.directEqualsOpp===144,counts.ziweiOpp===24,counts.independentByH.every(x=>x===12)];
 if(checks.some(x=>!x))throw Error(JSON.stringify({checks,palace,equatorial,counts}));return {scope:"Conditional reuse GZ819, independent E1 discrete grids; coarse palace assignment not full historical chart; zero-ecliptic-latitude RA bound with common absolute origin; no inferred historical hour",palace,equatorial,counts,checks};
}
const old=JSON.parse(fs.readFileSync(new URL('../原始证据/GZ819_三辰黄道宿度闭合与斗十九张一对度反证实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
