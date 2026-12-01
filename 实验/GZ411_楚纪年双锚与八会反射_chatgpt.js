function run(){
const mod=(x,n)=>(x%n+n)%n,br="子丑寅卯辰巳午未申酉戌亥",st="甲乙丙丁戊己庚辛壬癸",gz=y=>st[mod(y-4,10)]+br[mod(y-4,12)];
const cases=[["惠王传统",485],["惠王后移3年",482],["简王传统/苏氏",427],["简王后移3年",424],["悼王传统",397],["悼王后移3年敏感性",394],["悼王元年前400",396],["悼王元年前399",395]];
const rows=cases.map(([label,bce5])=>{let y=1-bce5,b=mod(y-4,12),d=mod(5-b,12);
let hypotheses=[{name:"连续年支=太阴，天一+2",offset:0},{name:"连续年支=天一，太阴−2",offset:-2},{name:"自由相位太阴",offset:d}].map(({name,offset})=>{const t5=mod(b+offset+2,12),t13=mod(b+8+offset+2,12),yin13=mod(b+8+offset,12);return {name,offset,T5:br[t5],T13:br[t13],Y13:br[yin13],matches:Number(t5===7)+Number(t13===3)+Number(yin13===1)}});
return {label,bce5,bce13:bce5-8,year5:gz(y),year13:gz(y+8),hypotheses}});
const possible=Array.from({length:101},(_,i)=>500-i).filter(bce=>mod(1-bce-4,12)===5);
const fits=Array.from({length:12},(_,p)=>({p,plus:mod(7+8*p,12)===3})).filter(x=>x.plus);
const near={2:"甲",3:"乙",6:"丙",7:"丁",8:"庚",9:"辛",0:"壬",1:"癸"};
const obsI=[null,"乙酉","甲戌","癸亥","壬子",null,null,"辛卯","庚辰","丁巳","丙午",null];
const obsII=["甲戌","乙酉",null,null,"丙午","丁巳","庚辰","辛卯",null,null,"壬子","癸亥"];
const small=[null,"己酉","戊辰","己巳","戊午",null,null,"己卯","戊戌","己亥","戊子",null];
const table=Array.from({length:12},(_,i)=>{let b=mod(i+2,12),y=mod(-b,12),f=mod(6-b,12),I=near[f]?near[f]+br[mod(b+6,12)]:null,II=near[b]?near[b]+br[y]:null;return {month:i+1,B:br[b],Y:br[y],I,II,obsI:obsI[i],obsII:obsII[i],small:small[i],reflectMonth:mod(4-(i+1)-1,12)+1}});
const cmp=table.map(r=>({...r,reflectedII:obsII[r.reflectMonth-1]}));
const valid=x=>x!==null;
const build=Array.from({length:12},(_,i)=>{let b=mod(i+2,12);return {m:i+1,qinBuild:br[b],chuBuild:br[mod(b+2,12)],chuCongChen:br[b]}});
return {rows,possibleBce5_500_400:possible,advanceRatesConsistentWithTwoTAnchors:fits,cmp,tableMatches:{I:table.filter(r=>r.I===r.obsI).length,II:table.filter(r=>r.II===r.obsII).length,reflected:cmp.filter(r=>r.I===r.reflectedII).length,sameMonthFull:cmp.filter(r=>valid(r.I)&&r.I===r.II).length,sameMonthBlank:cmp.filter(r=>r.I===null&&r.II===null).length,uniqueI:new Set(obsI.filter(valid)).size,uniqueII:new Set(obsII.filter(valid)).size},build}
}
console.log(JSON.stringify(run(),null,2));
