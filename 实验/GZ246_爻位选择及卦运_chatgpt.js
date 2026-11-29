function calc(){
const mod=(x,m)=>(x%m+m)%m, range=n=>Array.from({length:n},(_,i)=>i);
const pairs="乾乾 坤坤 坎震 艮坎 坎乾 乾坎 坤坎 坎坤 巽乾 乾兑 坤乾 乾坤 乾离 离乾 坤艮 震坤 兑震 艮巽 坤兑 巽坤 离震 艮离 艮坤 坤震 乾震 艮乾 艮震 兑巽 坎坎 离离 兑艮 震巽 乾艮 震乾 离坤 坤离 巽离 离兑 坎艮 震坎 艮兑 巽震 兑乾 乾巽 兑坤 坤巽 兑坎 坎巽 兑离 离巽 震震 艮艮 巽艮 震兑 震离 离艮 巽巽 兑兑 巽坎 坎兑 巽兑 震艮 坎离 离坎".split(" ");
const tri={乾:7,兑:3,离:5,震:1,巽:6,坎:2,艮:4,坤:0};
const bits=[null,...pairs.map(([a,b])=>(tri[a]<<3)|tri[b])];const k=mask=>bits.indexOf(mask), lines=range(6), val=(mask,i)=>(mask>>i)&1, flip=(mask,i)=>mask^(1<<i), swap=mask=>((mask&7)<<3)|(mask>>3), sum=mask=>36+3*lines.reduce((s,i)=>s+val(mask,i),0);
const pos=b=>(b%2===0?[0,2,4]:[5,3,1])[b%3];
const lit=(mask,b)=>{let a=lines.filter(i=>val(mask,i)===1-b%2);if(b%2)a.reverse();return a.length?a[b%a.length]:null};
const stem=[3,3,2,2,5,5,4,4,1,1],branch=[1,5,3,3,5,2,2,5,4,4,5,1],ny=[..."金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"].map(x=>[..."水火木金土"].indexOf(x)+1);
const P=range(60).map(n=>2*(stem[n%10]+branch[n%12]+ny[n>>1])+15),idx=(s,b)=>range(60).find(n=>n%10===mod(s,10)&&n%12===b);
const dh=[],ym=[];for(let n=0;n<60;n++)for(let b=0;b<12;b++){let h=idx(2*(n%5)+b,b),m=idx(2*(n%5)+2+mod(b-2,12),b),r=mod(P[n]+P[h]+55,60);dh.push({n,h,q:mod(n-r+1,60),sum:P[n]+P[h]});ym.push({n,m,sum:P[n]+P[m]})}
let full={N:0,undefined:0,same:0,different:0,positionValueMatch:0},all={N:0,undefined:0,same:0,different:0,positionValueMatch:0},weighted={...all},byG={},example=null,durations={},trans={same:0,N:0,swapNoEffect:0,secondLineSame:0,totalEqual:0,totals:{}};
const tally=(obj,mask,b)=>{let p=pos(b),l=lit(mask,b);obj.N++;if(l===null)obj.undefined++;else if(l===p)obj.same++;else obj.different++;if(val(mask,p)===1-b%2)obj.positionValueMatch++};
for(let g=1;g<=64;g++)for(let b=0;b<12;b++){let mask=bits[g];tally(full,mask,b);if(g%2)tally(all,mask,b)}
for(let g=1;g<=64;g++)for(let i=0;i<6;i++){let m=bits[g],a=flip(m,i),b=swap(a),t=sum(m)+sum(a);trans.N++;trans.same+=+(a===b);trans.secondLineSame+=+(i===((i+3)%6));trans.totalEqual+=+(t===sum(m)+sum(b));trans.totals[t]=(trans.totals[t]||0)+1}
for(const a of ym)for(const z of dh){let g=mod(a.sum+z.sum+55,64),mask=bits[g],b=z.q%12;tally(weighted,mask,b);if(!byG[g])byG[g]={...all,N:0,undefined:0,same:0,different:0,positionValueMatch:0};tally(byG[g],mask,b);let p=pos(b),l=lit(mask,b),t=sum(mask)+sum(flip(mask,p));durations[t]=(durations[t]||0)+1;if(!example&&l===null)example={year:a.n,month:a.m,day:z.n,hour:z.h,Q:z.q,g,b,pos:p+1,total:t}}
let m=bits[13],year=[];for(let i=0;i<6;i++){m=flip(m,(1+i)%6);year.push(k(m))}
m=bits[20];let months=[];for(let i=0;i<6;i++){m=flip(m,i);months.push(k(m),k(flip(m,(i+3)%6)))}
let monthEq=0;for(let g=1;g<=64;g++)for(let b=0;b<12;b++){let a=mod(g+mod(b-2,12)+3-1,64)+1,c=mod(g+b+1-1,64)+1;monthEq+=+(a===c)}
return {uniqueHex:new Set(bits.slice(1)).size,full,all,weighted,byG,example,durations,trans,year,months,monthEq,checks:{qian:[pos(6)+1,lit(bits[1],6)+1],xian:[pos(8)+1,lit(bits[31],8)+1],heluo:[k(swap(flip(bits[44],5))),((5+3)%6)+1],tai:[k(flip(bits[1],0)),sum(bits[1]),sum(bits[44])]},monthsJanFeb:[34,35]}
}
console.log(JSON.stringify(calc(),null,2));
