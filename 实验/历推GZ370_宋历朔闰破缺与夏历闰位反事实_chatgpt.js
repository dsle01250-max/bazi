// GZ370: Song table transcription + conditional Xia leap labels, NOT complete Xia data
const data=[
[1204,"02-03 03-04 04-02 05-02 05-31 06-29 07-29 08-27 09-25 10-25 11-23 12-23",0],
[1205,"01-22 02-21 03-22 04-21 05-20 06-19 07-18 08-17 09-15 10-14 11-13 12-12 13-11",8],
[1206,"02-10 03-11 04-10 05-10 06-08 07-08 08-06 09-05 10-04 11-02 12-02 12-31",0],
[1207,"01-30 03-01 03-30 04-29 05-29 06-27 07-27 08-25 09-24 10-23 11-22 12-21",0]];
function j(y,m,d){if(m===13){y++;m=1}let a=Math.floor((14-m)/12),yy=y+4800-a,mm=m+12*a-3;return d+Math.floor((153*mm+2)/5)+365*yy+Math.floor(yy/4)-32083}
const date=(y,s)=>j(y,...s.split("-").map(Number)),mod=x=>(x%7+7)%7;
let rows=[];for(const [y,ss,L] of data)ss.split(" ").forEach((s,k)=>rows.push({y,k,m:L&&k>=L?k:k+1,leap:!!L&&k===L,J:date(y,s)}));
rows.push({y:1208,k:0,m:1,leap:false,J:j(1208,1,19)});
let base=rows[0].J,stats={starts:0,days:0,physical:0,named:0,reset:0,annual:0,monthDayPhys:0,monthDayNamed:0,monthDayReset:0,yearDay:0,yearAndMonthPhys:0},hist={},years=[],lens={};
for(let k=0;k<rows.length-1;k++){let r=rows[k],len=rows[k+1].J-r.J,A=r.J-base,y=r.y-1204,B=12*y+r.m-1,S=rows.find(q=>q.y===r.y).J-base;
let p=mod(A-30*k),n=mod(A-30*B),t=mod(A-S-30*(r.m-1)),a=mod(S-360*y);
stats.starts++;stats.days+=len;stats.physical+=p===0;stats.named+=n===0;stats.reset+=t===0;stats.annual+=a===0;stats.monthDayPhys+=(p===0)*len;stats.monthDayNamed+=(n===0)*len;stats.monthDayReset+=(t===0)*len;stats.yearDay+=(a===0)*len;stats.yearAndMonthPhys+=(p===0&&a===0)*len;hist[p]=(hist[p]||0)+1;lens[len]=(lens[len]||0)+1;if(r.k===0)years.push({year:r.y,daysFromEpoch:S,yearResidual:a});
}
const swaps=[[1135,"02-15","03-17","04-15",2,1],[1137,"10-17","11-15","12-15",10,9],[1140,"06-17","07-16","08-15",6,5],[1194,"10-16","11-15","12-15",10,9],[1205,"09-15","10-14","11-13",8,9]].map(([y,a,b,c,s,x])=>({y,a,b,c,s,x,first:date(y,b)-date(y,a),second:date(y,c)-date(y,b),firstNumericDelta:x-s}));
const yearBoundary=rows.filter(r=>r.m===12&&r.y<=1207).map(r=>({y:r.y,len:rows.find(q=>q.y===r.y+1&&q.k===0).J-r.J}));
console.log(JSON.stringify({stats,hist,lens,years,swaps,yearBoundary},null,2));
