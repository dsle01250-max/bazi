function run(){
 const B="子丑寅卯辰巳午未申酉戌亥",mod=(x,n=12)=>(x%n+n)%n,rel=(m,x)=>mod(m-x),fixed=x=>x%3===0,relative=(m,x)=>rel(m,x)%3===0;
 const rows=Array.from({length:12},(_,m)=>({m:B[m],roles:[0,3,6,9].map(k=>B[mod(m-k)]).join(""),fixed:[...B].filter((x,i)=>fixed(i)).join(""),same:m%3===0}));
 const counts={both:0,relativeOnly:0,fixedOnly:0,neither:0};for(let m=0;m<12;m++)for(let x=0;x<12;x++){const a=relative(m,x),b=fixed(x);counts[a&&b?"both":a?"relativeOnly":b?"fixedOnly":"neither"]++;}
 const example=["亥","申","巳","寅"].map(x=>({x,offset:rel(11,B.indexOf(x)),fixed:fixed(B.indexOf(x)),relative:relative(11,B.indexOf(x))}));
 const e=23+35/60,p=21,r=Math.PI/180,alpha=l=>mod(Math.atan2(Math.cos(e*r)*Math.sin(l*r),Math.cos(l*r))/r,360),F=l=>mod(alpha(l)-Math.asin(Math.tan(p*r)*Math.tan(Math.asin(Math.sin(e*r)*Math.sin(l*r))))/r,360),inv=t=>mod(Math.atan2(Math.sin(t*r)/Math.cos(e*r),Math.cos(t*r))/r,360);
 const geometry=[245,250,255].map(A=>{const M=inv(F(A)-90);return {A,M,binA:Math.floor(A/30),binM:Math.floor(M/30),oppositeQuarter:mod(A-90,360),error:mod(M-(A-90)+180,360)-180}});
 const tab=(widths,sun,dt)=>{let i=Math.floor(sun/30),v=(sun%30)*widths[i]/30+dt;while(v>=widths[i]){v-=widths[i];i=(i+1)%widths.length;}return 30*i+30*v/widths[i];};
 const india={sun:15,dt:1800,RA:tab([1670,1795,1935],15,1800),wrongOA:tab([1092,1312,1733],15,1800),note:"Synthetic same noon offset; OA table from GZ478 Washington Burgess commentary, not actual horizon result."};
 const checks=[JSON.stringify(counts)===JSON.stringify({both:16,relativeOnly:32,fixedOnly:32,neither:64}),rows.filter(x=>x.same).length===4,example.every(x=>x.relative&&!x.fixed),example.map(x=>x.offset).join()==="0,3,6,9",geometry.every(x=>x.binA===8),new Set(geometry.map(x=>x.M)).size===3,Math.abs(india.RA-india.wrongOA)>10];if(!checks.every(Boolean))throw Error(JSON.stringify({checks,geometry,india}));return {rows,counts,example,geometry,india,checks};}
console.log(JSON.stringify(run(),null,2));
