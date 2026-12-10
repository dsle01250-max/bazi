import {readFileSync} from 'node:fs';
function run(x,y){
const D=1340,C=y.C,T=BigInt(x.T),Q2=2n*BigInt(x.meanMoonQ)+3n*39571n,mean=Number(Q2-2n*T)/(2*D),r0=Number((6n*Q2)%443077n)/12;
const rates=[985,974,962,948,933,918,902,886,870,854,839,826,815,808,810,819,832,846,861,877,893,909,925,941,955,968,979,985];
const base=BigInt(x.meanMoonDay),target=43;
function daily(d){const a=Number((12n*(base+BigInt(d))*1340n)%443077n)/12,idx=Math.floor(a/D),r=a%D;return {d,idx,r,rate:rates[idx]+(rates[idx+1]-rates[idx])*r/D};}
const night=[daily(43),daily(44)];
const mfrac=mean=> (mean-y.g0)/y.n;
const branches=[{id:"endpoint-linear",e:u=>54+46*u,msg:u=>722+618*u},{id:"endpoint-quadratic",e:u=>54+50*u-4*u*u,msg:u=>722+670*u-52*u*u}];
function label(v){v=(v%C+C)%C;for(const [name,w] of y.table){if(v<w)return{name,degree:v};v-=w;}throw Error("label")}
const rows=branches.map((b,i)=>{const E=b.e(mfrac(mean)),an=r0+E,idx=Math.floor(an/D),r=an%D,u=r/D,first=(116.5+17*u/2)*u,pre=196-first,mid=r+pre/2,second=(116.5+17*mid/D)*pre/D,delay=pre-second,fix=mean+(E+delay)/D,day=Math.floor(fix),frac=fix-day;
const sun=t=>12+t-y.W+b.msg(mfrac(t))/D;
const fullMoon=sun(fix)+C/2;
const result=[67,63].map(div=>{let rewind=(night[1].rate*frac+night[0].rate)/div;let moon=fullMoon-rewind;return{div,rewind,moon,mansion:label(moon),elongation:(moon-y.rows[i].solarAtMid+C)%C}});
return{id:b.id,E,idx,r,first,pre,mid,second,delay,fix,day,frac,sunAtFull:sun(fix),fullMoon,result,sunAtTarget:y.rows[i].solarAtMid,saturnAtTarget:y.rows[i].saturnAtMid};
});
const period=443077/(12*D),weighted=rates.slice(0,27).reduce((s,v)=>s+v,0)+rates[27]*(period-27);
const approxMeanRate=weighted/period,expectedMeanSidereal=C/(39571/D)+1;
const checks={meanNearest:Math.abs(mean-43)<Math.abs(mean-39571/(4*D)-43),halfCircle:Math.abs(C/2-(182+834/D))<1e-10,oldHalfDiff:Math.abs((183+834/D)-C/2-1)<1e-10,anomalyDay:rows.every(r=>r.idx===26),midpointInside:rows.every(r=>r.mid<D),fullDay:rows.every(r=>r.day===44),targetEarlier:target+1===rows[0].day,nightIndices:night[0].idx===25&&night[1].idx===26,finite:rows.every(r=>r.result.every(v=>Number.isFinite(v.moon))),rateCloser:Math.abs(approxMeanRate/67-expectedMeanSidereal)<Math.abs(approxMeanRate/63-expectedMeanSidereal),sameMoon:rows.every(r=>r.result[0].mansion.name===rows[0].result[0].mansion.name)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,rows}));
return{scope:"conditional local nearest mean full moon replay; exact epoch/mean/anomaly; E and solar message endpoint candidates; lunar decreasing-rate two-stage continuous approximation, not calibrated original rounding; no absolute civil date or observed ephemeris",mean,rawAnomaly:r0,period,night,rows,weighted,approxMeanRate,expectedMeanSidereal,rate67:approxMeanRate/67,rate63:approxMeanRate/63,checks};
}
const read=p=>JSON.parse(readFileSync(p,'utf8'));
console.log(JSON.stringify(run(read(process.argv[2]||"原始证据/GZ1187_麟德665五星原生平见与半总夜半接口实际输出_chatgpt.json"),read(process.argv[3]||"原始证据/GZ1188_麟德665李善兰独立历元复核及日躔宿界反证实际输出_chatgpt.json")),null,2));
