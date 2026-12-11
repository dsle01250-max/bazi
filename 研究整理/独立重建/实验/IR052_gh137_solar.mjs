// IR052: conditional earlier epoch application of inherited GZ1157 HT producer.
// GH137c solar number from unofficial Russian translation of GH1959; new 2026 edition not accessible.
const x={"solar":{"year":[365,14,48],"e":0.041666666666666664,"apogee":[65,30],"htEpoch":[227,40],"almEpoch":[330,45],"epochSeparationDays":154760},"lunar":{"htEpoch":[[82,40],[260,40],[85,17],[230,19]],"almEpoch":[[41,22],[268,49],[354,15],[70,37]],"geometry":{"e":[10,19],"b":[49,41],"r":[5,15],"i":5},"rates":[13.176382215149175,13.064982860060871,13.229350998735423,12.190746936707209],"rh":[11.205111658265242,24.381493873414417,13.064982860060871,0.052968783586248236]}};
const sex=a=>a.reduce((s,v,i)=>s+v/60**i,0),w=x=>((x%360)+360)%360,d=(a,b)=>w(a-b+180)-180,j=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083},rad=Math.PI/180,epoch=j(-323,11,12),T=(y,day)=>j(y,1,day)-epoch;
function calc(p,t){let l=w(sex(p.L)+sex(p.rL)*t),a=w(sex(p.A)+sex(p.rA)*t),P=w(sex(p.ap)+t/36500),k=(l-P)*rad,e=sex(p.e),r=sex(p.r),rho=-e*Math.cos(k)+Math.sqrt(3600-e*e*Math.sin(k)**2),xx=2*e+rho*Math.cos(k)+r*Math.cos(k+a*rad),yy=rho*Math.sin(k)+r*Math.sin(k+a*rad);return{lon:w(P+Math.atan2(yy,xx)/rad),mean:l,anomaly:a,apogee:P,rho}}
function sun(t){let sl=w(sex(x.solar.htEpoch)+360/sex(x.solar.year)*t),k=(sl-sex(x.solar.apogee))*rad;return{mean:sl,true:w(sl-Math.atan2(x.solar.e*Math.sin(k),1+x.solar.e*Math.cos(k))/rad)}}
function phase(t){let [p,D,A,N]=x.lunar.htEpoch.map((v,i)=>w(sex(v)+x.lunar.rh[i]*t)),L=w(D-p),e=sex(x.lunar.geometry.e),b=sex(x.lunar.geometry.b),r=sex(x.lunar.geometry.r),u=D*rad,R=e*Math.cos(u)+Math.sqrt(b*b-e*e*Math.sin(u)**2),c1=Math.atan2(e*Math.sin(u),R+e*Math.cos(u))/rad,c=-Math.atan2(r*Math.sin((A+c1)*rad),R+r*Math.cos((A+c1)*rad))/rad,s=sun(t);return {true:d(w(L+c),s.true),mean:d(L,s.mean)}}

const A=240+13+23/60,C=240+16+35/60,delta=d(C,A);
const n=360/sex(x.solar.year),speedBound=n/(1-x.solar.e);
const t0=j(137,12,4)-epoch;
const eps=23.85*rad;
function daytime(s,lat){const dec=Math.asin(Math.sin(eps)*Math.sin(s*rad));return 2*Math.acos(-Math.tan(lat*rad)*Math.tan(dec))/rad/15;}
const rows=[25.7,31.2].map(lat=>{
 const noonSun=sun(t0).true,day=daytime(noonSun,lat),hour=day/12;
 const start=t0-day/48,end=start+hour/24;
 const sv=sun(start).true,ev=sun(end).true,mv=sun((start+end)/2).true;
 return{latitudeProxy:lat,dayHours:day,seasonalHourMinutes:hour*60,start,end,sunStart:sv,sunMid:mv,sunEnd:ev,solarSpan:d(ev,sv),bound:speedBound*hour/24,errA:d(sv,A),errC:d(sv,C),sameHourUnexplainedLowerBound:delta-speedBound*hour/24};
});
const gapTimeMinDays=delta/speedBound;
const genericTwoHourBound=speedBound*2/24;
const sourceAsc=255;
const termRows=[{id:"ab",sun:A,asc:sourceAsc,ascMinusSun:d(sourceAsc,A)},{id:"c",sun:C,asc:null,ascMinusSun:null}];
const checks={gapArcminutes:Math.abs(delta*60-192)<1e-8,sameZodiac:Math.floor(A/30)===Math.floor(C/30),withinHourCannotExplain:rows.every(v=>v.solarSpan<=v.bound&&v.bound<delta),twoHourCannotExplain:genericTwoHourBound<delta,threeCivilDaysInsufficient:gapTimeMinDays>3,oneCommonCoordinatePairUnderdetermined:termRows.filter(v=>v.asc!==null).length===1};
console.log(JSON.stringify({scope:"conditional test, not original-table reconstruction; two geographic proxies not documented natal site; one common solar longitude only",source:{a:A,c:C,delta,deltaArcminutes:delta*60,sourceAsc},speedBound,gapTimeMinDays,genericTwoHourBound,remainingGapAfterTwoHours:delta-genericTwoHourBound,rows,termRows,checks},null,2));
if(!Object.values(checks).every(Boolean))throw Error("IR052 invariant failed");
