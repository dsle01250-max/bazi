// P312, exact finite labels and conditional solar geometry. node this file
const mod=(x,n)=>(x%n+n)%n;
const C=["土","木","火","日","金","水","月"];
const days=Array.from({length:7},(_,d)=>C[mod(3+24*d,7)]);
const candidate=Array.from({length:7},(_,k)=>({k,next:mod(16*k,7)}));
const cross=[0,0,0];
for(let j=0;j<48;j++){const half=Math.floor(j/24),x=j%24;let a=12*half+Math.floor(x/2),b=8*half+Math.floor(x/3);cross[half]+=+(mod(a,7)===mod(5*b,7));cross[2]+=+(mod(a,7)===mod(5*b,7))}
const jd=(y,m,d)=>{let a=Math.floor((14-m)/12),yy=y+4800-a,mm=m+12*a-3;return d+Math.floor((153*mm+2)/5)+365*yy+Math.floor(yy/4)-32083};
const n=jd(319,11,19),p=[C[mod(3+3*mod(n+1,7),7)],C[mod(3+3*mod(n+1,7)+6,7)],C[mod(3+3*mod(n,7),7)],C[mod(3+3*mod(n,7)+18,7)]];
let err=0;for(let d=0;d<420;d++)for(let h=0;h<12;h++){let k=mod(12*d+h,60);if(k%10!==mod(2*(d%10)+h,10)||k%12!==h)err++}
const pair=new Set(),full=new Set();for(let d=0;d<420;d++){pair.add([d%7,2*d%10].join(","));full.add([d%7,d%60].join(","))}
const geom=[];for(let lat of [0,20,40,55])for(let dec of [0,23.44,-23.44]){let daylight=24*Math.acos(-Math.tan(lat*Math.PI/180)*Math.tan(dec*Math.PI/180))/Math.PI;let match=0;for(let k=0;k<1440;k++){let t=(k+.5)/60;let a=t<daylight?Math.floor(t/daylight*12):12+Math.floor((t-daylight)/(24-daylight)*12);if(a===Math.floor(t))match++}geom.push({lat,dec,daylight,day60:daylight*5,day8:daylight*7.5,night60:(24-daylight)*5,night8:(24-daylight)*7.5,match})}
if(days.join("")!=="日月火水木金土"||candidate.filter(k=>k.next===3).map(k=>k.k).join("")!=="5"||cross.join()!=="8,8,16"||n!==1837895||p.join("")!=="木土水火"||err||pair.size!==35||full.size!==420||geom.map(x=>x.match).join()!=="1440,1440,1440,1440,600,600,1440,256,256,1440,146,146")throw Error("P312 mismatch");
console.log({days,candidate,cross,jdn:n,weekday:mod(n+1,7),papyrus:p,err,pair:pair.size,full:full.size,geom});
