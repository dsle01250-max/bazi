// GZ59: frozen GZ58 cum601 moon + solar linear; civil mean terms; no fitted dates.
const F=10590,Y=3867940/F,L=312729/F,N=97556350,J=2098711,R=2918030594n,A=BigInt(N)*3867940n,B=A-A%312729n,f=Number(A%10590n)/F,anchor=J+f,rem=Number(A%312729n)/F,mod=(x,n)=>(x%n+n)%n;
const r=[1043,946,802,630,450,262,73,-117,-307,-493,-672,-836,-971,-1034,-1023,-914,-764,-601,-409,-220,-32,159,349,531,710,867,992,578],p=r.reduce((a,v)=>(a.push(a.at(-1)+v),a),[0]),s=[0,582,1059,1431,1700,1864,1924,1864,1700,1431,1059,582,0,-582,-1059,-1431,-1700,-1864,-1924,-1864,-1700,-1431,-1059,-582,0];
function lunar(x){let d=Math.floor(x),a=(x-d)*F;if(d===6)return p[d]+(a<=9441?83*a/9441:83-10*(a-9441)/1179);if(d===13)return p[d]+(a<=8232?-811*a/8232:-811-223*(a-8232)/2358);if(d===20)return p[d]+(a<=7052?-63*a/7052:-63+31*(a-7052)/3538);if(d===27)return p[d]+578*a/5873.0594;return p[d]+r[d]*(x-d)}
function sunset(q){let phase=mod(q,Y),h=phase%(Y/2),z=h<=91.32?h:182.62-h,c=500*z*z/7873,d=c+c*(529.5-c)/2350,m=phase>=Y/4&&phase<3*Y/4?1853.25+d:2912.25-d;return (F-m-264.75)/F}
function item(i){let t=-rem+i*L,x=Number((B+BigInt(i)*312729n)*10000n%R)/10000/F,u=mod(t,Y)/(Y/24),k=Math.floor(u),solar=s[k]+(s[k+1]-s[k])*(u-k),a=anchor+t+(solar+lunar(x))/F,day=Math.floor(a),frac=a-day,lim=sunset(day+.5-anchor);return {i,a,day,h:frac*24,lim:lim*24,none:day,fixed:day+(frac>=.75?1:0),season:day+(frac>=lim?1:0)}}
const arr=Array.from({length:550},(_,j)=>item(j-145)),pill=d=>"甲乙丙丁戊己庚辛壬癸"[mod(d+49,10)]+"子丑寅卯辰巳午未申酉戌亥"[mod(d+49,12)];
function labels(mode){let out=[];for(let y=1023;y<=1065;y++){let t=anchor+(y-1034)*Y,terms=Array.from({length:13},(_,k)=>Math.floor(t+k*Y/12)),a=arr.findLastIndex(x=>x[mode]<=terms[0]),b=arr.findLastIndex(x=>x[mode]<=terms[12]);if(a<0||b<0||b-a<12||b-a>13)throw Error("bounds");let empt=arr.slice(a,b).map((x,j)=>terms.some(q=>q>=x[mode]&&q<arr[a+j+1][mode])?null:j).filter(x=>x!==null),leap=b-a===13?empt[0]:-1,m=11,year=y-1;for(let j=0;j<b-a;j++){if(j>0&&j!==leap){m=m%12+1;if(m===1)year=y}let x=arr[a+j];out.push({...x,year,m,leap:j===leap,cycle:y,p:pill(x[mode]),len:arr[a+j+1][mode]-x[mode],empt:empt.length})}}return out.filter(x=>x.year>=1024&&x.year<=1064)}
const labs=Object.fromEntries(["none","fixed","season"].map(m=>[m,labels(m)]));
const ref={1024:"庚寅 己未 戊子 戊午 丁亥 丁巳 丙戌 丙辰 丙戌 乙卯 乙酉 甲寅",1025:"甲申 甲寅 癸未 壬子 壬午 辛亥 庚辰 庚戌 庚辰 己酉 己卯 己酉",1026:"己卯 戊申 戊寅 丁未 丙子 丙午 乙亥 甲辰 甲戌 癸卯 癸酉 癸卯 癸酉",1027:"壬寅 壬申 壬寅 辛未 庚子 庚午 己亥 戊辰 戊戌 丁卯 丁酉 丁卯",1032:"癸酉 壬寅 壬申 辛丑 辛未 庚子 庚午 庚子 己巳 己亥 己巳 戊戌",1033:"戊辰 丁酉 丙寅 丙申 乙丑 甲午 甲子 甲午 癸亥 癸巳 癸亥 癸巳",1034:"壬戌 壬辰 辛酉 庚寅 庚申 己丑 戊午 戊子 戊午 丁亥 丁巳 丁亥 丁巳",1035:"丙戌 丙辰 乙酉 甲寅 甲申 癸丑 壬午 壬子 辛巳 辛亥 辛巳 辛亥",1036:"庚辰 庚戌 庚辰 己酉 戊寅 戊申 丁丑 丙午 丙子 乙巳 乙亥 乙巳",1037:"甲戌 甲辰 甲戌 癸卯 癸酉 壬寅 壬申 辛丑 庚午 庚子 己巳 己亥 戊辰",1052:"戊申 丁丑 丙午 丙子 乙巳 甲戌 甲辰 癸酉 癸卯 癸酉 壬寅 壬申",1053:"壬寅 辛未 辛丑 庚午 庚子 己巳 戊戌 戊辰 丁酉 丁卯 丙申 丙寅 丙申",1054:"丙寅 乙未 乙丑 甲午 甲子 癸巳 壬戌 壬辰 辛酉 辛卯 庚申 庚寅",1055:"庚申 己丑 己未 己丑 戊午 戊子 丁巳 丙戌 丙辰 乙酉 乙卯 甲申",1056:"甲寅 癸未 癸丑 癸未 壬子 壬午 辛亥 辛巳 庚戌 庚辰 己酉 己卯 戊申",1057:"戊寅 丁未 丁丑 丁未 丙子 丙午 乙亥 乙巳 甲戌 甲辰 癸酉 癸卯",1058:"壬申 壬寅 辛未 辛丑 庚午 庚子 己巳 己亥 己巳 戊戌 戊辰 丁酉 丁卯",1059:"丙申 丙寅 乙未 乙丑 甲午 癸亥 癸巳 癸亥 癸巳 壬戌 壬辰 壬戌"},leapRef={1026:5,1034:6,1037:4,1053:7,1056:3,1058:12};
function assess(mode){let a=labs[mode],counts={},wrong=[],leaps=[],run=0,prev=0,viol=[];for(let x of a){run=x.len===prev?run+1:1;prev=x.len;if(x.len!==29&&x.len!==30||x.len===30&&run>3||x.len===29&&run>2)viol.push([x.year,x.m,x.leap,x.len,run]);if(x.leap)leaps.push([x.year,x.m])}for(let [ys,str] of Object.entries(ref)){let y=+ys,rs=str.split(" "),m=leapRef[y]||0,ysamp=a.filter(x=>x.year===y);let ok=0;for(let j=0;j<rs.length;j++){let l=m>0&&j===m,mon=j+1-(m>0&&j>=m?1:0),x=ysamp.find(z=>z.m===mon&&z.leap===l);if(x?.p===rs[j])ok++;else wrong.push([y,mon,l,rs[j],x?.p])}counts[y]=[ok,rs.length,ysamp.find(x=>x.leap)?.m||0]}return {n:a.length,leaps,counts,wrong,viol,match:Object.values(counts).reduce((s,x)=>s+x[0],0),total:Object.values(counts).reduce((s,x)=>s+x[1],0)}}
const results=Object.fromEntries(Object.keys(labs).map(m=>[m,assess(m)])),focus=labs.season.filter(x=>x.year===1027&&x.m===1||x.year===1033&&x.m===6||x.year===1034&&x.leap||x.year===1026&&x.m>=9&&x.m<=12).map(x=>({year:x.year,m:x.m,leap:x.leap,h:x.h,lim:x.lim,none:pill(x.none),fixed:pill(x.fixed),season:pill(x.season),len:x.len}));

const C=2881774277n,half=Number(C)/10000/F/2,period=2*half;
function phase(i){let t=-rem+i*L,x=Number((B+BigInt(i)*312729n)*10000n%R)/10000/F,u=mod(t,Y)/(Y/24),k=Math.floor(u),sun=s[k]+(s[k+1]-s[k])*(u-k),moon=lunar(x),mean=Number((B+BigInt(i)*312729n)*10000n%C)/10000/F,constant=mod(mean+sun/F,period),z=mod(constant+moon*141/1796/F,period),d=Math.min(z%half,half-z%half);return {i,mean,constant,z,d,units:d*F,sun,moon}}
const hist=[[1024,5,"丁亥","no"],[1026,10,"甲戌","yes"],[1028,3,"丙申","yes"],[1029,8,"丁亥","yes"],[1033,6,"甲午","yes"],[1036,4,"己酉","no"],[1038,1,"戊戌","yes"],[1040,1,"丙辰","yes"],[1042,6,"癸酉","yes"],[1043,5,"丁卯","yes"],[1044,11,"戊午","no"],[1045,4,"丁亥","cloud"],[1046,3,"辛巳","yes"],[1049,1,"甲午","yes"],[1052,11,"壬寅","yes"],[1053,10,"丙申","yes"],[1054,4,"甲午","yes"],[1056,8,"庚戌","yes"],[1058,8,"己亥","yes"],[1059,1,"丙申","yes"],[1061,6,"壬子","cloud"]];
const historical=hist.map(([year,m,p,status])=>{let x=labs.season.find(x=>x.year===year&&x.m===m&&!x.leap);return {year,m,p,status,model:x.p,h:x.h,lim:x.lim,...phase(x.i)}});
const vals=labs.season.map(x=>({...phase(x.i),year:x.year,m:x.m,leap:x.leap,advanced:x.season>x.day}));
const focus61=vals.filter(x=>[-88,-84,-5,10,14,-110,238,290,315].includes(x.i)).map(x=>({...x,near1:Math.min(...[-1,0,1].map(j=>phase(x.i+j).d)),near2:Math.min(...[-2,-1,0,1,2].map(j=>phase(x.i+j).d))}));
const thresholds=[4200,7000,11200,13377.4277,16000,18000].map(v=>({v,n:vals.filter(x=>x.units<=v).length,adv:vals.filter(x=>x.units<=v&&x.advanced).length,byStatus:Object.fromEntries(["yes","no","cloud"].map(s=>[s,historical.filter(x=>x.status===s&&x.units<=v).length]))}));

const speeds=[1205,1217,1236,1258,1280,1303,1327,1352,1376,1399,1422,1442,1460,1468,1466,1452,1433,1413,1389,1365,1541,1377,1293,1269,1246,1228,1211,1207];
function eclipse(x,opt={}){let t=-rem+x.i*L,ph=phase(x.i),f0=(x.a-x.day)*F,noon=F/2,dist=Math.abs(f0-noon),sg=f0>=noon?1:-1,td=dist*(noon-dist)/(sg<0?31770:13885),peak=f0+sg*td,dist2=dist+td,sy=mod(t,Y),h=mod(sy,182.62),u=Math.min(h,182.62-h),q0=3533-u*u*100/236,k0=(182.62-h)*h*100/236,halfDay=(x.lim/24-.5)*F,qd=q0*(1-dist2/halfDay),kd=k0*dist2*4/F,near=Math.round(ph.z/half),node=near%2===0?1:-1,qiSign=(sy>=Y/4&&sy<3*Y/4?-1:1)*node,keSign=(sy<Y/2?-sg:sg)*node,ts=(opt.time??1)*sg*td,z=mod(ph.z*F+qiSign*qd+keSign*kd+ts,period*F),yin=z>half*F,d=yin?Math.min(z-half*F,period*F-z):null,valid=yin&&d>0&&d<11200,positive=d<=4200,food=valid?(positive?d:11200-d):0,mag=food/(positive?420:700),v=food/100,pan=valid?v*((positive?84:140)-v)*100/(positive?185:514):0;
let anomal=mod(Number((B+BigInt(x.i)*312729n)*10000n%R)/10000/F+((opt.speed==="instant"?x.a:x.day)-(anchor+t)),Number(R)/10000/F),speed=speeds[Math.floor(anomal)],dur=pan*1337/speed,begin=(peak-dur)/F*24,end=(peak+dur)/F*24,peakH=peak/F*24,sunrise=24-x.lim,visible=valid&&begin<=x.lim&&end>=sunrise,seenAtSunset=visible&&begin<=x.lim&&peakH>x.lim?mag*(1-(peakH-x.lim)/(peakH-begin)):null;return {i:x.i,year:x.year,m:x.m,leap:x.leap,td,qd,kd,ts,near,z,d,yin,mag,dur,begin,end,peakH,visible,valid,h:x.h,lim:x.lim,advance:x.season>x.day,day:x.day,season:x.season,speed,seenAtSunset}}
const baseLab=labs.season;
const ix0=arr.findIndex(x=>x.i===baseLab[0].i)-2,ix1=arr.findIndex(x=>x.i===baseLab.at(-1).i)+3;
const seq=arr.slice(ix0,ix1+1),eclipseI=baseLab.find(x=>x.year===1033&&x.m===6&&!x.leap).i;
function solve({policy="both",knownEclipse=false,auto=false,opt={},costMode="count",maxBig=3,maxSmall=2}={}){
 const choices=x=>(knownEclipse&&x.i===eclipseI||auto&&eclipse(x,opt).visible)?[0]:policy==="cancel"&&x.season===x.day?[0]:[0,1];
 const price=(x,b)=> b===x.season-x.day?0:costMode==="count"?1:Math.round(Math.abs(x.h-x.lim)*3600000);
 let layers=[],cur=new Map();
 function put(map,k,c,prev){let a=map.get(k);if(!a||c<a.c)map.set(k,{c,prev:[prev]});else if(c===a.c)a.prev.push(prev)}
 for(let b of choices(seq[0]))put(cur,[b,0,0].join(","),price(seq[0],b),null);
 layers.push(cur);
 for(let j=1;j<seq.length;j++){let next=new Map();for(let [key,v] of cur){let [a,len,run]=key.split(",").map(Number);for(let b of choices(seq[j])){let d=seq[j].day+b-seq[j-1].day-a,n=d===len?run+1:1;if((d!==29&&d!==30)||n>(d===30?maxBig:maxSmall))continue;put(next,[b,d,n].join(","),v.c+price(seq[j],b),key)}}cur=next;layers.push(cur)}
 if(!cur.size)return {infeasible:true};
 let cost=Math.min(...Array.from(cur.values(),x=>x.c)),ends=[...cur].filter(([k,v])=>v.c===cost).map(([k])=>k);
 let count=new Map();for(let j=0;j<layers.length;j++){let nc=new Map();for(let [key,v] of layers[j])nc.set(key,j===0?1n:v.prev.reduce((s,k)=>s+count.get(k),0n));count=nc}
 let n=ends.reduce((s,k)=>s+count.get(k),0n),sol=[];
 function rec(j,key,path){let b=+key.split(",")[0],p=[b,...path];if(j===0){sol.push(p);return}for(let a of layers[j].get(key).prev){if(sol.length>=4096)return;rec(j-1,a,p)}}
 for(let e of ends){if(sol.length>=4096)break;rec(seq.length-1,e,[])}
 const stats=sol.map(v=>{for(let j=0;j<seq.length;j++)seq[j].dp=seq[j].day+v[j];for(let x of arr)if(x.dp===undefined)x.dp=x.season;labs.dp=labels("dp");let ass=assess("dp"),changes=seq.flatMap((x,j)=>x.dp!==x.season?[{i:x.i,base:baseLab.find(z=>z.i===x.i)?.year+"/"+baseLab.find(z=>z.i===x.i)?.m,old:pill(x.season),new:pill(x.dp),h:x.h,lim:x.lim}]:[]);return {match:ass.match,n:ass.n,wrong:ass.wrong,leaps:ass.leaps,viol:ass.viol,changes};});
 return {cost,count:n.toString(),enumerated:sol.length,stats}
}

const C63=3868065.02/F,meanMoon=13.36875,moonCycle=C63/meanMoon,conv=360/C63;
const rates={siderealMoon:moonCycle,rahu:(meanMoon-C63/period)*conv,apogee:(meanMoon-C63/(Number(R)/10000/F))*conv};
rates.nodeYears=360/Math.abs(rates.rahu)/Y;rates.apogeeYears=360/rates.apogee/Y;
function sequential(opt={},auto=true){const changes=[],fails=[];let prev=null,lastLen=0,run=0;
for(const x of seq){let e=auto&&eclipse(x,opt).visible,b=e?0:x.season-x.day;
function test(v){if(!prev)return true;let l=x.day+v-prev.d,rr=l===lastLen?run+1:1;return (l===29||l===30)&&rr<=(l===30?3:2)}
if(!test(b)){if(!e&&test(1-b))b=1-b;else fails.push(x.i)}
if(prev){let l=x.day+b-prev.d;run=l===lastLen?run+1:1;lastLen=l}prev={d:x.day+b};x.dp=prev.d;if(x.dp!==x.season)changes.push(x.i)}
for(let x of arr)if(x.dp===undefined)x.dp=x.season;labs.dp=labels("dp");return {changes,fails,ass:assess("dp")}}
const opts=[{}, {time:0},{time:-1},{speed:"instant"}];
const out=opts.map(opt=>({opt,visible:seq.filter(x=>eclipse(x,opt).visible).map(x=>x.i),dp:solve({auto:true,opt}),cancel:solve({policy:"cancel",auto:true,opt}),seq:sequential(opt)}));
const advances=speeds.map((v,i)=>i<speeds.length-1?speeds[i+1]-v:null);
console.log(JSON.stringify({rates,out,advances,seqbase:sequential({},false)},null,2));