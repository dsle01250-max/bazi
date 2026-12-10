function experiment(){
const m=(x,n)=>((x%n)+n)%n;
const rows=Array.from({length:600},(_,i)=>{const k=Math.floor(i/6),h=Math.floor(i/25),kh=Math.floor(24*k/100);return {i,k,h,kh,d:h-kh}});
const boundaries=Array.from({length:24},(_,i)=>{let b=i*25,next=Math.ceil(b/6)*6;return {i,b,delay:next-b}});
const years=[365,365.25,1577917828/4320000,365.2422].map(y=>({y,daysPerKe:y/100,angle:360/y,shiftSeconds:86400/y,physicalDifference:86400/(y+1),day365:100*365/y,yearClosure365:(100-100*365/y)*864,slotDays:y/24}));
const r= Math.PI/180,epsilon=23.5*r;const ra=lon=>m(Math.atan2(Math.sin(lon*r)*Math.cos(epsilon),Math.cos(lon*r))/r,360);
const raRows=Array.from({length:360},(_,lon)=>{let d=m(ra(lon)-lon+180,360)-180;return {lon,d,minutes:d*4}});
const max=raRows.reduce((a,b)=>Math.abs(a.minutes)>Math.abs(b.minutes)?a:b);
const indian={stars:1582237828,sun:4320000,civil:1582237828-4320000,year:1577917828/4320000,deltaNadi:60/(1577917828/4320000),normalized:100/(1577917828/4320000)};
const exact=rows.filter(x=>x.d===0).length,delaySum=boundaries.reduce((s,x)=>s+x.delay,0);
return {rows,boundaries,years,raRows,max,indian,exact,delaySum,checks:{period:365/3.65===100,indian:indian.civil===1577917828,common:boundaries.filter(x=>x.delay===0).length===4,exact:exact===540,delay:delaySum===60,onlyLag:rows.every(x=>x.d===0||x.d===1),raResidual:Math.abs(max.minutes)>9,meanNotPhysical:years.every(y=>y.shiftSeconds>y.physicalDifference)}}
}
console.log(JSON.stringify(experiment(),null,2));
