const F=300000000n,N=91645826n,Y=109573080000n,P=8859177600n,R=8266377395n,g=N*Y,m=g-g%P,C=2148384.2136;
const S=[0,1630,2973,4023,4778,5233,5385,5233,4778,4023,2973,1630,0,-1630,-2973,-4023,-4778,-5233,-5585,-5233,-4778,-4023,-2973,-1630,0];
const L=[0,-2850,-5453,-7719,-9492,-10772,-11579,-11803,-11489,-10650,-9245,-7382,-5206,-2468,650,3433,6014,8280,10076,11399,11162,11297,11700,10636,8593,6934,4488,1683,0];
const lr=[-2850,-2603,-2266,-1773,-1279,-808,[-247,23],314,839,1405,1863,3176,2738,[2468,650],2783,2581,2266,1796,1323,763,[157,-22],-529,-1122,-1683,-1019,-2446,-2805,-1683];
const sr=[1630,1343,1050,755,455,152,-152,-455,-755,-1050,-1343,-1630,-1630,-1343,-1050,-755,-455,-152,152,455,755,1050,1343,1630],split={6:26659/30000,13:22319/30000,20:19998/30000,27:16637/30000};
function jdn(y,m,d){let a=Math.floor((14-m)/12),b=y+4800-a,c=m+12*a-3;return d+Math.floor((153*c+2)/5)+365*b+Math.floor(b/4)-32083}
const ref={1170:[[1,19],[2,18],[3,20],[4,18],[5,18],[6,16],[7,16],[8,14],[9,12],[10,12],[11,10],[12,10],[1,8]],1171:[[2,7],[3,9],[4,7],[5,7],[6,6],[7,5],[8,4],[9,2],[10,1],[10,31],[11,29],[12,29]],1172:[[1,27],[2,26],[3,26],[4,25],[5,25],[6,23],[7,23],[8,21],[9,20],[10,19],[11,18],[12,17]]};
let out={};
for(const year of [1170,1171,1172]){
let rows=[];
for(let n=0;n<ref[year].length;n++){
let k=(year===1170?2:15+(year-1171)*12)+n,a=m+BigInt(k)*P,t=C+Number(a-g)/Number(F),ph=Number(a%R)/Number(F),q=Number(((a-g)%Y+Y)%Y)/Number(Y)*24,i=Math.floor(q),f=q-i,j=Math.floor(ph),u=ph-j,den=j===27?Number(R)/Number(F)-27:1,v=lr[j];
let sun=(S[i]+f*(S[i+1]-S[i]))/30000,moon=(L[j]+u/den*(L[j+1]-L[j]))/30000;
let z=t+sun+moon,z2=t+(S[i]+f*sr[i]+L[j]+(Array.isArray(v)?(u<=split[j]?v[0]*u/split[j]:v[0]+v[1]*(u-split[j])/(1-split[j])):v*u/den))/30000;
let [mm,dd]=ref[year][n],r=jdn(year===1170&&n===12?1171:year,mm,dd);
rows.push({monthIndex:n+1,k,ref:r,t,ph,q,sun,moon,z,z2,mean:Math.floor(t)-r,mean18:Math.floor(t+.25)-r,corrected:Math.floor(z)-r,adv:Math.floor(z+.25)-r,rate:Math.floor(z2+.25)-r,time:(z-Math.floor(z))*24,time2:(z2-Math.floor(z2))*24});
}
out[year]={counts:Object.fromEntries(["mean","mean18","corrected","adv","rate"].map(v=>[v,rows.filter(r=>r[v]===0).length])),rows};
}
console.log(JSON.stringify(out,null,2));
if(out[1170].counts.adv!==13||out[1171].counts.adv!==12||out[1172].counts.adv!==12||out[1171].counts.rate!==11)throw Error("regression");
