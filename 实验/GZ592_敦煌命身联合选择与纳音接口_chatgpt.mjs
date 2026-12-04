// GZ592 standalone direct research, run at repo root. Source pins from historical stored results.
import {readFileSync} from 'node:fs';
function research(j37,g203,correction,priorCode){
const mod=(x,n)=>(x%n+n)%n,B=[..."子丑寅卯辰巳午未申酉戌亥"],S=[..."甲乙丙丁戊己庚辛壬癸"],Z=["白羊","金牛","双子","巨蟹","狮子","室女","天秤","天蝎","人马","摩羯","宝瓶","双鱼"],NY=[..."金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"],sign=b=>Z[mod(10-b,12)],branch=s=>mod(10-s,12),F=(y,b)=>mod(2*y+2+mod(b-2,12),10),H=(d,b)=>mod(2*d+b,10),pair=(s,b)=>{let k=Array.from({length:60},(_,i)=>i).find(k=>k%10===s&&k%12===b);if(k===undefined)throw Error("parity");return {label:S[s]+B[b],nayin:NY[Math.floor(k/2)]}},loc=b=>({branch:B[b],conditionalZodiac:sign(b)}),bureau={水:2,木:3,金:4,土:5,火:6};
if(!j37.includes("194.716194")||!j37.includes("337.224")||!j37.includes("216.620")||!j37.includes("295.215085")||!j37.includes("申时酉前")||!correction.includes("新M=4-n-h")||!priorCode.includes("F=(y,b)=>mod(2*y+2+mod(b-2,12),10)")||g203.rows[6].F!=="甲申")throw Error("source pin");
const y=6,d=5,targetM=3,targetB=9,solar=branch(6),moonText=branch(5),moonTrue=branch(9),lodge=branch(7);
const lodges=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"];
// received Wu Xing Jing Ji v28: ninth month angle lodge, count back from first day, each lodge one day.
// Mapping 参->申 is directly in its worked example; not generated from modern equal longitude.
const approx27=[...lodges].filter(x=>x!=="牛"),moonDirections=[lodges,approx27].flatMap(r=>[-1,1].map(step=>{const e=r[mod(r.indexOf("危")+step*9,r.length)],x=r[mod(r.indexOf("角")+step*8,r.length)];return {cycle:r.length,step,example:e,exampleMatches:e==="参",ninthMonthNinthDay:x,bodyBranch:x==="参"?"申":null,reason:x==="参"?"explicit source example maps 参 to 申":"host-to-palace unresolved; no forced label"}}));if(moonDirections.filter(r=>r.exampleMatches).length!==2||moonDirections.filter(r=>r.exampleMatches).some(r=>r.step!==1))throw Error("original example discriminator");
const score=(m,b)=>({matches:[m===targetM,b===null?null:b===targetB],both:b!==null&&m===targetM&&b===targetB});
const rows=[];
for(const [time,h,asc,ascRange] of [["申",8,337.224,[314.462,337.224,2.742]],["辰",4,216.620,[204.780,216.620,228.417]]]){
 const a=branch(Math.floor(asc/30)),solarM=mod(solar+3-h,12);
 const candidates=[["ASC_DESC",a,mod(a+6,12)],["DAY_LODGE_OPPOSITE",lodge,mod(lodge+6,12)],["WUXING_SUN_TEXT_MOON",solarM,moonText],["WUXING_SUN_DAY_LODGE",solarM,lodge],["WUXING_SUN_MONTH_TABLE_LITERAL_REVERSE",solarM,8],["WUXING_SUN_MONTH_TABLE_EXAMPLE_DIRECTION",solarM,null],["WUXING_SUN_TRUE_MOON",solarM,time==="申"?moonTrue:null]];
 for(const [model,m,b] of candidates)rows.push({time,model,month:null,m:loc(m),b:b===null?null:loc(b),score:score(m,b)});
 const monthModels=[];
 for(const n of [9,8]){
  const nKind=n===9?"historical lunar month label":"modern solar-term month label sensitivity only",M=mod(4-n-h,12),ZM=mod(n+1-h,12),ZB=mod(n+1+h,12),Mpair=pair(F(y,M),M),Zpair=pair(F(y,ZM),ZM),month=pair(F(y,mod(n+1,12)),mod(n+1,12)),hour=pair(H(d,h),h),mSolar=mod(1-n,12);
  if(n===9&&M!==solarM)throw Error("anchor equality");
  rows.push({time,model:"ZW_NATIVE_FORM_OR_MONTH_SENSITIVITY",month:n,m:loc(ZM),b:loc(ZB),score:score(ZM,ZB)});
  monthModels.push({n,nKind,month,hour,approxSolar:loc(mSolar),baziM:loc(M),baziPalaceCode:Mpair,zwM:loc(ZM),zwB:loc(ZB),zwPalaceCode:Zpair,zwBureau:bureau[Zpair.nayin],zwOpposite:mod(ZB-ZM,12)===6,zwBodyMinusM:mod(ZB-ZM,12),oldASCmatchesAtStoredSamples:ascRange.map(v=>branch(Math.floor(v/30))===M),baziMMatchesWrittenFate:M===targetM,approxMatchesSun:mSolar===solar});
 }
 const t=rows.filter(r=>r.time===time); if(t.filter(r=>r.score.both).length!==(time==="申"?1:2))throw Error("joint score");
 rows.push({time,model:"DOWNSTREAM_CODE_LEDGER",monthModels,yearLu:g203.rows[6],hourCode:pair(H(d,h),h),trueAscSamples:ascRange,ascMidpoint:a,solarM:loc(solarM)});
}
return{scope:"Conditional reconstruction of joint fate/body selector and downstream codes, not historically attributed later rule or independent sample. Reuse J37 and GZ203/509. No new ephemeris.",target:{m:loc(targetM),b:loc(targetB)},moonApprox:{month:9,day:9,sourceExample:"正月初十，危→参→申",directionCandidates:moonDirections,scope:"Printed reverse conflicts with both conventional ring sequences; example-compatible forward gives 牛 or 女; exact palace not assigned without same-source mapping. Literal reverse gives 参 but fails source example."},rows,oppositionIdentity:"ZW B-M=2h (mod12), opposite iff h=3 or 9; neither Shen nor Chen."};
}
const paths=["凭证/历推J37_P4071七政黄经与申辰双时刻全球并列源证账_chatgpt.md","实验/GZ203_禄位遁干与安命实际输出_chatgpt.json","研究整理/GZ509_项目记忆与验收缺口审计_chatgpt.md","实验/GZ203_禄位遁干与五星捷论安命接口_chatgpt.js"];
console.log(JSON.stringify(research(...paths.map((p,i)=>i===1?JSON.parse(readFileSync(p,'utf8')):readFileSync(p,'utf8'))),null,2));
