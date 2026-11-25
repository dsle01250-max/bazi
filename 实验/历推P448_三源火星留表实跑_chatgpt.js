function run(gt,bat,ku){
const sex=x=>{let [a,b]=x.split(":").map(Number);return a*60+b},g=gt.split(" ").map(sex),k=ku.split(" ").map(x=>9000+sex(x)),b=bat.map(x=>x[1]),D=Math.PI/180,w=x=>(x%360+360)%360,fold=x=>Math.abs(w(x+180)-180);
const stat=a=>({n:a.length,mae:a.reduce((s,v)=>s+Math.abs(v),0)/a.length,rmse:Math.sqrt(a.reduce((s,v)=>s+v*v,0)/a.length),max:a.reduce((s,v)=>Math.max(s,Math.abs(v)),0),bias:a.reduce((s,v)=>s+v,0)/a.length,exact:a.filter(v=>Math.abs(v)<1e-8).length});
function center(k){let c=Math.cos(k*D),s=Math.sin(k*D),rho=-6*c+Math.sqrt(3600-36*s*s),x=12+rho*c,y=rho*s;return {d:Math.hypot(x,y),trueK:Math.atan2(y,x)/D}}
function inv(t){let lo=0,hi=180;for(let i=0;i<50;i++){let m=(lo+hi)/2;if(center(m).trueK<t)lo=m;else hi=m}return (lo+hi)/2}
function tab(t){t=fold(t)/6;let i=Math.floor(t);return i===30?g[30]:g[i]+(g[i+1]-g[i])*(t-i)}
function pred(t,typ,coord){let d=center(coord==="true"?inv(t):t).d,asin=x=>Math.asin(39.5/x),p=typ==="dist"?Math.abs(d-60)/6:Math.abs(asin(d)-asin(60))/Math.abs(asin(d>=60?66:54)-asin(60));return 9789+(d>=60?-341:360)*p}
const rows=b.map((v,i)=>({x:6*(i+1),g:g[i+1],b:v,k:k[i],bk:k[i]-v,bg:v-g[i+1],kg:k[i]-g[i+1]}));
const nodes=rows.filter(x=>x.x%30===0),other=rows.filter(x=>x.x%30!==0);
function diff(y){return y.slice(1).map((v,i)=>v-y[i])}
function shape(y){let first=diff(y),second=diff(first);return {first,second,zeroSecond:second.filter(x=>x===0).length,roughness:diff(second).reduce((s,v)=>s+Math.abs(v),0)}}
const mid=rows.filter(x=>x.x%12===6&&x.x>6&&x.x<180).map(x=>({x:x.x,resB:x.b-(b[x.x/6-2]+b[x.x/6])/2,resK:x.k-(k[x.x/6-2]+k[x.x/6])/2,resG:x.g-(g[x.x/6-1]+g[x.x/6+1])/2}));
const models=[];for(let coord of ["mean","true"])for(let typ of ["dist","angle"])models.push({coord,typ,b:stat(rows.map(x=>x.b-pred(x.x,typ,coord))),k:stat(rows.map(x=>x.k-pred(x.x,typ,coord)))});
const coords=[["same",x=>x],["true_to_mean",x=>inv(x)],["mean_to_true",x=>center(x).trueK],["literal_plus47",x=>fold(x+47)],["literal_minus47",x=>fold(x-47)]].map(([name,fn])=>({name,b:stat(rows.map(x=>x.b-tab(fn(x.x)))),k:stat(rows.map(x=>x.k-tab(fn(x.x))))}));
const segments=[];for(let start=30;start<180;start+=30){let ix=start/6-1,y=rows.slice(ix,ix+6),s=diff(diff(y.map(x=>x.k)));segments.push({start,end:start+30,second:s,spread:Math.max(...s)-Math.min(...s)})}
const alt=rows.map(x=>x.x===90?{...x,b:x.b+3,bk:x.bk-3}:x);
if(g.length!==31||b.length!==30||k.length!==30||bat.some(x=>x[1]+x[2]!==21600))throw Error("input");
return {rows,stats:{bg:stat(rows.map(x=>x.bg)),kg:stat(rows.map(x=>x.kg)),bk:stat(rows.map(x=>x.bk)),nodes:stat(nodes.map(x=>x.bk)),other:stat(other.map(x=>x.bk)),alt90:stat(alt.map(x=>x.bk))},nodes,mid,midStats:{b:stat(mid.map(x=>x.resB)),k:stat(mid.map(x=>x.resK)),g:stat(mid.map(x=>x.resG))},shape:{g:shape(g.slice(1)),b:shape(b),k:shape(k)},models,coords,segments}
}
const gt="157:28 157:29 157:34 157:41 157:50 158:02 158:18 158:34 158:55 159:17 159:42 160:10 160:39 161:10 161:44 162:18 162:54 163:31 164:09 164:47 165:25 166:03 166:37 167:08 167:39 168:04 168:28 168:46 168:59 169:08 169:09",bat=[[6,9453,12147],[12,9457,12143],[18,9467,12133],[24,9477,12123],[30,9495,12105],[36,9513,12087],[42,9537,12063],[48,9561,12039],[54,9591,12009],[60,9621,11979],[66,9656,11944],[72,9691,11909],[78,9729,11871],[84,9767,11833],[90,9802,11798],[96,9837,11763],[102,9871,11729],[108,9905,11695],[114,9939,11661],[120,9971,11629],[126,10001,11599],[132,10031,11569],[138,10057,11543],[144,10081,11519],[150,10101,11499],[156,10121,11479],[162,10133,11467],[168,10145,11455],[174,10150,11450],[180,10154,11446]],ku="7:35 7:42 7:51 8:02 8:15 8:32 8:53 9:19 9:48 10:21 10:56 11:32 12:08 12:46 13:25 14:02 14:37 15:11 15:42 16:11 16:39 17:06 17:32 17:57 18:21 18:40 18:54 19:05 19:12 19:15";
const a=run(gt,bat,ku),b=run(gt,bat,ku);if(JSON.stringify(a)!==JSON.stringify(b))throw Error('repeat');console.log(JSON.stringify(a,null,2));
