// GZ1213_康熙九年罗计旬表同移不变量与标签制度门控; actual V8 function, frozen GZ1212 fit
console.log(JSON.stringify((function run(fit){
const rows=[[1,1,8,56,7,34,7,36],[1,11,9,9,7,47,8,42],[1,21,5,27,4,5,9,49],[2,1,6,52,5,30,10,56],[2,11,7,41,6,19,12,3],[2,21,3,56,2,34,13,10]].map(([month,day,rd,rm,kd,km,ad,am],i)=>({month,day,t:i*10,rahuMansion:"奎",rahu:60*rd+rm,ketuMansion:"角",ketu:60*kd+km,apogeeMansion:"张",apogee:60*ad+am}));
const offset=rows[0].rahu-rows[0].ketu;
const paired=rows.map(r=>({...r,difference:r.rahu-r.ketu,residual:r.rahu-r.ketu-offset}));
const increments=rows.slice(1).map((r,i)=>({t:r.t,rahu:r.rahu-rows[i].rahu,ketu:r.ketu-rows[i].ketu,apogee:r.apogee-rows[i].apogee}));
const slope=(rows.at(-1).rahu-rows[0].rahu)/50;
const fitResidual=rows.map(r=>r.rahu-rows[0].rahu-slope*r.t);
const apsisResidual=rows.map(r=>r.apogee-rows[0].apogee-(rows.at(-1).apogee-rows[0].apogee)*r.t/50);
const angles=[0,30,90,150,180,210,270,330];
const phase=angles.map(d=>({relativeToAsc:d,relativeToDesc:(d+180)%360,latitudeSign:d===0||d===180?0:d<180?1:-1,wrongConventionSign:d===0||d===180?0:d<180?-1:1}));
const checks={count:rows.length===6,offset:offset===82,heldout:paired.slice(1).every(r=>r.residual===0),pairedDelta:increments.every(r=>r.rahu===r.ketu),nonuniform:increments.some(r=>r.rahu>0)&&increments.some(r=>r.rahu<0),slope:slope===-6,maximum:Math.max(...fitResidual.map(Math.abs))===165,apsis:increments.map(r=>r.apogee).join(",")==="66,67,67,67,67",apsisLinear:Math.max(...apsisResidual.map(Math.abs))<1,latitude:phase.filter(r=>r.latitudeSign!==0).every(r=>r.latitudeSign===-r.wrongConventionSign),freeze:fit.牛===-30&&fit.女===431};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,rows,increments,apsisResidual,fitResidual}));
return {scope:"Native Kangxi 9 printed first six decade rows page index 42 (single reader). Same mansion labels within the six entries. Constant displayed offsets do not alone establish physical antipodality, which comes from separate historical definition; no independent modern ephemeris. Linear fit is endpoint contrast, not mean node estimator. Apsis is book's 月孛, not uniquely verified physical apogee. Latitude signs idealized under same longitude, exact opposition and fixed inclination. Frozen Ox/Girl origins not refitted; independent planets unresolved due image resolution.",fit,paired,offset,increments,slope,fitResidual,apsisResidual,phase,checks}})({"牛":-30,"女":431}),null,2));
