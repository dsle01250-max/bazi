// IR083; run with Node: reads preserved IR082 JSON; output exactly matches V8 run.
import fs from 'node:fs';
const data=JSON.parse(fs.readFileSync(new URL('../原始结果/IR082.json',import.meta.url),'utf8'));
const result=(()=>{
const D=10000,Y=3652436,M=295306,N=275556,P=248*D,mod=(a,b)=>(a%b+b)%b;
function j(y,m,d){let a=Math.floor((14-m)/12),z=y+4800-a,x=m+12*a-3;return d+Math.floor((153*x+2)/5)+365*z+Math.floor(z/4)-32083}
function date(n){let c=n+32082,d=Math.floor((4*c+3)/1461),e=c-Math.floor(1461*d/4),m=Math.floor((5*e+2)/153);return [d-4800+Math.floor(m/10),m+3-12*Math.floor(m/10),e-Math.floor((153*m+2)/5)+1]}
function init(n){let Q=117660+n*Y,R=mod(144676+n*108764,M);return {Q,R,S:608740-R,L:mod(9*mod(783948+n*70338-R,N),P),B:Q+152185-R}}
const epoch=j(1264,2,13)-Math.floor((init(0).Q+152185)/D);
const gz=n=>'甲乙丙丁戊己庚辛壬癸'[mod(n+49,10)]+'子丑寅卯辰巳午未申酉戌亥'[mod(n+49,12)];
if(gz(epoch)!=='甲子')throw Error('epoch convention');
function q(x,L){return x<=L?x*(L-x):-(x-L)*(2*L-x)}
const anchor=init(9);
function calc(n,k,mode,threshold){let a=init(n),offset=(a.B-anchor.B)/M;if(!Number.isInteger(offset))throw Error('month grid');let p=mode==='annual'?a.L:mod(anchor.L+offset*177754,P),s=mod(a.S+k*M,Y),l=mod(p+k*177754,P),u=q(Math.floor(s/D),182)*2/9,v=q(Math.floor(l/D),124),c=Math.sign(u)*Math.round(Math.abs(u))+v,t=a.B+k*M+c;return {l,t,day:epoch+Math.floor(t/D)+(mod(t,D)>=threshold?1:0)}}
const refYuan={1273:[[1,21],[2,19],[3,21],[4,19],[5,18],[6,16],[7,16],[8,14],[9,13],[10,13],[11,11],[12,11],[13,10]],1274:[[2,9],[3,10],[4,9],[5,8],[6,6],[7,6],[8,4],[9,2],[10,2],[10,31],[11,30],[12,30]],1275:[[1,29],[2,27],[3,29],[4,28],[5,27],[6,25],[7,25],[8,23],[9,21],[10,21],[11,19],[12,19]],1276:[[1,18],[2,16],[3,17],[4,16],[5,15],[6,14],[7,13],[8,12],[9,10],[10,9],[11,8],[12,7],[13,6]],1277:[[2,5],[3,6],[4,5],[5,5],[6,3],[7,3],[8,1],[8,31],[9,29],[10,28],[11,27],[12,26]]};
const refSong=JSON.parse(JSON.stringify(refYuan));refSong[1273][5]=[6,17];refSong[1276][1]=[2,17];
// 1277 is Southern Song remnant/ Yuan table, retain label "Song" as table convention.
const obs=(r,y,k)=>{const [m,d]=r[y][k];return j(y+(m===13?1:0),m===13?1:m,d)}
function fromSaved(k,threshold){const r=Object.fromEntries(data.columns.map((c,i)=>[c,data.rows[k][i]]));const f=mod(r.true,D),base=r.civil-(f>=7500?1:0);if(mod(base*D+f,60*D)!==r.true||gz(epoch+r.civil)!==r.gz||r.civil<3200||r.civil>3700)throw Error('saved schema invariant');return {l:r.l,t:base*D+f,day:epoch+base+(f>=threshold?1:0)}}
const get=(y,k,mode,threshold)=>y===1273?fromSaved(k,threshold):calc(y-1264,k,mode,threshold);
const rows=[],yearly=[];
for(let y=1273;y<=1277;y++){
 const n=y-1264,a=init(n),num=(init(n+1).B-a.B)/M;if(num!==refYuan[y].length)throw Error('year count');
 const ms=[];
 for(let k=0;k<num;k++){
  const x=get(y,k,'annual',7500),p=get(y,k,'continuous',7500),z=get(y,k,'annual',10000),oy=obs(refYuan,y,k),os=obs(refSong,y,k),r={year:y,index:k+1,yuan:date(oy),song:date(os),annual:date(x.day),continuous:date(p.day),noAdvance:date(z.day),annualGz:gz(x.day),continuousGz:gz(p.day),yuanGz:gz(oy),songGz:gz(os),annualYuan:x.day-oy,continuousYuan:p.day-oy,noAdvanceYuan:z.day-oy,annualSong:x.day-os,continuousSong:p.day-os,noAdvanceSong:z.day-os,phaseDifference:mod(p.l-x.l+P/2,P)-P/2,timeDifference:p.t-x.t,annualFraction:mod(x.t,D),continuousFraction:mod(p.t,D)};
  ms.push(r);rows.push(r);
 }
 let terms=Array.from({length:72},(_,i)=>({i:i-24,day:epoch+Math.floor((a.Q+Math.round((i-24)*Y/24))/D)}));
 const counts=(mode,threshold,principal)=>Array.from({length:num},(_,k)=>{let left=get(y,k,mode,threshold).day,right=k===num-1?get(y+1,0,mode,threshold).day:get(y,k+1,mode,threshold).day;return terms.filter(t=>t.day>=left&&t.day<right&&(!principal||mod(t.i,2)===1)).length});
 const all=counts('annual',7500,false),mid=counts('annual',7500,true),allC=counts('continuous',7500,false),midC=counts('continuous',7500,true);
 const keys=['annualYuan','continuousYuan','noAdvanceYuan','annualSong','continuousSong','noAdvanceSong'];
 yearly.push({year:y,num,score:Object.fromEntries(keys.map(k=>[k,ms.filter(r=>r[k]===0).length])),annualTermCounts:all,annualPrincipalCounts:mid,continuousTermCounts:allC,continuousPrincipalCounts:midC,annualOneTermCandidates:num===13?all.flatMap((v,i)=>v===1?[i+1]:[]):[],annualNoPrincipalCandidates:num===13?mid.flatMap((v,i)=>v===0?[i+1]:[]):[],continuousOneTermCandidates:num===13?allC.flatMap((v,i)=>v===1?[i+1]:[]):[],continuousNoPrincipalCandidates:num===13?midC.flatMap((v,i)=>v===0?[i+1]:[]):[],maxPhaseDiff:Math.max(...ms.map(x=>Math.abs(x.phaseDifference))),maxTimeDiff:Math.max(...ms.map(x=>Math.abs(x.timeDifference)))});
}
// tabular Islamic civil epoch as arithmetic crosswalk only, not manuscript verification.
const hijriEpoch=j(622,7,16);
function hj(y,m,d){return hijriEpoch+354*(y-1)+Math.floor((3+11*y)/30)+Math.ceil(29.5*(m-1))+d-1}
function hijri(n){let y=Math.floor((30*(n-hijriEpoch)+10646)/10631),m=1;while(m<12&&hj(y,m+1,1)<=n)m++;return [y,m,n-hj(y,m,1)+1]}
const links=rows.filter(r=>r.year===1273&&r.index===1||r.year===1273&&r.index===7||r.year===1274&&r.index===1||r.year===1276&&r.index===2).map(r=>({year:r.year,index:r.index,yuan:hijri(j(...r.yuan)),annual:hijri(j(...r.annual)),continuous:hijri(j(...r.continuous))}));
return {scope:'1273 reused saved IR082 rows, 1274-1277 new predictions; Julian absolute date from Isahaya p202 1264 rain-water day, comparison modern historical calendar table, not independent manuscript conversion; Islamic tabular crosswalk only',previousOutputBlob:'5f4ff341ae45d71f140614be8b016194907552fa',previousSourceBlob:'0371516ff7348ebda9efcb9eba599b390333fa3f',epoch,epochJulian:date(epoch),yearly,score:Object.fromEntries(Object.keys(yearly[0].score).map(k=>[k,yearly.reduce((s,r)=>s+r.score[k],0)])),discriminating:rows.filter(r=>r.annualYuan!==r.continuousYuan),referenceDisagreement:rows.filter(r=>r.yuanGz!==r.songGz),hijriEpoch,links,rows};

})();
console.log(JSON.stringify(result,null,2));
