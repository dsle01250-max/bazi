function experiment(){
const s=(p,d,m,x,w=0)=>p*108000+d*3600+m*60+x+w/60, mod=x=>((x%1296000)+1296000)%1296000;
const e=[s(5,26,27,48,53),s(8,1,15,45,38),s(5,22,57,37,33)],v=[47435.0234086,401.070226,-190.63863];
const target=[s(5,17,28,16,19),s(9,24,19,31,56),s(5,15,30,16,5)];
const root=(n)=>{let d=Math.floor(32.12254+n*365.24233442)-32;return {n,d,root:e.map((x,i)=>mod(x+d*v[i]))}};
const x=root(19), day45=v.map(a=>mod(Math.abs(a)*45)), dailyTarget=[s(7,22,56,16,3),s(0,5,0,48,10),s(0,2,22,58,44)];
const recur=(n)=>{let a=e.slice(), days=0;for(let k=1;k<=n;k++){let d=root(k).d-days;days+=d;a=a.map((x,i)=>Math.round(mod(x+v[i]*d)*60)/60)}return a};
const rad=Math.PI/180,M=(36+10/60)*rad, E=2*Math.atan2(.0169*Math.sin(M),1-.0169*Math.cos(M))+(Math.atan2(Math.sin(M)/.999857185,Math.cos(M))-M), solar=E/rad*3600;
const avg=[-710,1196,-570].map(k=>k*solar/6973), avgAlt=[-710*solar/6973,1196*solar/6913,-570*solar/6913];
const interp=(a,b,t)=>a+Math.sign(b-a)*Math.round(Math.abs(b-a)*t);
const low=interp(17211,17197,.3), mid=interp(21963,21946,.3), initial=interp(low,mid,22751/117315);
const flat=17211+(17197-17211)*.3+((21963+(21946-21963)*.3)-(17211+(17197-17211)*.3))*22751/117315;
let order={diff:0,max:0,witness:null};for(let i=0;i<=10;i++)for(let j=0;j<=1000;j++){let t=i/10,u=j/1000;let a=interp(interp(17211,17197,t),interp(21963,21946,t),u),b=interp(interp(17211,21963,u),interp(17197,21946,u),t);let d=a-b;if(d)order.diff++;if(Math.abs(d)>order.max){order.max=Math.abs(d);order.witness={i,j,a,b}}}
const secondAvg=interp(114,116,.5)+Math.round(12*923/1014),thirdAvg=-interp(39,38,46/60), second=- (715+Math.round(85*923/1014));
const checks=[x.root.every((a,i)=>Math.abs(a-target[i])<1/60),day45.every((a,i)=>Math.abs(a-dailyTarget[i])<1/60),root(91).d===33237,root(92).d===33602,low===17207,mid===21958,initial===18128,secondAvg===126,thirdAvg===-38,second===-792,order.diff>0,avg.every((a,i)=>Math.round(a)===[-426,718,-342][i]),Math.round(avgAlt[1])===724,Math.round(avgAlt[2])===-345];
if(!checks.every(Boolean))throw Error(JSON.stringify(checks));return {e,v,root19:x,target,root19diff:x.root.map((a,i)=>a-target[i]),recur19:recur(19),day45,dailyTarget,future:[root(91),root(92)],futureRecur:[recur(91),recur(92)],solar,avg,avgAlt,avgTable:[-426,718,-342],low,mid,initial,flat,order,secondAvg,thirdAvg,second,checks}
}
console.log(JSON.stringify(experiment(),null,2));
