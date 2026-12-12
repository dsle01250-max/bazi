// IR094; actual V8 run, Node entry. Saved previous outputs, no rerun.
import fs from 'node:fs';
const load=p=>JSON.parse(fs.readFileSync(new URL('../原始结果/'+p,import.meta.url),'utf8'));
const result=((caseData,ordinary)=>{
const D=7290,Y=2662626/D,C=213018017/583200,n=28613488,mod=(x,m)=>(x%m+m)%m,br="子丑寅卯辰巳午未申酉戌亥",st="甲乙丙丁戊己庚辛壬癸",ls="斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕";
const R=[25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5];
const H=[23,7,11,9.2572,16,18,9.5,18,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5,12.75,9.75,16.25,5.75,6,18.25,9.5];
const terms="冬至 小寒 大寒 立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪".split(" ");
const S=[0,7060,12980,17697,21148,23270,24000,23270,21148,17697,12980,7060,0,-7060,-12980,-17697,-21148,-23270,-24000,-23270,-21148,-17697,-12980,-7060];
const bounds=[["斗",12,1],["女",8,0],["危",16,11],["奎",5,10],["胃",7,9],["毕",12,8],["井",16,7],["柳",9,6],["张",17,5],["轸",12,4],["氐",5,3],["尾",10,2]];
const sum=a=>a.reduce((s,v)=>s+v,0),acc=a=>a.map((_,i)=>sum(a.slice(0,i))),r=acc(R);
function j(y,m,d,greg=false){let a=Math.floor((14-m)/12),z=y+4800-a,x=m+12*a-3;return d+Math.floor((153*x+2)/5)+365*z+Math.floor(z/4)+(greg?-Math.floor(z/100)+Math.floor(z/400)-32045:-32083);}
const gz=j=>st[mod(j+49,10)]+br[mod(j+49,12)];
function winter(n){let N=BigInt(n)*2662626n,day=N/7290n,f=Number(N%7290n),g=mod(Number(day%60n)+15,60);let y=1100+n-28613460-1, candidates=Array.from({length:21},(_,i)=>j(y,12,5+i)).filter(x=>mod(x+49,60)===g);if(candidates.length!==1)throw Error("winter anchor");return {y,n,jdn:candidates[0],f,dayFraction:f/D,gz:gz(candidates[0]),t:candidates[0]+f/D,w:mod(r[3]+7-Number(BigInt(n)*7937n%213018017n)/583200,C)};}
function convert(x){let q=Math.floor(x/(C/4)),z=mod(x,C/4);z=Math.min(z,C/4-z);return x+(q%2===0?-1:1)*z*(101-z)/1000;}
const w=winter(n),next=winter(n+1),starts=r.map(x=>convert(x-w.w)),dw= w.w+convert(-w.w),dn=next.w+convert(-next.w); // winter local degree correction, positive near Dou
const positions=Array.from({length:25},(_,i)=>i*Y/24+(S[i%24]??0)/10000+(dw-dn)*i/24);
const t0=w.t,step=Y/24;
function pos(t){let f=(t-t0)/step,i=Math.floor(f);if(i<0||i>=24)throw Error("range");return positions[i]+(positions[i+1]-positions[i])*(f-i);}
const mapped=bounds.map(([l,d,g])=>({l,d,g,x:starts[ls.indexOf(l)]+d})).sort((a,b)=>a.x-b.x);
function at(t){let i=Math.floor((t-t0)/step),x=pos(t),g=(mapped.findLast(b=>b.x<=x)??mapped.at(-1)).g;let k=mod(Math.floor((i+1)/2),12);let p=mod(1-Math.floor(i/2),12);let l=starts.findLastIndex(y=>y<=x);return {t,term:terms[i],x,lodge:ls[l],degree:x-starts[l],monthBuild:br[k],jie:br[mod(1-k,12)],principal:br[p],stellar:br[g]};}
function cross(x){let i=positions.findLastIndex(y=>y<=x);if(i<0||i>=24)throw Error("boundary");return t0+(i+(x-positions[i])/(positions[i+1]-positions[i]))*step;}
const first=j(1128,6,30),target=first+26;
const sample=[0,3/24,5/24,1-1e-6].map(f=>at(target+f));
const near=mapped.filter(b=>b.l==="柳"||b.l==="张").map(b=>({...b,t:cross(b.x)}));
const windows=[{label:"大暑",t:t0+14*step},{label:"柳9",t:near[0].t},{label:"立秋",t:t0+15*step},{label:"处暑",t:t0+16*step},{label:"张17",t:near[1].t}].sort((a,b)=>a.t-b.t);
const intervals=windows.slice(0,-1).map((a,i)=>({from:a.label,to:windows[i+1].label,days:windows[i+1].t-a.t,...at((a.t+windows[i+1].t)/2)}));
const historical=caseData.rows.find(x=>x.id===8);
if(historical.day!=="庚辰"||historical.h!=="寅"||gz(target)!==historical.day||gz(first)!=="甲寅"||next.gz!=="壬寅")throw Error("calendar invariant");
const tr=Object.fromEntries([5,6,7].map(g=>{let d=mod(g-br.indexOf(historical.h),12);return [br[g],ordinary.compactRows.find(r=>r[0]===historical.day&&r[1]===d)?.[3]??null]}));
const result={scope:"1128 case8; Jiyuan substitute, qi interpolation not original daily algorithm; modern ephemeris external separately calculated; no historical location or physical hour claimed",inputBlobs:{case:"d96c064d8fa6d3410c996dc9c4f1e7243a892608",ordinary:"43edab3b995ea2bcc4a1e63542aa9b628a90ef81"},calendar:{first,target,firstGz:gz(first),targetGz:gz(target),wrongGregorian:j(1128,7,26,true),wrongGz:gz(j(1128,7,26,true)),winter:w,nextWinter:next,winterChronicle:"1128 eleventh month Renyin winter solstice; candidate 1128 Dec15 Julian"},closure:{C,R:sum(R),H:sum(H)},sample,near,windows,intervals,case:historical,counterfactual:tr,conclusion:sample.every(x=>x.jie===historical.g&&x.principal===historical.g&&x.stellar===historical.g)?"all three agree; cannot discriminate":"inspect",modern:{engine:"Swiss Ephemeris 2.10.03 Moshier FLG_MOSEPH; actually executed in container Python separately",longitudeAssumption:[100,125],hourAssumption:[3,5],apparentGeocentricTropicalRange:[128.61989653382273,128.7667273148143],fullLocalDateRange:[128.4997693511891,129.5277294443422],julianNoon:129.3140892665667,wrongGregorianNoon:122.59489018455288}};
return result;
})(load('IR093_case_dedup.json'),load('IR089_harm_endpoints.json'));
console.log(JSON.stringify(result,null,2));
