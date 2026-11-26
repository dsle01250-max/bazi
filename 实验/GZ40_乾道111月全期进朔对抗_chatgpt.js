const F=300000000n,N=91645826n,Y=109573080000n,P=8859177600n,R=8266377395n,g=N*Y,m=g-g%P,C=2148384.2136;
const S=[0,1630,2973,4023,4778,5233,5385,5233,4778,4023,2973,1630,0,-1630,-2973,-4023,-4778,-5233,-5585,-5233,-4778,-4023,-2973,-1630,0];
const L=[0,-2850,-5453,-7719,-9492,-10772,-11579,-11803,-11489,-10650,-9245,-7382,-5206,-2468,650,3433,6014,8280,10076,11399,11162,11297,11700,10636,8593,6934,4488,1683,0];
const lr=[-2850,-2603,-2266,-1773,-1279,-808,[-247,23],314,839,1405,1863,3176,2738,[2468,650],2783,2581,2266,1796,1323,763,[157,-22],-529,-1122,-1683,-1019,-2446,-2805,-1683];
const sr=[1630,1343,1050,755,455,152,-152,-455,-755,-1050,-1343,-1630,-1630,-1343,-1050,-755,-455,-152,152,455,755,1050,1343,1630],split={6:26659/30000,13:22319/30000,20:19998/30000,27:16637/30000};
function jdn(y,m,d){let a=Math.floor((14-m)/12),b=y+4800-a,c=m+12*a-3;return d+Math.floor((153*c+2)/5)+365*b+Math.floor(b/4)-32083}
const ref={1168:"2/11 3/12 4/10 5/9 6/8 7/7 8/5 9/4 10/3 11/1 12/1 12/31",1169:"1/30 3/1 3/30 4/29 5/28 6/27 7/26 8/24 9/23 10/22 11/21 12/20",1170:"1/19 2/18 3/20 4/18 5/18 6/16 7/16 8/14 9/12 10/12 11/10 12/10 13/8",1171:"2/7 3/9 4/7 5/7 6/6 7/5 8/4 9/2 10/1 10/31 11/29 12/29",1172:"1/27 2/26 3/26 4/25 5/25 6/23 7/23 8/21 9/20 10/19 11/18 12/17",1173:"1/16 2/14 3/16 4/14 5/14 6/12 7/12 8/11 9/9 10/9 11/7 12/7 13/5",1174:"2/4 3/5 4/4 5/3 6/1 7/1 7/31 8/29 9/28 10/28 11/26 12/26",1175:"1/25 2/23 3/24 4/23 5/22 6/20 7/20 8/18 9/17 10/17 11/15 12/15 13/14",1176:"2/12 3/13 4/11 5/11 6/9 7/8 8/7 9/5 10/5 11/3 12/3 13/2"};
const rows=[];let k=-22;
for(const [year,dates] of Object.entries(ref))for(const date of dates.split(" ")){
let a=m+BigInt(k)*P,t=C+Number(a-g)/Number(F),ph=Number(a%R)/Number(F),q=Number(((a-g)%Y+Y)%Y)/Number(Y)*24,i=Math.floor(q),f=q-i,j=Math.floor(ph),u=ph-j,den=j===27?Number(R)/Number(F)-27:1,v=lr[j];
let z=t+(S[i]+f*(S[i+1]-S[i])+L[j]+u/den*(L[j+1]-L[j]))/30000,z2=t+(S[i]+f*sr[i]+L[j]+(Array.isArray(v)?(u<=split[j]?v[0]*u/split[j]:v[0]+v[1]*(u-split[j])/(1-split[j])):v*u/den))/30000;
let [mm,dd]=date.split("/").map(Number),r=jdn(+year+(mm===13?1:0),mm===13?1:mm,dd);
let row={year:+year,date,k,ref:r,t,z,z2,q,clock:(z-Math.floor(z))*24,clock2:(z2-Math.floor(z2))*24};
for(const lat of [30,35,40])for(const [label,zz] of [["s",z],["r",z2]]){let qz=((zz-C)%(Number(Y)/Number(F))+Number(Y)/Number(F))%(Number(Y)/Number(F))*24/(Number(Y)/Number(F));let dec=Math.asin(Math.sin(23.57*Math.PI/180)*Math.sin((qz*15+270)*Math.PI/180));let sunrise=12-Math.acos(-Math.tan(lat*Math.PI/180)*Math.tan(dec))*12/Math.PI;let threshold=18-Math.max(0,6-sunrise)/3;row[label+lat]=Math.floor(zz)+(24*(zz-Math.floor(zz))>=threshold?1:0)-r;row["threshold"+label+lat]=threshold}
Object.assign(row,{mean:Math.floor(t)-r,mean18:Math.floor(t+.25)-r,corrected:Math.floor(z)-r,adv:Math.floor(z+.25)-r,rate:Math.floor(z2+.25)-r});rows.push(row);k++}
const keys=["mean","mean18","corrected","adv","rate","s30","s35","s40","r30","r35","r40"];let count=rr=>Object.fromEntries(keys.map(key=>[key,rr.filter(r=>r[key]===0).length]));
const counts=count(rows);if(rows.length!==111||counts.adv!==108||counts.rate!==106||counts.s35!==107||counts.r35!==105)throw Error("regression");console.log(JSON.stringify({counts,years:Object.fromEntries(Object.keys(ref).map(y=>[y,count(rows.filter(r=>r.year==y))])),rows},null,2));
