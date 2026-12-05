import {readFileSync} from 'node:fs';
function run(old,magic){
const mod=(x,m)=>(x%m+m)%m,w=x=>1+mod(x-1,9),S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";let checks=0;const check=x=>{if(!x)throw Error("check "+checks);checks++};
const jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-Math.floor(Y/100)+Math.floor(Y/400)-32045};
const p=d=>S[mod(d,10)]+B[mod(d,12)],anchor=jdn(1796,12,21),modern=jdn(1949,10,1);
check(mod(anchor-modern,60)===0);check(p(jdn(1796,11,29)-modern)==="壬寅");check(p(jdn(1796,7,12)-modern)==="壬午");
const date=d=>new Date((anchor+d-2440588)*86400000).toISOString().slice(0,10),start=[1,7,4,9,3,6];
const rows=Array.from({length:360},(_,d)=>{let g=Math.floor(d/60),s=g<3?1:-1,x=Math.floor(d%60/10),i=d%10,n=w(start[g]+s*x),pos=w(n+s*i),center=w(n+5-pos),conventional=w(start[g]+s*(d%60)),movCenter=w(start[g]+5-conventional);return {d,date:date(d),pillar:p(d),g,s,x,i,n,pos,center,conventional,movCenter}});
for(let z of rows){check(z.center===w(5-z.s*z.i));check((z.center===5)===(z.i===0||z.i===9))}
check(rows[0].pos===1&&rows[1].pos===2&&rows[2].pos===3);check(rows[10].pos===2&&rows[19].pos===2&&rows[59].pos===6);check(rows[180].pos===9&&rows[181].pos===8&&rows[182].pos===7);check(rows[190].pos===8&&rows[199].pos===8&&rows[239].pos===4);
const count=(a,k)=>Array.from({length:9},(_,i)=>a.filter(z=>z[k]===i+1).length);
let countCenter=count(rows,"center"),countConv=count(rows,"conventional"),countMoving=count(rows,"movCenter");check(countCenter.join()==="36,36,36,36,72,36,36,36,36");check(countConv.every(x=>x===40));check(countMoving.join()==="42,39,39,39,42,39,39,39,42");
let phases=[];for(let o=0;o<360;o++){let soil=rows.filter(z=>mod(z.d-o,90)>=72);let n=soil.filter(z=>z.center===5).length,conv=soil.filter(z=>z.conventional===5).length;check(soil.length===72);phases.push({o,n,conv})}
const range=a=>[Math.min(...a),Math.max(...a)];check(range(phases.map(x=>x.n)).join()==="8,16");
let month=[];for(let y=0;y<15;y++)for(let m=0;m<12;m++){let via=w(8-3*(y%3)-m),continuous=w(8-y*12-m);check(via===continuous);month.push({y,m,via,continuous})}
check(old.yearAnchors.map(x=>x.center).join()==="1,4,7,1");
let leap=[];for(let s of [1,-1]){let first=s===1?2:8;let a=Array.from({length:60},(_,d)=>{let n=w(first+s*Math.floor(d/10)),pos=w(n+s*(d%10));return {d,n,pos,center:w(n+5-pos)}});check(a.filter(x=>x.center===5).length===12);leap.push({s,first,centerDays:12,count:count(a,"center"),end:a[59].pos})}
check(magic.counters.twice.filter(x=>x.origin==="土").length===18);
return {scope:"Conditional nine-number translation of Ji Dakui daily named star home-palace motion; nominal 360 days without actual leap decisions; Gregorian labels relative to named anchor, not validated Qing chart. No full original chart or Qing calendar page.",checks,anchor,anchorDate:date(0),rows,countCenter,countConv,countMoving,phases,month,summary:{centerVsSoil:range(phases.map(x=>x.n)),phaseHistogram:phases.reduce((a,z)=>(a[z.n]=(a[z.n]||0)+1,a),{}),convVsSoil:range(phases.map(x=>x.conv)),centerVsConv:rows.filter(z=>z.center===5&&z.conventional===5).length,matchAll:rows.filter(z=>z.center===z.conventional).length,month180:month.length,leap,firstRows:rows.slice(0,12)}};
}
console.log(JSON.stringify(run(...process.argv.slice(2,4).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
