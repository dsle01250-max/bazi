// IR076: P4071 conditional common solar state. NOT a reconstruction of Futian li.
const sun=194.8122430793956, jdUT=2061016, eps=24;
const mod=(x,m=360)=>(x%m+m)%m, R=Math.PI/180, D=1/R;
const sign=x=>Math.floor(mod(x)/30)+1;
const branchNames='子丑寅卯辰巳午未申酉戌亥';
const branchToSign=b=>mod(10-b,12)+1; // Mao=Scorpio, Chen=Libra, from Ge Table 1
const hourBranch=h=>Math.floor((h+1)/2)%12;
const ming=(m,h)=>mod(1-m+3-h,12);
const oa=(l,p)=>mod(D*(Math.atan2(Math.cos(eps*R)*Math.sin(l*R),Math.cos(l*R))-Math.asin(Math.tan(p*R)*Math.tan(Math.asin(Math.sin(eps*R)*Math.sin(l*R))))));
function inv(t,p){t=mod(t);let lo=0,hi=360;for(let i=0;i<48;i++){let m=(lo+hi)/2;if(oa(m,p)<t)lo=m;else hi=m;}return (lo+hi)/2;}
function durations(p){const h=12*Math.tan(p*R),[a,b,c]=[10,8,10/3].map(x=>Math.round(x*h));return [278,299,323,323,299,278,278,299,323,323,299,278].map((x,i)=>x+[-a,-b,-c,c,b,a,a,b,c,-c,-b,-a][i]);}
function fwd(l,d){l=mod(l);const i=Math.floor(l/30);return d.slice(0,i).reduce((s,x)=>s+x,0)+d[i]*(l%30)/30;}
function rev(t,d){t=mod(t,3600);let i=0;while(t>=d[i])t-=d[i++];return i*30+30*t/d[i];}
const ra=mod(D*Math.atan2(Math.cos(eps*R)*Math.sin(sun*R),Math.cos(sun*R))),decl=D*Math.asin(Math.sin(eps*R)*Math.sin(sun*R));
const groups=[{name:'Dunhuang conditional',phi:40.14},{name:'Lingzhou/Wuzhong conditional',phi:37.99},{name:'Poona control',phi:18.52}];
const count=(a,k)=>Object.fromEntries(Array.from(new Set(a.map(x=>x[k]))).sort((x,y)=>x-y).map(v=>[v,a.filter(x=>x[k]===v).length]));
const out=groups.map(({name,phi})=>{
 const d=durations(phi),Hrise=-D*Math.acos(-Math.tan(phi*R)*Math.tan(decl*R)),rise=12+Hrise/15;
 const samples=Array.from({length:1440},(_,i)=>{
 const h=(i+.5)/60,H=(h-12)*15,b=hourBranch(h),geo=inv(ra+H+90,phi),ind=rev(fwd(sun,d)+10*(H-Hrise),d);
 return {h,b,geo:sign(geo),ind:sign(ind),china:branchToSign(ming(9,b)),sun:sign(sun),dayLodge:8};});
 const windows=Object.fromEntries([['Chen',4],['Shen',8]].map(([k,b])=>{const a=samples.filter(x=>x.b===b);return [k,{n:a.length,geo:count(a,'geo'),ind:count(a,'ind'),china:count(a,'china'),sun:count(a,'sun'),dayLodge:count(a,'dayLodge')}] }));
 return {name,phi,rise,dayKe:-2*Hrise/360*100,windows,wholeDay:{n:samples.length,indGeoMismatch:samples.filter(x=>x.ind!==x.geo).length,chinaGeoMismatch:samples.filter(x=>x.china!==x.geo).length,chinaIndMismatch:samples.filter(x=>x.china!==x.ind).length},sunriseClosure:Math.abs(inv(ra+Hrise+90,phi)-sun)<1e-8};
});
const testExample=branchNames[ming(3,10)];
const checks={sanmingExample:testExample==='卯',shenChinaIsPisces:out.every(x=>x.windows.Shen.china[12]===120),chenChinaIsScorpio:out.every(x=>x.windows.Chen.china[8]===120),shenGeoContainsScorpio:out.some(x=>x.windows.Shen.geo[8]>0),chenGeoContainsScorpio:out.every(x=>x.windows.Chen.geo[8]>0),dayLodgeBothTimes:out.every(x=>x.windows.Chen.dayLodge[8]===120&&x.windows.Shen.dayLodge[8]===120),allSunriseClosure:out.every(x=>x.sunriseClosure)};
console.log(JSON.stringify({scope:'fixed geocentric solar longitude from Swiss Ephemeris 2.10.03 Moshier at 930-10-03 Julian 12 UT, common tropical 24-degree obliquity, conditional latitudes and local apparent solar clock, no historical birthplace/clock or Futian li reconstructed; day-lodge label taken from manuscript not independently produced',sun,jdUT,eps,ra,decl,testExample,out,checks},null,2));
