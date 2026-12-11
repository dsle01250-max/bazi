// IR025 transcript-level classifier; NOT a historical ephemeris.
const rows=[{day:2,planet:"Venus",star:"外屏西一",delta:-3,reported:true},{day:4,planet:"Mars",star:"人蛇像十四",delta:-18,reported:true},{day:5,planet:"Mars",star:"人蛇像十三",delta:-65,reported:false},{day:5,planet:"Venus",star:"雙魚像十二",delta:38,reported:true}];
const thresholds=Array.from({length:181},(_,i)=>i).filter(t=>rows.every(r=>(Math.abs(r.delta)<t)===r.reported));
const inclusive=Array.from({length:181},(_,i)=>i).filter(t=>rows.every(r=>(Math.abs(r.delta)<=t)===r.reported));
const scores=[30,38,39,43,60,65,66].map(t=>({t,strict:rows.filter(r=>(Math.abs(r.delta)<t)===r.reported).length}));
const rad=Math.PI/180;
const sphere=(dl,lat1,lat2)=>2*Math.asin(Math.sqrt(Math.sin((lat1-lat2)/120*rad)**2+Math.cos(lat1/60*rad)*Math.cos(lat2/60*rad)*Math.sin(dl/120*rad)**2))/rad*60;
const controls=[0,59,61].map(dl=>({dl,delta:38,latOnly:38<60,coordinateBox:Math.abs(dl)<60&&38<60,sphericalDistance:sphere(dl,38,0),spherical:sphere(dl,38,0)<60}));
const aggregate={categories:[136,41,148],bodies:[196,129],planets:[5,7,16,53,38]};
const assertions=[];
function check(name,ok){assertions.push({name,ok});if(!ok)throw Error(name)}
check("strict interval",thresholds[0]===39&&thresholds.at(-1)===65&&thresholds.length===27);
check("inclusive interval",inclusive[0]===38&&inclusive.at(-1)===64&&inclusive.length===27);
check("one degree",scores.find(x=>x.t===60).strict===4);
check("43 competitor not excluded",scores.find(x=>x.t===43).strict===4);
check("30 competitor fails",scores.find(x=>x.t===30).strict===3);
check("latitude collision",controls[0].spherical&&!controls[1].spherical);
check("box sphere differ",controls[1].coordinateBox&&!controls[1].spherical);
check("longitude gate",controls[2].latOnly&&!controls[2].coordinateBox);
check("category total",aggregate.categories.reduce((a,b)=>a+b)===325);
check("body total",aggregate.bodies.reduce((a,b)=>a+b)===325);
const sum=aggregate.planets.reduce((a,b)=>a+b);
check("published planet subtotal discrepancy",sum===119&&129-sum===10);
const result={rows,thresholds,inclusive,scores,controls,aggregate,planetSubtotal:sum,planetGap:129-sum,firstRunFailedAssertion:"planet count: expected 129, observed 119",assertions,nativeInput:"BLOCKED_NATIVE_INPUT",scope:"published transcription and synthetic controls, not independent historical ephemeris"};

console.log(JSON.stringify(result,null,2));
