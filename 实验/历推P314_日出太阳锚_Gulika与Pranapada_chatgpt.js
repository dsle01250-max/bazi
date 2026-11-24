// P314 V8 reproducible geometry experiment; no external ephemeris.
console.log(JSON.stringify((function run(){
const rad=Math.PI/180,mod=(x,n=360)=>(x%n+n)%n,wrap=x=>mod(x+180)-180,eps=23.44*rad;
function assert(v,s){if(!v)throw Error(s)}
function model(phi,lambda){let p=phi*rad,l=lambda*rad,ra=Math.atan2(Math.sin(l)*Math.cos(eps),Math.cos(l)),dec=Math.asin(Math.sin(l)*Math.sin(eps)),H=Math.acos(-Math.tan(p)*Math.tan(dec)),day=24*H/Math.PI,theta0=ra-H;return {day,asc(t){let th=theta0+t*Math.PI/12,a=Math.cos(p)*Math.cos(th),b=Math.cos(p)*Math.sin(th)*Math.cos(eps)+Math.sin(p)*Math.sin(eps);return mod(Math.atan2(a,-b)/rad)}}}
const rows=[];let gulikaCount=0;
for(let phi of [0,20,40,55])for(let l of [0,90,180,270]){let {day,asc}=model(phi,l),diff=[],gd=[];assert(Math.abs(wrap(asc(0)-l))<1e-8,'sunrise anchor');for(let m=0;m<1440;m++){diff.push(Math.abs(wrap(asc(m/60)-mod(l+m/4))));}for(let w=0;w<7;w++)for(let night of [0,1]){let t=night?day+mod(2-w,7)*(24-day)/8:mod(6-w,7)*day/8;gd.push(Math.abs(wrap(asc(t)-mod(l+15*t))));gulikaCount++;}rows.push({phi,l,day:+day.toFixed(6),max:+Math.max(...diff).toFixed(6),gulikaMax:+Math.max(...gd).toFixed(6)})}
let checks=0;for(let s=0;s<12;s++)for(let m=0;m<1440;m++){let S=30*s+15,C=mod(240*s),B=mod(S+m/4),P=mod(S+5*m+C);assert(Math.abs(wrap(P-(20*B-19*S+C)))<1e-8,'PP/B harmonic');assert(P===mod(S+5*(m+72)+C),'PP period');checks++}
return {rows,samples:23040,gulikaCount,checks}
})(),null,2));
