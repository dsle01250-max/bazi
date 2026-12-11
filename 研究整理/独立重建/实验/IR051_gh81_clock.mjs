// IR051: GZ1157 exact inherited producer functions; no target fitting.
const x={"solar":{"year":[365,14,48],"e":0.041666666666666664,"apogee":[65,30],"htEpoch":[227,40],"almEpoch":[330,45],"epochSeparationDays":154760},"lunar":{"htEpoch":[[82,40],[260,40],[85,17],[230,19]],"almEpoch":[[41,22],[268,49],[354,15],[70,37]],"geometry":{"e":[10,19],"b":[49,41],"r":[5,15],"i":5},"rates":[13.176382215149175,13.064982860060871,13.229350998735423,12.190746936707209],"rh":[11.205111658265242,24.381493873414417,13.064982860060871,0.052968783586248236]}};
const sex=a=>a.reduce((s,v,i)=>s+v/60**i,0),w=x=>((x%360)+360)%360,d=(a,b)=>w(a-b+180)-180,j=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083},rad=Math.PI/180,epoch=j(-323,11,12),T=(y,day)=>j(y,1,day)-epoch;
function calc(p,t){let l=w(sex(p.L)+sex(p.rL)*t),a=w(sex(p.A)+sex(p.rA)*t),P=w(sex(p.ap)+t/36500),k=(l-P)*rad,e=sex(p.e),r=sex(p.r),rho=-e*Math.cos(k)+Math.sqrt(3600-e*e*Math.sin(k)**2),xx=2*e+rho*Math.cos(k)+r*Math.cos(k+a*rad),yy=rho*Math.sin(k)+r*Math.sin(k+a*rad);return{lon:w(P+Math.atan2(yy,xx)/rad),mean:l,anomaly:a,apogee:P,rho}}
function sun(t){let sl=w(sex(x.solar.htEpoch)+360/sex(x.solar.year)*t),k=(sl-sex(x.solar.apogee))*rad;return{mean:sl,true:w(sl-Math.atan2(x.solar.e*Math.sin(k),1+x.solar.e*Math.cos(k))/rad)}}
function phase(t){let [p,D,A,N]=x.lunar.htEpoch.map((v,i)=>w(sex(v)+x.lunar.rh[i]*t)),L=w(D-p),e=sex(x.lunar.geometry.e),b=sex(x.lunar.geometry.b),r=sex(x.lunar.geometry.r),u=D*rad,R=e*Math.cos(u)+Math.sqrt(b*b-e*e*Math.sin(u)**2),c1=Math.atan2(e*Math.sin(u),R+e*Math.cos(u))/rad,c=-Math.atan2(r*Math.sin((A+c1)*rad),R+r*Math.cos((A+c1)*rad))/rad,s=sun(t);return {true:d(w(L+c),s.true),mean:d(L,s.mean)}}

const phi=27.78*rad,eps=23.85*rad,targets={sun:14+3/60,moon:43,asc:228};
function oa(l){let z=l*rad,dec=Math.asin(Math.sin(eps)*Math.sin(z));return w(Math.atan2(Math.cos(eps)*Math.sin(z),Math.cos(z))/rad-Math.asin(Math.tan(phi)*Math.tan(dec))/rad)}
function inverse(v){let lo=0,hi=360;for(let k=0;k<55;k++){let m=(lo+hi)/2;if(oa(m)<v)lo=m;else hi=m}return (lo+hi)/2}
function night(s){let dec=Math.asin(Math.sin(eps)*Math.sin(s*rad));return 24-2*Math.acos(-Math.tan(phi)*Math.tan(dec))/rad/15}
function newMoon(t){let a=t-32,found=[];for(let z=0;z<32;z++){let l=a+z,h=l+1,p=phase(l).true,q=phase(h).true;if(p<=0&&q>0&&q-p<30){for(let k=0;k<45;k++){let m=(l+h)/2;if(phase(m).true>0)h=m;else l=m}found.push((l+h)/2)}}return found.at(-1)}
const rows=[];
for(const day of [[81,3,31],[81,4,1]]){
 let t0=j(...day)-epoch;
 for(const origin of ['HT_produced','source_sun_conditioned']){
 const s0=origin==='HT_produced'?sun(t0).true:targets.sun,n=night(s0);
 const set=12+(24-n)/2;
 const tend=t0+(set+3*n/12-12)/24;
 const age=tend-newMoon(tend);
 for(const mode of ['start','mid','end','lunar_clock']){
 const k=mode==='start'?2:mode==='mid'?2.5:mode==='end'?3:3-age/15;
 const t=t0+(set+k*n/12-12)/24;
 const sol=sun(t).true,mo=w(sol+phase(t).true),anchor=origin==='HT_produced'?sol:targets.sun;
 const asc=inverse(w(oa(w(anchor+180))+k*n/12*15));
 const sunErr=d(sol,targets.sun),moonErr=d(mo,targets.moon),ascErr=d(asc,targets.asc);
 const phaseErr=d(d(mo,sol),d(targets.moon,targets.sun));
 rows.push({day,origin,mode,k,age,t,solar:sol,lunar:mo,asc,sunErr,moonErr,ascErr,phaseErr,commonLongitudeShiftMinimaxLowerBound:Math.abs(phaseErr)/2});
 }
 }
}
const core=rows.filter(z=>z.day[1]===3&&z.origin==='HT_produced');
const alternate=rows.filter(z=>z.day[1]===4&&z.origin==='HT_produced');
const end=core.find(z=>z.mode==='end'),alt=alternate.find(z=>z.mode==='end');
const checks={finite:rows.every(q=>[q.age,q.solar,q.lunar,q.asc].every(Number.isFinite)),thirdHour:rows.every(q=>q.k>=2&&q.k<=3),allFourCoreModes:core.length===4,coreSameAscSign:core.every(q=>Math.floor(q.asc/30)===7),alternateCloserAscButWorseMoon:Math.abs(alt.ascErr)<Math.abs(end.ascErr)&&Math.abs(alt.moonErr)>Math.abs(end.moonErr),phaseBoundPositive:rows.every(q=>q.commonLongitudeShiftMinimaxLowerBound>0)};
console.log(JSON.stringify({scope:'later HT model counterfactual, not Aeon-table reconstruction; date and local noon proxy; source-sun track conditional',siteLat:27.78,epsilon:23.85,targets,rows,checks},null,2));if(!Object.values(checks).every(Boolean))throw Error('IR051 invariant failed');
