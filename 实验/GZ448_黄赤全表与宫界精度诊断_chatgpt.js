// GZ448: transcribed tables and independent local diagnostics. No external project execution or historical whole-calendar claim.
function run(){
const R=n=>Array.from({length:n},(_,i)=>i),mod=(x,n)=>(x%n+n)%n;
const stars=[..."斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕"],red=[25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5],printed=[23,7,11,9.2572,16,18,9.5,18,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5,12.75,9.75,16.25,5.75,6,18.25,9.5];
const obs=[["子","女",3.0318,2.9507],["亥","危",12.9616,13.4717],["戌","奎",2.1498,1.3725],["酉","胃",4.0880,4.1915],["申","毕",8.2762,7.8204],["未","井",10.4644,9.4289],["午","柳",5.1526,5.0027],["巳","张",null,15.6244],["辰","轸",9.5290,9.6500],["卯","氐",1.7172,1.7451],["寅","尾",4.1554,3.8664],["丑","斗",4.8436,4.3592]];
const sum=red.reduce((a,b)=>a+b,0),cum=[0];red.forEach(x=>cum.push(cum.at(-1)+x));const q=sum/4,epoch=y=>mod(50.5+(213018017-mod((28613466+y-1106)*7937,213018017))/583200,sum);
const roundQuarter=x=>Math.round(x*4)/4;
const models=[1106,1135,1199,1211].flatMap(y=>[1000,10000].map(div=>{let z=epoch(y);
const proj=a=>{let d=mod(a-z,sum),i=Math.floor(d/q),k=Math.min(d%q,q-d%q);return a+(i%2===0?-1:1)*(101-k)*k/div};
let w=red.map((x,i)=>proj(cum[i+1])-proj(cum[i])),rounded=w.map((x,i)=>i===3?roundQuarter(x)+.0072:roundQuarter(x));return {y,div,z,match:rounded.filter((x,i)=>Math.abs(x-printed[i])<1e-8).length,mae:w.reduce((a,x,i)=>a+Math.abs(x-printed[i]),0)/28,roundedSum:rounded.reduce((a,b)=>a+b,0),width:w,rounded,mismatches:stars.map((star,i)=>({star,calculated:w[i],rounded:rounded[i],printed:printed[i]})).filter(x=>Math.abs(x.rounded-x.printed)>1e-8)}}));
const rows=obs.map(([p,star,r,h],i)=>{let v=mod(50.5+(i-.5)*sum/12,sum),j=cum.findIndex((x,k)=>k<28&&x<=v&&v<cum[k+1]);if(stars[j]!==star)throw Error("star");let rr=v-cum[j],implied=r===null?null:h/r*red[j], nearest=implied===null?null:roundQuarter(implied),ratio=r===null?null:r*nearest/red[j],pred=rr*printed[j]/red[j];return {p,star,r,h,rr,redErr:r===null?null:rr-r,printedWidth:printed[j],implied,nearest,ratio,ratioErr:ratio===null?null:ratio-h,pred,err:pred-h}});
const score=xs=>({n:xs.length,mae:xs.reduce((a,b)=>a+Math.abs(b),0)/xs.length,max:Math.max(...xs.map(Math.abs))});
// Isolate exact mean qi span vs text ratio, same selected lunar values from GZ447.
// No full external-table integration; no independent rounding choice.
const rateCases=[
["1134十一",7290,2662626,119,1811,3.3538408779149336,-708,323,385,1,1,4404,-2950.8085983328187],
["1134十二",7290,2662626,119,1811,2.4474622770919066,0,385,323,-1,1,982,-2871.4509679012344],
["1135五月",7290,2662626,119,1811,12.227674897119329,385,385,323,1,-1,2320,2961+38*.006754732510288/(4854/7290)],
["1167纪元",7290,2662626,119,1811,13.107098765432113,-385,385,323,1,1,4486,1038.9582220850482],
["1167统元",6930,2531138,55,837,13.109824434824475,-371,371,310,1,1,4299,980.3501534199136]];
const precision=rateCases.map(([label,D,Y,mul,div,u,start,a,b,dir,sign,r,lunar])=>{const solar=rate=>{let center=a*rate,delta=Math.abs(a-b)*rate*rate*dir,first=center-delta*(1/rate-1)/2,d=Math.floor(u),f=u-d;return start+sign*(d*first+delta*d*(d-1)/2+f*(first+delta*d))};const v=[mul/div,24*D/Y].map(rate=>{let s=solar(rate),rem=mod(r+lunar+s,D);return {rate,solar:s,rem,hour:rem*24/D,marginSeconds:(rem-.75*D)*86400/D}});return {label,original:v[0],exactQi:v[1],deltaSeconds:(v[1].hour-v[0].hour)*3600}});
const out={sum,printedSum:printed.reduce((a,b)=>a+b,0),models,rows,redScore:score(rows.filter(x=>x.r!==null).map(x=>x.redErr)),printedRatioScore:score(rows.map(x=>x.err)),impliedQuarterScore:score(rows.filter(x=>x.r!==null).map(x=>x.ratioErr)),missingRed:rows.find(x=>x.r===null),precision,notes:"1106/1135 Jiyuan epoch not proven epoch of printed table; 1199/1211 extrapolated Jiyuan not Tongtian/Kaixi. 11 observed red entries. yellow井 primary 9.4289; 四库9.4189. inferred widths inverse diagnostics not independent predictions. Exact qi sensitivity holds local lunar corrections fixed; external code not executed."};
if(models[0].match!==27||models[1].match!==5||models[2].match!==27||out.redScore.n!==11||Math.abs(out.sum-out.printedSum)>1e-9||models[0].mismatches[0].star!=="室")throw Error("regression");
return out;
}
console.log(JSON.stringify(run(),null,2));
