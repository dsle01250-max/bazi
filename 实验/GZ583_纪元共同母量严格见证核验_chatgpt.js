// GZ583 static witness verifier; NOT a production calendrical operator.
const fs=require('node:fs');
const raw=JSON.parse(fs.readFileSync(process.argv[2]||'原始证据/GZ583_纪元月离二十八行电子原表结构化_chatgpt.json','utf8'));
const rows=JSON.parse(JSON.stringify(raw.rows));
rows[0][1]=-11; rows[12][3]=-123; rows[18][6]=-2492;
const Q=[0,2857,5473,7765,9621,10973,11757,11975,11624,10709,9269,7309,4929,2249,-655,-3467,-6039,-8243,-9967,-11187,-11843,-11931,-11451,-10427,-8875,-6827,-4383,-1635,0];
const first={7:239,14:-2249,21:-153};
const q=(n,d)=>({n,d}), sub=(a,b)=>q(a.n*b.d-b.n*a.d,a.d*b.d), add=(a,b)=>q(a.n*b.d+b.n*a.d,a.d*b.d), abs=x=>x<0n?-x:x, nu=a=>Number(a.n)/Number(a.d);
const checks=[],rates=[];
function check(kind,day,z,target){const d=abs(z.n-BigInt(target)*z.d);if(2n*d>=z.d)throw Error(JSON.stringify({kind,day,target,value:nu(z)}));checks.push({kind,day,error:Number(d)/Number(z.d)});}
for(const [i,row] of rows.entries()){
 const [day,g,V,a,A,p,P]=row,y=BigInt(Q[i]),total=Q[i+1]-Q[i],ss=day in first?[first[day],total-first[day]]:[total];
 check('cumTime',day,q(y,4n),P);check('cumAngle',day,q(y*250n,5453n),A);
 const av=Array.isArray(a)?a:[a],pv=Array.isArray(p)?p:[p];
 for(const [j,t] of ss.entries()){const s=(day===14&&j===1)||day>=15?-1:1;check('segTime',day,q(BigInt(t),4n),s*pv[j]);check('segAngle',day,q(BigInt(t)*250n,5453n),s*av[j]);}
 const diff=q(BigInt(total)*250n*(day===28?7290n:1n),5453n*(day===28?4043n:1n));
 const rate=add(q(534751n,400n),diff);rates.push(rate);check('dailyRate',day,rate,V);
}
for(let i=0;i<28;i++)check('progress',i+1,sub(rates[(i+1)%28],rates[i]),rows[i][1]);
const kinds={};for(const c of checks){const x=kinds[c.kind]??={count:0,maxError:0};x.count++;x.maxError=Math.max(x.maxError,c.error);}
if(checks.length!==174)throw Error('check count');
console.log(JSON.stringify({scope:'conditional static witness, missing tail excluded',Q,first,kinds,total:checks.length,allStrict:true,nominalEnd:Q[28],rates:rates.map(nu)},null,2));
