function run(){
const data=[
[998,6,15,[30,30,29,30,30,29],[7,22,37,52,67,83,98,113,128,144,159,174],[0,70,139],[2,65,128]],
[999,7,16,[30,29,30,30,30,29],[3,18,33,49,64,79,94,110,125,140,155,170],[34,103,173],[59,122]],
[1000,8,4,[30,29,30,29,29,30],[8,23,38,53,69,84,99,114,129,145,160,175],[65,134],[7,70,133]],
[1004,9,3,[29,30,29,30,30,29],[6,22,37,52,67,83,98,113,128,143,159,174],[11,80,150],[7,70,133]],
[1005,10,4,[29,30,29,30,29,30],[3,18,33,49,64,79,94,109,125,140,155,170],[44,114],[63,126]],
[1007,11,16,[29,30,30,30,29,30],[1,16,31,47,62,77,92,108,123,138,153,168],[35,104,174],[29,92,155]],
[1018,17,3,[30,29,30,29,29,30,29],[11,26,41,57,72,87,102,117,133,148,163,178,193],[55,125,194],[57,119,182]]];
const D=8400n,Y=3068055n,M=248057n,L=24n*D,R=Y-360n*D,V=30n*D-M;
const solarValues=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0];
const deviations=[-6000,-5000,-4000,-3000,-1800,-600,600,1800,3000,4000,5000,6000,6000,5000,4000,3000,1800,600,-600,-1800,-3000,-4000,-5000,-6000];
const nodes=[0];for(const x of deviations)nodes.push(nodes.at(-1)+Number(Y)/24+x);
const solarCorrection=b=>{const p=Number(b%Y);let j=nodes.findIndex((x,i)=>i<24&&x<=p&&p<nodes[i+1]);if(j<0)j=23;let a=j%6===5?j-1:j;let x=p;const inds=[a,a+1,a+2];return inds.reduce((s,i)=>s+solarValues[i]*inds.filter(k=>k!==i).reduce((f,k)=>f*(x-nodes[k])/(nodes[i]-nodes[k]),1),0)};
function julianJDN(y,m,d){let a=Math.floor((14-m)/12),yy=y+4800-a,mm=m+12*a-3;return d+Math.floor((153*mm+2)/5)+365*yy+Math.floor(yy/4)-32083}
const output=data.map(([year,table,j,lens,oq,os,om])=>{const starts=[0];lens.forEach(x=>starts.push(starts.at(-1)+x));const end=starts.at(-1);
function calc(delta){const n=7070138n+BigInt(year-822+delta),a=(24n*n+BigInt(j))*Y,origin=a/L-BigInt(oq[0]),q=oq.map((_,i)=>Number((a+BigInt(i)*Y)/L-origin)),s=[],m=[],mean=[];
for(let i=-3;i<oq.length+3;i++){const b=a+BigInt(i)*Y,t=b/L,r=b%L;if((b+Y)/L-t===16n){const x=Number(t+(Y-15n*r)/R-origin);if(x>=0&&x<end)s.push(x)}}
const k=origin*D/M;for(let i=k-2n;i<k+BigInt(starts.length+3);i++){const b=i*M,t=b/D,r=b%D,x=Number(t-origin);if(x>=-3&&x<=end+3)mean.push({day:x,fraction:Number(r)/Number(D),solarCorrection:solarCorrection(b),solarDay:x+Math.floor((Number(r)+solarCorrection(b))/Number(D))});if((b+M)/D-t===29n){const v=Number(t+30n*r/V-origin);if(v>=0&&v<end)m.push(v)}}
const nearest=starts.map(x=>mean.reduce((a,b)=>Math.abs(x-b.day)<Math.abs(x-a.day)?b:a));
return {delta,origin:String(origin),phase:Number(a%L),q,s,m,mean,nearest,meanMatches:starts.filter((x,i)=>x===nearest[i].day).length,solarMatches:starts.filter((x,i)=>x===nearest[i].solarDay).length,qMatch:q.filter((x,i)=>x===oq[i]).length,sMatch:os.filter(x=>s.includes(x)).length,mMatch:om.filter(x=>m.includes(x)).length,sExtra:s.filter(x=>!os.includes(x)),mExtra:m.filter(x=>!om.includes(x))}}
return {year,table,j,lens,oq,os,om,starts,end,models:[calc(-1),calc(0),calc(1)]}
});
const totals=[-1,0,1].map((delta,i)=>({delta,q:output.reduce((s,x)=>s+x.models[i].qMatch,0),qN:85,s:output.reduce((s,x)=>s+x.models[i].sMatch,0),sN:19,m:output.reduce((s,x)=>s+x.models[i].mMatch,0),mN:19,mean:output.reduce((s,x)=>s+x.models[i].meanMatches,0),solar:output.reduce((s,x)=>s+x.models[i].solarMatches,0),meanN:50}));
const row=output.at(-1),jdn=julianJDN(1018,1,20),origin=BigInt(row.models[1].origin);
const dbDates=[[1018,1,20],[1018,2,19],[1018,3,20],[1018,4,19],[1018,5,18],[1018,6,16],[1018,7,16],[1018,8,14]],dbNames=["乙未","乙丑","甲午","甲子","癸巳","壬戌","壬辰","辛酉"];
const stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥";
const absolute1018=dbDates.map((d,i)=>{let jd=julianJDN(...d),idx=(jd+49)%60,rel=jd-jdn;return {d,jd,rel,observed:dbNames[i],jdnLabel:stems[idx%10]+branches[idx%12],epochLabel:stems[Number((origin+BigInt(rel))%10n)]+branches[Number((origin+BigInt(rel))%12n)],sameOffset:row.starts[i]===rel}});
return {output,totals,solarNodes:nodes,solarValues,absolute1018,epochToJdn:String(BigInt(jdn)-origin),precision:"BigInt mean dates; double only bounded interpolation; solar-only correction no lunar or 進朔"};
}
console.log(JSON.stringify(run(),null,2));
