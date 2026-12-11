// GZ1221_新法月离交食分流与定望迭代及地域视差原例
console.log(JSON.stringify((function run(){
const s=(d,m=0,x=0)=>d*3600+m*60+x;
const sun={table:s(1,37,36),step:s(0,1,16),fraction:s(0,30,48)/3600,printed:s(1,36,57)};
sun.exact=sun.table-sun.step*sun.fraction;sun.rounded=sun.table-Math.round(sun.step*sun.fraction);
const moon={table:s(1,55,7),step:s(0,4,58),printed:s(1,51,20)};
const angle1=sun.printed+moon.printed,angle2=s(3,2,52)+s(0,6,6)+18;
const mean=s(13,43,36),t1=s(20,33,38),t2=s(19,56,30);
const steps=[{angle:angle1,correction:t1-mean,rate:angle1/(t1-mean)*24},{angle:angle2,correction:t2-mean,rate:angle2/(t2-mean)*24}];
const secondText=s(6,12,55),secDiff=t2-mean-secondText;
const eclipses=[{year:1629,place:"顺天",beta:-s(0,8,49),parallax:s(0,17,40),printed:s(0,26,29),radius:s(0,32,4),printedMargin:s(0,5,35)},{year:1629,place:"杭州",beta:-s(0,8,49),parallax:s(0,7,9),printed:s(0,15,58),radius:s(0,32,4)},{year:1631,place:"顺天",beta:s(1,15,22),parallax:s(0,48),printed:s(0,27,22),radius:s(0,32,38),printedMargin:s(0,5,16)},{year:1631,place:"杭州",beta:s(1,15,22),parallax:s(0,44),printed:s(0,31,22),radius:s(0,32,38),textSaysNoEclipse:true}].map(z=>({...z,apparent:z.beta-z.parallax,margin:z.radius-Math.abs(z.beta-z.parallax)}));
const oldTime=s(20,14),moonTime=s(20,4);
const checks={solar:sun.rounded===sun.printed,moonDifference:moon.table-moon.printed===227,firstAngle:angle1===s(3,28,17)&&angle1===s(3,2,52)+s(0,25,25),firstTime:t1-mean===s(6,50,2),secondAngle:angle2===s(3,9,16),secondDiscrepancy:secDiff===-1,iteration: t1-t2===s(0,37,8),rates:Math.abs(steps[0].rate-steps[1].rate)<0.05,localRows:eclipses.every(z=>Math.abs(z.apparent)===z.printed),printedMargins:eclipses.filter(x=>x.printedMargin!==undefined).every(x=>x.margin===x.printedMargin),conflict:eclipses[3].margin===76&&eclipses[3].textSaysNoEclipse,notObservation:oldTime-moonTime===600};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,sun,steps,eclipses}));
return {scope:"Electronic historical text local arithmetic only, not reconstructed upstream tables or measured eclipse. s converts sexagesimal degrees/time; rate computed degrees/day via angle arcsec/time seconds*24. Moon interpolation fraction not independently recovered. Volume65 second sum 1-second difference preserved. Volume66 search excerpt; radius for 1631 inferred only from Beijing printed margin and reused as a conditional constant-radius negative control in Hangzhou; actual local apparent radii or two-dimensional geometry unknown. OCR on alternate PDF not used as primary reading; no visual verification. General table exact sign curve remains unavailable.",sun,moon,angle1,angle2,mean,t1,t2,steps,secondText,secDiff,observedSecant:(t2-t1)/(t1-mean),eclipses,oldTime,moonTime,checks}
})(),null,2));
