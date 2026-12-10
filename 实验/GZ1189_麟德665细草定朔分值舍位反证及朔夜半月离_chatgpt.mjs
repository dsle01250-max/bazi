import {readFileSync} from 'node:fs';
function calc(x,y){
const D=1340n,Q=BigInt(x.meanMoonQ)+5n*39571n,md=Q/D,mr=Q%D,base=BigInt(x.meanMoonDay),mean=Number(md-base)+Number(mr)/1340;
const W=x.winterFromMoon,q=y.q,g0=W+8*q-2368/1340,g1=W+9*q-1854/1340,age=mean-g0,chen=age*12,scaled=chen*11/12;
const z=Math.round(scaled*10)/100;
const solarDecrease=Math.floor(41*z/17),E=176-solarDecrease,raw=(12n*Q)%443077n,an=raw/12n+BigInt(E),anDay=an/D,r=an%D;
const rr=Number(r),p=16,b=24,den=1340,first=(p-b*rr/(2*den))*rr/den,pre=521+Math.floor(first),midpoint=rr+pre/2,second=(p-b*midpoint/den)*pre/den;
const C=Number(mr)+E,carry=Math.floor(C/den),eRem=C%den;
const branches=[{id:"stepwise-floor",correction:521+Math.floor(first)+Math.floor(second)},{id:"literal-printed-delay",correction:526},{id:"continuous-final-floor",correction:Math.floor(521+first+second)}].map(v=>({...v,day: Number(md%60n)+carry,rem:eRem+v.correction}));
const nightDay=md+BigInt(carry),nightAn=(12n*nightDay*D)%443077n,nightR=Number(nightAn)/12,nightIdx=Math.floor(nightR/den),nightFrac=nightR%den,moonDaily=893+16*nightFrac/den;
const fix=Number(nightDay-base)+609/den,u=(fix-g0)/(g1-g0);
const messages=[{id:"linear",m:2368-514*u},{id:"quadratic-endpoint-candidate",m:2368-566*u+52*u*u}];
function label(v){v=(v%y.C+y.C)%y.C;for(const [name,w] of y.table){if(v<w)return {name,deg:v};v-=w;}throw Error("label")}
const moon=messages.flatMap(k=>[67,63].map(div=>{let sun=12+fix-W+k.m/den,shift=moonDaily/div*609/den;return {model:k.id,div,sunAtConjunction:sun,moonShift:shift,moonMidnight:sun-shift,mansion:label(sun-shift)}}));
const check={meanDay:md%60n===8n,meanR:mr===1257n,raw:raw===321588n,anomaly:anDay===20n&&r===166n,solarE:E===167,solarCarry:carry===1&&eRem===84,firstFloor:Math.floor(first)===1,secondFloor:Math.floor(second)===3,stepFloor609:branches[0].rem===609,printed610:branches[1].rem===610,nightIdx:nightIdx===20,moonRange:moonDaily/67>13&&moonDaily/67<14};
if(!Object.values(check).every(Boolean))throw Error(JSON.stringify(check));
return {scope:"Li fine-work replay with printed intermediate 41 and solar shortcut scale interpreted, not independent derivation of entire ancient algorithm; 609 stepwise candidate, 610 literal discrepancy; moon at new-moon midnight distinct from earlier Saturn midnight; solar interpolation conditional",Q:String(Q),meanDay:String(md),meanR:String(mr),mean,age,chen,scaled,z,solarDecrease,E,raw:String(raw),anomalyDay:Number(anDay),anomalyR:Number(r),first,pre,midpoint,second,eRem,branches,nightIdx,nightFrac,moonDaily,fix,moon,check};
}
const read=p=>JSON.parse(readFileSync(p,'utf8'));
console.log(JSON.stringify(calc(read(process.argv[2]||"原始证据/GZ1187_麟德665五星原生平见与半总夜半接口实际输出_chatgpt.json"),read(process.argv[3]||"原始证据/GZ1188_麟德665李善兰独立历元复核及日躔宿界反证实际输出_chatgpt.json")),null,2));
