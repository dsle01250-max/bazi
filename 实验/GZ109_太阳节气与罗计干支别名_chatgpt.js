// GZ109 V8: source-internal coordinate and conditional annual alias tests.
const names="奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕 斗 牛 女 虛 危 室 壁".split(" "),w=[17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10],p=(s,d)=>w.slice(0,names.indexOf(s)).reduce((a,b)=>a+b,0)+d;
const rows=[["斗",9],["牛",1],["女",8],["危",2],["危",17],["室",15],["奎",3],["婁",1],["胃",3],["昴",4],["畢",8],["參",6],["井",12],["井",27],["柳",10],["張",4],["張",19],["翼",16],["軫",12],["角",8],["氐",10],["氐",16],["尾",6],["箕",4]];
const x=rows.map(([s,d])=>p(s,d)),mod=(a,m)=>((a%m)+m)%m,wrap=(a,m)=>mod(a+m/2,m)-m/2,rms=e=>Math.sqrt(e.reduce((s,a)=>s+a*a,0)/e.length);
console.log({x,steps:x.map((v,i)=>mod(x[(i+1)%24]-v,365))});
for(const [C,v] of [[360,15],[365,15],[365,365/24],[365.25,365.25/24]]){let e=x.map((a,i)=>wrap(a-x[0]-i*v,C));console.log({C,v,rmse:rms(e),exclude20:rms(e.filter((_,i)=>i!==20)),e20:e[20]});}
const R=p("井",20)-p("軫",10),K=p("氐",2)-p("牛",5);
console.log({R,K,relative:K-R,scaled:[R,K,K-R].map(v=>v*360/365),idealDelta:wrap(-360*5*60/93,360),rawRateDelta:[wrap(-1160,360),wrap(2442,360)]});
console.log({cross62:[0,3,7].map((v,i)=>({q:i,table:v,raw:i*3.4,err:v-i*3.4})),idealAliases:new Set(Array.from({length:31},(_,i)=>[mod(-5*60*i,93),mod(7*60*i,62)].join(","))).size,rawAliases:new Set(Array.from({length:180},(_,i)=>[mod(-1160*i,360),mod(2442*i,360)].join(","))).size});
let a=[20,18,17,15,13,12,10,9,7,5,4,2],b=[24,22,21,19,17,16,14,13,11,9,8,6];console.log([1.6,58/36,1800/1116,365.25/360*1800/1116,365.25/19/12].map(r=>({r,rmse:rms([a,b].flatMap(a=>a.slice(1).map((v,i)=>a[0]-v-r*(i+1))))})));