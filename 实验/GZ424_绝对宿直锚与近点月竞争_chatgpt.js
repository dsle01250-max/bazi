function run(){
const mod=(x,n)=>(x%n+n)%n,N=[..."室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危"],S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",W="一二三四五六日";
const jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083};
const date=j=>{let c=j+32082,d=Math.floor((4*c+3)/1461),e=c-Math.floor(1461*d/4),m=Math.floor((5*e+2)/153);return [d-4800+Math.floor(m/10),m+3-12*Math.floor(m/10),e-Math.floor((153*m+2)/5)+1]};
const gz=j=>S[mod(j+49,10)]+B[mod(j+49,12)], desc=j=>({jdn:j,date:date(j),gz:gz(j),weekday:W[mod(j,7)]});
const p=jdn(930,10,3),epoch=jdn(660,2,16),a=22073,b=15873,D=a-b;
const periods={dayan:6701279/(3040*80),futian_raw:27.5535,futian_reconstructed:27.5544,modern_anom:27.55455,synodic:29.53059,sidereal:27.32166,draconic:27.21222,tropicalYear:365.2422};
const comp=Object.entries(periods).map(([name,T])=>{let k=Math.round(D/T);return {name,T,k,days:k*T,residual:D-k*T,cycles:D/T,aQuotient:Math.floor(a/T),bQuotient:Math.floor(b/T),aRemainder:mod(a,T),bRemainder:mod(b,T)}});
const source=[{m:6,g:"甲辰",len:30,n:null},{m:7,g:"甲戌",len:29,n:"参"},{m:8,g:"癸卯",len:29,n:"井"},{m:9,g:"壬申",len:30,n:"鬼"},{m:10,g:"壬寅",len:29,n:"星"},{m:11,g:"辛未",len:30,n:"张"},{m:12,g:"辛丑",len:29,n:"轸"}];
let anchor=jdn(1171,10,31),idx=N.indexOf("星"),off=0;for(let i=3;i>=0;i--){off-=source[i].len;source[i].off=off}off=0;for(let i=4;i<source.length;i++){source[i].off=off;off+=source[i].len}
const rows=source.map(o=>({...o,...desc(anchor+o.off),pred:N[mod(idx+o.off,28)],gzHit:gz(anchor+o.off)===o.g,hit:o.n===null?null:N[mod(idx+o.off,28)]===o.n}));
const phase=mod(idx-anchor,28),predict=j=>N[mod(j+phase,28)];
const held=[["P4071",p,"房"],["Japan14",jdn(1113,1,14),"尾"],["Japan15",jdn(1113,1,15),"尾"]].map(([name,j,obs])=>({name,...desc(j),obs,pred:predict(j),sameWeek:mod(N.indexOf(obs)-N.indexOf(predict(j)),7)===0}));
const candidates=[];for(let d=jdn(1047,10,1);d<=jdn(1047,11,30);d++)if(gz(d)==="壬寅")candidates.push({...desc(d),starPhase:mod(idx-d,28),weekCompatible:mod(d,7)===mod(anchor,7)});
const finite=[...Array(28)].map((_,f)=>({f,predP:N[mod(p+f,28)],predJ14:N[mod(jdn(1113,1,14)+f,28)],predJ15:N[mod(jdn(1113,1,15)+f,28)],hits:rows.filter(x=>x.n&&N[mod(x.jdn+f,28)]===x.n).length}));
const yuan=[null,"星","张","翼","轸","角","亢",null,"房","心"].map((obs,i)=>{const j=jdn(1368,12,11)+19+i;return {lunarDay:20+i,...desc(j),obs,pred:predict(j),hit:obs===null?null:obs===predict(j)}});
const jap=2174273,inc=212105;
const futian1240={...desc(jap),inclusive:jap-epoch+1,exclusive:jap-epoch,printed:inc,mod60:inc%60,mod7:inc%7,phasePrediction:predict(jap),sourceLodge:"参",sourceWeekday:"木",note:"Japanese calendar labels not assumed same as Chinese 28-lodge cycle."};
const reconst1164={yearDays:18408348/504/100,synodic:(48.0942-23.2576+300)/11,anomRaw:29.5306-(25.8328-4.0846)/11,anomCorrected:29.5306-(25.8328-4.0946)/11,qiResponse:433335-34800,runRemainder:1840834800%295306,turnRemainder:1840642298%275544,turnResponse:40946-(1840642298%275544)};
return {p:desc(p),epoch:desc(epoch),epochDiff:p-epoch,a:desc(p+a),b:desc(p+b),daysAfterBirth:D,comp,anchor:desc(anchor),phase,rows,held,candidates,finite,datesFromEpoch:[desc(epoch+a),desc(epoch+b)],yuan,futian1240,reconst1164};
}
console.log(JSON.stringify(run(),null,2));
