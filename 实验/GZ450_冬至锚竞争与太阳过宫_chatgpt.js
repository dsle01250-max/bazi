// GZ450: ancient parameter arithmetic and conditional local solar-position models; no historical exact engine implied.
function run(){
const mod=(x,n)=>(x%n+n)%n, name=j=>"甲乙丙丁戊己庚辛壬癸"[mod(j,10)]+"子丑寅卯辰巳午未申酉戌亥"[mod(j,12)], jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083};
const N=7848187n, t=3847, dist=t-3830, adj=Math.round(Math.round(dist*127/100)/100*dist),Q=t*4382910-237811-adj,KQ=N*6172608n,date0=jdn(1211,1,17),near=jdn(1210,12,15);
const winter=(val,D)=>{let idx=mod(Math.floor(val/D),60),j=near+mod(idx-mod(near+49,60)+30,60)-30;return {gz:name(idx),hour:mod(val,D)*24/D,dayOffset:j-date0,jdn:j}};
const Wt=winter(Q,12000),Wk=winter(Number(KQ),16900);
const base=[25,7.25,11.25,9.25,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5], stars=[..."斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕"];
const pre=(a,scale,y)=>{let p=scale===100?617285901n:61728591n,s=scale===100?25101n:2511n,n=7848183n+BigInt(y-1207);return 43.5+a-Number(n*s%p)/(16900*scale)};
const wrap=(x,P)=>mod(x+P/2,P)-P/2,zt=wrap(50.5+mod(Q+338920,4383090)/12000,365.2575);
const params=[{label:"统天Q+周天差",z:zt,W:Wt,period:365.2575,Y:4382910/12000,table:[0,7000,12840,17470],method:"anchor hypothesis"},{label:"开禧虚五百进秒",z:pre(5,100,1211),W:Wk,period:365.2579,Y:6172608/16900,table:[0,7445,13396,17920],method:"阮元虚五 hypothesis"},{label:"开禧虚七百进秒",z:pre(7,100,1211),W:Wk,period:365.2579,Y:6172608/16900,table:[0,7445,13396,17920],method:"anchor control"},{label:"开禧虚五十进秒",z:pre(5,10,1211),W:Wk,period:365.2579,Y:6172608/16900,table:[0,7445,13396,17920],method:"unit negative control"},{label:"开禧虚七十进秒",z:pre(7,10,1211),W:Wk,period:365.2579,Y:6172608/16900,table:[0,7445,13396,17920],method:"unit negative control"}];
const rows=params.map(p=>{const w=base.slice();w[3]+=p.period-365.25;let c=[0];w.forEach(x=>c.push(c.at(-1)+x));let q=p.period/4;function F(x){let a=mod(x-p.z,p.period),i=Math.floor(a/q),k=Math.min(a%q,q-a%q);return x+(i%2===0?-1:1)*(101-k)*k/1000}
const z=p.z, rw=mod(50.5+23*15.2191,p.period),widths=w.map((x,i)=>F(c[i+1])-F(c[i])),target=F(c[2])+(rw-c[2])*widths[2]/w[2],targetRaw=F(c[2])+2.9507,dist=target-F(z),distRaw=targetRaw-F(z),qi=p.Y/24;
const advance=(d,type)=>{let i=Math.floor(d/qi),u=d-i*qi;if(i<0||i>2)return null;let a=(p.table[i+1]-p.table[i])/qi,b=i===0?a:(p.table[i]-p.table[i-1])/qi,slope=(a-b)/qi;let anomaly=(p.table[i]+a*u+(type==="smooth"?slope*u*(u-qi)/2:0))/10000;return d+anomaly+(type==="scaled"?d*(p.period-p.Y)/p.Y:0)};
const cross=(d,type)=>{if(d<0||d>advance(3*qi-1e-8,type))return null;let a=0,b=3*qi-1e-8;for(let i=0;i<60;i++){let m=(a+b)/2;if(advance(m,type)<d)a=m;else b=m;}let elapsed=(a+b)/2,hours=24*(p.W.dayOffset+p.W.hour/24+elapsed);return {elapsed,hours,hit:hours>=-72&&hours< -48}};
const samples=[-72,-48,0,6,12,18,24].map(h=>{let d=h/24-p.W.dayOffset-p.W.hour/24,v=advance(d,"linear");return {h,d,yellowFromNiu:v===null?null:F(z)+v-F(c[1]),yellowFromNv:v===null?null:F(z)+v-F(c[2])}});
return {...p,rw,dist,distRaw,nvWidth:widths[2],predictedH:(rw-c[2])*widths[2]/w[2],crossLinear:cross(dist,"linear"),crossSmooth:cross(dist,"smooth"),crossScaled:cross(dist,"scaled"),crossPrinted:cross(distRaw,"linear"),samples}});
const anchorControls=[1207,1208,1211].flatMap(y=>[100,10].flatMap(scale=>[5,7].map(a=>{let z=pre(a,scale,y);return {y,scale,a,z,inJi:z>=-10.5&&z<0}})));
const tongControls=[["气定积+周天差",Q+338920],["气定积−周天差",Q-338920],["未减气差+周天差",t*4382910+338920],["未减气差−周天差",t*4382910-338920]].map(([model,v])=>({model,z:wrap(50.5+mod(v,4383090)/12000,365.2575)}));
const out={Q,adj,Wt,Wk,rows,anchorControls,tongControls,notes:"Tongtian anchor formula Q+offset is unverified, not original; Kaixi upper epoch 5 conjectural; smooth and linear interpolations are proxies, not exact day algorithm. 0 refers 1211 Jan17 LMT-like calendar day; no modern fit. 1207 epoch year means previous winter; 1208 covers civil 1207 winter. 10-based seconds control inconsistent with period-scale conventions."};
if(rows.filter(x=>x.crossLinear?.hit).length!==2||!anchorControls.filter(x=>x.a===5&&x.scale===100).every(x=>x.inJi)||anchorControls.some(x=>x.scale===10&&x.inJi)||rows[1].crossLinear.hit)throw Error("regression");
return out;
}
console.log(JSON.stringify(run(),null,2));
