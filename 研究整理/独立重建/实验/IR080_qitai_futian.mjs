const mod=(x,m)=>(x%m+m)%m, C=365.25, Y=365.2436,M=29.5305, rMoon=1+Y/M, rEl=Y/M;
const round=x=>Math.round(x*1e8)/1e8, delta=(a,b)=>mod(a-b+C/2,C)-C/2;
const q=(n,L)=>{n=mod(n,2*L);return n<L?n*(L-n):-(n-L)*(2*L-n)};
const table=[ // Isahaya 2013 p182, first column pairs in integer funk radix60
[0,0],[0,40],[1,20],[1,59],[2,38],[3,17],[3,55],[4,32],[5,9],[5,46],[6,22],[6,58],[7,33],[8,8],[8,43],[9,17],[9,50],[10,23],[10,56],[11,28],[12,0],[12,31],[13,2],[13,33],[14,3],[14,32],[15,1],[15,30],[15,58],[16,26],
[16,53],[17,20],[17,47],[18,13],[18,38],[19,3],[19,28],[19,52],[20,16],[20,39],[21,2],[21,25],[21,47],[22,8],[22,29],[22,50],[23,10],[23,30],[23,49],[24,8],[24,27],[24,45],[25,2],[25,19],[25,36],[25,52],[26,8],[26,23],[26,38],[26,53],
[27,7],[27,20],[27,33],[27,46],[27,58],[28,10],[28,21],[28,32],[28,43],[28,53],[29,2],[29,11],[29,20],[29,28],[29,36],[29,43],[29,50],[29,57],[30,3],[30,8],[30,13],[30,18],[30,22],[30,26],[30,29],[30,32],[30,35],[30,37],[30,38],[30,39],[30,40],[30,40]];
const solarTable=table.map(([a,b],n)=>({n,obs:60*a+b,trunc:Math.floor(2*n*(182-n)/9),nearest:Math.round(2*n*(182-n)/9)}));
const widths=[24,7.5,11,10.25,18,17,10,17.5,13,14.5,11,16,1,9,30,3,14,7,19,19,18.5,13,9,16,5,5,17,10];
const names='斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕';
const starts=Object.fromEntries([...names].map((x,i)=>[x,mod(272.94+widths.slice(0,i).reduce((s,v)=>s+v,0),C)]));
const obs=[['危',6,34,68],['室',1,87,29],['室',15,20,43],['奎',1,30,43],['奎',14,17,29],['娄',9,31,0],['胃',8,71,57],['昴',6,39,0],['毕',7,33,29],['参',2,18,43],['井',5,25,57],['井',17,55,85],['鬼',0,9,27],['柳',9,85,81],['张',1,85,57]].map(([x,d,m,s])=>mod(starts[x]+d+m/100+s/10000,C));
const models={M700:n=>q(n,124)/700,Qrelative:n=>q(n,124)*rEl/10000,Qmoon:n=>q(n,124)*rMoon/10000,linear:n=>0};
const results={};for(const [name,fn] of Object.entries(models)){for(const anchor of [0,1]){const a=50+9*anchor,base=obs[anchor]-fn(a);let rows=obs.map((o,i)=>{let p=mod(base+13.37*(i-anchor)+fn(50+9*i),C);return {day:i+1,obs:round(o),phase:mod(50+9*i,248),pred:round(p),error:round(delta(p,o))}});let hold=rows.slice(anchor+1);results[name+'_'+(anchor+1)]={mae:round(hold.reduce((s,r)=>s+Math.abs(r.error),0)/hold.length),max:round(Math.max(...hold.map(r=>Math.abs(r.error)))),within0001:hold.filter(r=>Math.abs(r.error)<=.0001).length,n:hold.length,rows};}}
const diff2=obs.slice(2).map((o,i)=>round(delta(o,obs[i+1])-delta(obs[i+1],obs[i])));
const convert=(name,L,fa,ft)=>{const a=fa(L/2),t=ft(L/2);return {name,angularMaxChinese:round(a),angularMaxModern:round(a*360/C),qitaiFunks:round(t),qitaiAngleRelativeChinese:round(t*rEl/10000),qitaiAngleMoonChinese:round(t*rMoon/10000),ratioRelative:round(t*rEl/10000/a),ratioMoon:round(t*rMoon/10000/a),requiredRateChinese:round(a*10000/t),expectedFunksRelative:round(a*10000/rEl),expectedFunksMoon:round(a*10000/rMoon)}};
const out={scope:'conditional published table reproduction; no epoch recovery or blind history; Q lunar magnitudes aligned to ephemeris sign by inversion of conjunction correction',rEl,rMoon,C,widthSum:widths.reduce((s,v)=>s+v,0),solarTable:{n:table.length,trunc:solarTable.filter(r=>r.obs===r.trunc).length,nearest:solarTable.filter(r=>r.obs===r.nearest).length,errors:solarTable.filter(r=>r.obs!==r.trunc)},convert:[convert('solar',182,n=>q(n,182)/3300,n=>Math.floor(2*q(n,182)/9)),convert('lunar',124,n=>q(n,124)/700,n=>q(n,124))],phaseAfter29:mod(50+29*9,248),foldedAfter29:124-mod(50+29*9,248),diff2,results};
console.log(JSON.stringify(out,null,2));
