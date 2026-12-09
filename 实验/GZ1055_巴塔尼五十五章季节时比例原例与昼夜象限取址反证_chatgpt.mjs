const run = function run(){
 const A=1673,O=1152,S=2194,d=A-O,rounders={floor:(n,b)=>Math.floor(n/b),ceil:(n,b)=>Math.ceil(n/b),nearestUp:(n,b)=>Math.floor((2*n+b)/(2*b)),nearestDown:(n,b)=>Math.ceil((2*n-b)/(2*b)),nearestEven:(n,b)=>{let q=Math.floor(n/b),r=n%b;return 2*r===b?q+q%2:Math.round(n/b)}};
 const observed=[{h:2,v:174},{h:3,v:260},{h:6,v:521}],rounding=Object.entries(rounders).map(([name,fn])=>({name,pred:observed.map(x=>fn(d*x.h,6)),matches:observed.filter(x=>fn(d*x.h,6)===x.v).length}));
 const rad=Math.PI/180,e=23+35/60;function geom(l,p){let a=l===360?360:(Math.atan2(Math.cos(e*rad)*Math.sin(l*rad),Math.cos(l*rad))/rad+360)%360;let dec=Math.asin(Math.sin(e*rad)*Math.sin(l*rad));return {a,g:Math.asin(Math.tan(p*rad)*Math.tan(dec))/rad}}
 const rows=[],checks=[];function ck(n,v){if(!v)throw Error(n);checks.push(n)}
 for(const p of [0,20,35,45,55]){let maxDay=0,maxNight=0,maxEq=0,roleErrors=0,pairError=0,maxPairErr=0,counts=0;let details=[];
 for(let k=0;k<12;k++){const a=geom(k*30,p),b=geom((k+1)*30,p),da=b.a-a.a,dg=b.g-a.g;for(let h=0;h<=6;h++){let u=h/6;
 for(let side of [-1,1]){ // east and west; use centered upper/lower meridian for temporal arcs
 let day1=a.a+side*u*(90+a.g),day2=b.a+side*u*(90+b.g),night1=a.a+180-side*u*(90-a.g),night2=b.a+180-side*u*(90-b.g);
 let dDay=day2-day1,dNight=night2-night1,pred=da+side*u*dg;pairError=Math.max(pairError,Math.abs(dDay-pred),Math.abs(dNight-pred));maxDay=Math.max(maxDay,Math.abs(side*u*a.g));maxNight=Math.max(maxNight,Math.abs(side*u*a.g));
 let fixed=da,err=Math.abs(dDay-fixed);maxEq=Math.max(maxEq,err);if(err>1/60)roleErrors++;maxPairErr=Math.max(maxPairErr,Math.abs(dDay-dNight));counts++;details.push({k,h,side,da,dg,day:dDay,night:dNight,pred,fixed,err});
 }}}
 ck("paired quadrant formula phi="+p,pairError<1e-10&&maxPairErr<1e-10);rows.push({p,counts,maxDay,maxNight,maxEq,roleErrors,pairError,details})}
 ck("native exact symmetry",S-A===d&&d===521);ck("exact example errors arcseconds",174*6-d*2===2&&260*6-d*3===-3);ck("two rounding modes remain",rounding.filter(x=>x.matches===3).map(x=>x.name).join(",")==="nearestDown,nearestEven");ck("equator equal-hour null",rows[0].roleErrors===0);ck("nonzero latitude differences",rows.slice(1).every(x=>x.roleErrors>0));
 return {scope:"Native Aries source example and independent conditional role-algebra test on 12 sign-boundary pairs, seven temporal-hour fractions, two sides, five latitudes; ε23°35′ from earlier GZ478, not fit. Compare equal equinoctial hour displacement baseline versus same temporal-hour position; no historical prediction.",A,O,S,d,observed,rounding,rows,checks};
};
console.log(JSON.stringify(run(),null,2));
