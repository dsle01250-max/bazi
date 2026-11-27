// GZ67: reconstruct four retained table boundaries; test shared year-index shift.
// Source: Yuan shi 54, Ming shi 36, Gujin lüli kao 58, Tushu bian 21.
// GZ66 frozen noon phases; no change to historical calendar.
const names=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"];
const y=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75];
const m=[12.74,9.45,16.21,5.42,6.2,17.81,9.58,23.63,6.98,11.25,9.1,16.13,18.44,9.33,17.74,12.23,15.63,10.95,16.35,.05,10.24,31.23,2.13,13.15,6.38,18,20.22,18.68];
const rows=[["气","觜",4964.8592,28,1],["孛","翼",2281.9058,8.848492,1],["罗","柳",2445.2247,18.59910776,-1],["计","女",5843.4007,18.59910776,-1]];
const stars=[["气",7489.1704,10227.1792,28,1,"张",14],["孛",1001.6236,3231.9684,8.848492,1,"危",13],["罗",1490.209,6793.4432,18.59910776,-1,"角",7]];
const sum=a=>a.reduce((a,b)=>a+b,0),mod=(x,n)=>(x%n+n)%n,wrap=x=>mod(x+180,360)-180,Y=365.2425,P=29.530593;
function system(w){let C=sum(w),O=sum(w.slice(0,6));function coord(s,d=0){return sum(w.slice(0,names.indexOf(s)))+d}
function calc(shift){return stars.map(([k,p,P,r,d,t,v])=>{let q=mod(O+d*mod(p+shift,P)/r,C),z=q,i=0;while(z>=w[i])z-=w[i++];let e=wrap((q-coord(t,v))*360/C);return {k,s:names[i],d:z,res:e,rawResidual:e*C/360}})}
let checks=rows.map(([k,s,t,r,dir])=>{let i=names.indexOf(s),z=coord(s)+(dir<0?w[i]:0),arc=mod((z-O)*dir,C);return {k,s,arc,observed:t/r,pred:arc*r,deltaDays:arc*r-t,deltaArc:arc-t/r}});
const scans=[-2,-1,0,1,2].map(n=>({years:n,stars:calc(n*Y)}));
const intervals=calc(-Y).map((x,i)=>{let [k,p,P,r,d,t,v]=stars[i],s=d/r,e=x.rawResidual;return {k,floor:[-e/s,(1-e)/s].sort((a,b)=>a-b),nearest:[(-.5-e)/s,(.5-e)/s].sort((a,b)=>a-b)}});
const intersect=key=>[Math.max(...intervals.map(x=>x[key][0])),Math.min(...intervals.map(x=>x[key][1]))];
return {C,O,checks,scans,intervals,intersectFloor:intersect("floor"),intersectNearest:intersect("nearest"),halfMonth:calc(-Y+P/2),oneMonthBefore:calc(-Y-P),oneMonthAfter:calc(-Y+P)}
}
const out={yuan:system(y),ming:system(m),groups:[0,7,14,21].map(i=>sum(y.slice(i,i+7))),ziZuiWidth:(43.768-42.368)/28};
if(Math.abs(out.yuan.C-365.2575)>1e-9||Math.max(...out.yuan.checks.map(x=>Math.abs(x.deltaArc)))>.00111||out.yuan.halfMonth.map(x=>x.s+Math.floor(x.d)).join("|")!=="张14|危13|角7"||out.yuan.intersectNearest[0]<=out.yuan.intersectNearest[1])throw Error("GZ67 regression");
console.log(JSON.stringify(out,null,2));