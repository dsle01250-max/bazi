import {readFileSync} from 'node:fs';
function experiment(rows){
const rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI,mod=x=>(x%360+360)%360,wrap=x=>mod(x+180)-180;
const stars=[["氐",219.19139,-14.96],["房",235.85528,-25.35167],["心",241.41944,-24.95167],["尾",248.64667,-37.57639],["箕",267.34250,-30.39528],["斗",277.41222,-27.22361],["牛",301.64972,-15.56694]];
function prec(a,d,jd){const T=-2.56,t=(jd-(2451545-256*365.25))/36525,zeta=((2306.2181+1.39656*T-.000139*T*T)*t+(.30188-.000344*T)*t*t+.017998*t**3)/3600,z=((2306.2181+1.39656*T-.000139*T*T)*t+(1.09468+.000066*T)*t*t+.018203*t**3)/3600,th=((2004.3109-.85330*T-.000217*T*T)*t-(.42665+.000217*T)*t*t-.041833*t**3)/3600;const [ar,dr,zr,tr,zz]=[a,d,zeta,th,z].map(rad),A=Math.cos(dr)*Math.sin(ar+zr),B=Math.cos(tr)*Math.cos(dr)*Math.cos(ar+zr)-Math.sin(tr)*Math.sin(dr),C=Math.sin(tr)*Math.cos(dr)*Math.cos(ar+zr)+Math.cos(tr)*Math.sin(dr);return [mod(deg(Math.atan2(A,B)+zz)),deg(Math.asin(C))]}
function coord(a,d){const A=rad(a),D=rad(d),E=rad(23.58);return [a,mod(deg(Math.atan2(Math.sin(A)*Math.cos(E)+Math.tan(D)*Math.sin(E),Math.cos(A)))),mod(deg(Math.atan2(Math.sin(A)/Math.cos(E),Math.cos(A))))]}
const lodge=rows.map(row=>{const b=stars.map(([n,a,d])=>[n,...coord(...prec(a,d,row.jd))]);const x=[row.planetRA,row.planetLon,row.planetLon];return {date:row.date,side:row.side,bounds:b,tests:x.map((v,k)=>{let sorted=b.slice().sort((a,b)=>a[k+1]-b[k+1]),i=sorted.findLastIndex(a=>a[k+1]<=v),n=sorted[i],next=sorted[i+1];return {k,value:v,lodge:n?.[0],next:next?.[0],margin:n?v-n[k+1]:null,toNext:next?next[k+1]-v:null,expected:row.p===3?"斗":"氐",fromExpected:wrap(v-b.find(a=>a[0]===(row.p===3?"斗":"氐"))[k+1])}})}});
function eq(l){const L=rad(l),E=rad(23.6);return [mod(deg(Math.atan2(Math.sin(L)*Math.cos(E),Math.cos(L)))),deg(Math.asin(Math.sin(E)*Math.sin(L)))]}
function F(l,p,s){const [a,d]=eq(l);return mod(a+s*deg(Math.acos(-Math.tan(rad(p))*Math.tan(rad(d)))))}
function arc(l,D,p,s){return s*wrap(F(l+s*D,p,s)-F(l,p,s))}
function inverse(l,K,p,s){let lo=0,hi=90;for(let i=0;i<55;i++){let m=(lo+hi)/2;if(arc(l,m,p,s)<K)lo=m;else hi=m;}return (lo+hi)/2}
const angles=[270,315,0,45,90,135,180,225],geo=angles.flatMap(l=>[-1,1].map(s=>({l,s,jac:arc(l,.0001,34.26,s)/.0001,threshold:inverse(l,15,34.26,s),delta:inverse(l,15,34.26,s)-15})));
const fold=[0,30,60,90].map(d=>({d,strong:d*d/18/100,weak:d*d/75/100,ratio:d?75/18:null}));
const at=(l,s)=>geo.find(x=>x.l===l&&x.s===s).threshold;
const seasonal=[{half:"winter",strong:at(0,-1)-at(270,-1),weak:at(0,1)-at(270,1)},{half:"summer",strong:at(180,1)-at(90,1),weak:at(180,-1)-at(90,-1)}].map(x=>({...x,ratio:Math.abs(x.strong/x.weak)}));
const Y=365.25,Q=Y/4,H=Y/2;const seam={Q,H,left:Q*Q/1800,annualRight:(Y-Q)**2/1800,halfRight:(H-Q)**2/1800,annualEnd:(Y-H)**2/1800,halfEnd:0};
const checks={fourRows:lodge.length===4,venusAllJi:lodge.slice(0,2).every(x=>x.tests.every(t=>t.lodge==="箕")),mercuryAllWei:lodge.slice(2).every(x=>x.tests.every(t=>t.lodge==="尾")),noneExpected:lodge.every(x=>x.tests.every(t=>t.lodge!==t.expected)),fixedThreshold:geo.every(x=>Math.abs(arc(x.l,x.threshold,34.26,x.s)-15)<1e-9),strongPositive:seasonal.every(x=>x.strong>0),weakNegative:seasonal.every(x=>x.weak<0),noExactRatio:seasonal.every(x=>Math.abs(x.ratio-75/18)>.1),halfFoldContinuous:Math.abs(seam.left-seam.halfRight)<1e-9,annualFoldJump:Math.abs(seam.annualRight/seam.left-9)<1e-9};
if(Object.values(checks).some(v=>!v))throw Error(JSON.stringify(checks));return {lodge,geo,fold,seasonal,seam,checks};
}
const {rows}=JSON.parse(readFileSync(new URL("../原始证据/GZ1174_902金水三宿界反证与观天季节升落弧转换输入_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(experiment(rows),null,2));
