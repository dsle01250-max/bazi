// GZ447: local daily-rate interpretation with competing quantization and mean-solar dawn proxy; ancient parabolic coordinate mapping without quarter-degree table rounding. NOT complete official calendar.
function run(){
const mod=(x,n)=>(x%n+n)%n,names=i=>"甲乙丙丁戊己庚辛壬癸"[mod(i,10)]+"子丑寅卯辰巳午未申酉戌亥"[mod(i,12)];
const cfg={J:{D:7290,Y:2662626,P:215278,T:2008730990n,ref:1106,n:28613466,base:15,mul:119,div:1811},T:{D:6930,Y:2531138,P:204647,T:1909532563n,ref:1135,n:94251591,base:0,mul:55,div:837}};
const specs=[["1134十一","J",1135,0,22,-708,323,385,1,42],["1134十二","J",1135,1,0,0,385,323,1,11],["1135五月","J",1135,7,11,385,385,323,-1,10],["1167十一纪元","J",1168,0,23,-385,385,323,1,0],["1167十一统元","T",1168,0,23,-371,371,310,1,1]];
function runSolar(c,u,k,start,a,b,sgn,mode){const rnd=x=>mode==="integer"?Math.trunc(x):mode==="hundredth"?Math.trunc(x*100)/100:x;const m=rnd(a*c.mul/c.div),n=rnd(b*c.mul/c.div),diff=Math.abs(m-n),d=rnd(diff*c.mul/c.div);let slope=k===0?-d:d;let init=rnd(m-slope*(c.div/c.mul-1)/2);const day=Math.floor(u),f=u-day;let corr=start+sgn*(day*init+slope*day*(day-1)/2+f*(init+slope*day));return {corr:rnd(corr),m,n,d,slope,init,day,f};}
const rows=specs.map(([label,key,y,i,k,start,a,b,sgn,expected])=>{const c=cfg[key],N=BigInt(c.n+y-c.ref),Q=N*BigInt(c.Y),p=Q-Q%BigInt(c.P)+BigInt(i*c.P),r=Number(p%BigInt(c.D)),idx=mod(Number(p/BigInt(c.D)%60n)+c.base,60),qi=Number((p-Q+BigInt(c.Y)*2n)%BigInt(c.Y))/c.D,tr=Number(p*10000n%c.T)/(c.D*10000),actualK=Math.floor(qi/(c.Y/c.D/24)),u=qi-actualK*c.Y/c.D/24;
if(k!==actualK)throw Error("segment mismatch");
let lunar;if(key==="T")lunar=820+598*(tr-15);else if(label==="1134十一")lunar=-(2939+60*(tr-6)/(6478/7290));else if(label==="1134十二")lunar=-2906+229*(tr-8);else if(label==="1167十一纪元")lunar=867+643*(tr-15);else lunar=2961+38*(tr-20)/(4854/7290);
let threshold=c.D*.75,summer=null;if(label==="1135五月"){const x=182.6218-qi, w=91.3109-x-x*(91.3109-x)/400,dec=w*(182.6218-w)/348.856, sunrise=1822.5-dec*3630/239;threshold-=(1822.5-sunrise)/3;summer={x,w,dec,sunrise,threshold,thresholdHour:threshold*24/c.D,notes:"mean solar phase proxy rather than full noon true longitude"};}
const model=["continuous","hundredth","integer"].map(mode=>{let s=runSolar(c,u,k,start,a,b,sgn,mode),l=mode==="integer"?Math.trunc(lunar):mode==="hundredth"?Math.trunc(lunar*100)/100:lunar,total=r+s.corr+l,carry=Math.floor(total/c.D),rem=mod(total,c.D),hour=rem*24/c.D,adv=rem>=threshold?1:0;return {mode,solar:s,lunar:l,total,carry,rem,hour,normalized:rem*10000/c.D,marginMinutes:(rem-threshold)*1440/c.D,day:names(idx+carry),at18:names(idx+carry+(hour>=18?1:0)),seasonal:names(idx+carry+adv),match:mod(idx+carry+adv,60)===expected}});
return {label,key,y,i,mean:names(idx),r,qi,u,tr,expected:names(expected),summer,model};});
const w=[25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5];
const stars=[..."斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕"];
const sum=w.reduce((a,b)=>a+b,0), q=sum/4, z=2.311225994512995;const cum=[0];w.forEach(v=>cum.push(cum.at(-1)+v));
function proj(a){let d=mod(a-z,sum),i=Math.floor(d/q),x=d%q,k=Math.min(x,q-x),delta=(101-k)*k/1000,sgn=i%2===0?-1:1;return a+sgn*delta;}
let mapped=w.map((x,i)=>({star:stars[i],red:x,yellow:proj(cum[i+1])-proj(cum[i])}));
let boundaries=Array.from({length:12},(_,i)=>{let v=mod(50.5+(i-.5)*sum/12,sum),k=cum.findIndex((x,j)=>j<28&&x<=v&&v<cum[j+1]);let red=v-cum[k],yellow=red*mapped[k].yellow/w[k],direct=proj(v)-proj(cum[k]);return {palace:"子亥戌酉申未午巳辰卯寅丑"[i],star:stars[k],red,yellow,direct,diff:yellow-direct}});
const out={rows,spatial:{sum,q,z,mapped,boundaries,yellowSum:mapped.reduce((a,x)=>a+x.yellow,0),maxDifference:Math.max(...boundaries.map(x=>Math.abs(x.diff)))},notes:"Daily solar rate reading and truncation are candidates; no full historical integer rounding, consecutive month or eclipse rule; no exact palace historical table match asserted."};
if(rows[2].model.some(x=>x.at18!=="癸酉"||x.seasonal!=="甲戌")||rows[3].model.filter(x=>x.match).length!==1||rows[4].model.some(x=>!x.match)||Math.abs(out.spatial.sum-out.spatial.yellowSum)>1e-8)throw Error("regression");
return out;
}
console.log(JSON.stringify(run(),null,2));
