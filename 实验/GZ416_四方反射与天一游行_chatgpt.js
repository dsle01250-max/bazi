function run(){
const mod=(a,n)=>(a%n+n)%n,br="子丑寅卯辰巳午未申酉戌亥",st="甲乙丙丁戊己庚辛壬癸",gz=n=>st[mod(n,10)]+br[mod(n,12)],id=x=>Array.from({length:60},(_,i)=>i).find(i=>gz(i)===x),N="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split(" ");
// fifth is Chen 2016 fig 3 reconstruction, not a direct twelve-month table in Longshou fifth.
const fifth=["角","氐","尾","井","星","翼","奎","胃","觜","斗","女","室"];
const fourth="室 奎 胃 毕 井 柳 张 角 氐 心 斗 女".split(" ");
const compare=[];for(const e of [1,-1])for(let k=0;k<12;k++){const p=fourth.map((_,i)=>fifth[mod(e*i+k,12)]);compare.push({e,k,p,hit:p.filter((v,i)=>v===fourth[i]).length})}
const side=(x)=>Math.floor(N.indexOf(x)/7),sideScore=[];for(const e of [1,-1])for(let k=0;k<12;k++){const p=fourth.map((_,i)=>fifth[mod(e*i+k,12)]);sideScore.push({e,k,hit:p.filter((v,i)=>side(v)===side(fourth[i])).length,exact:p.filter((v,i)=>v===fourth[i]).length})}
const rules=[["岁前",8,4,"定"],["岁前",9,5,"执"],["天府",10,6,"破"],["岁对",11,7,"危"],["岁对",0,8,"成"],["天仓",1,9,"收"],["岁后",2,10,"开"]];
const j="建除满平定执破危成收开闭";
const rows=Array.from({length:12},(_,i)=>{const b=mod(i+2,12);return {m:i+1,b:br[b],rules:rules.map(([label,s,k,obs])=>({label,sky:br[s],earth:br[mod(b+s-4,12)],offset:mod(s-4,12),pred:j[mod(s-4,12)],obs,hit:mod(s-4,12)===k&&j[k]===obs})),dead:br[mod(b+3,12)],tianCang:i%3!==2,tianFu:i%3!==1,death:i%3!==0,ganOld:br[mod(b+3+(i%2)*6,12)],ganLater:br[mod(b+3,12)]}});
const raw=[["戊戌","上天",6],["甲辰","中宫东室",5],["己酉","东北",6],["乙卯","东",5],["庚申","东南",6],["丙寅","南",5],["辛未","西北",6],["戊子","北",5],["癸巳","中宫西室",5]];
const rawGaps=raw.map(([g,place,d],i)=>({g,place,d,next:raw[(i+1)%raw.length][0],actual:mod(id(raw[(i+1)%raw.length][0])-id(g),60)}));
const ext="东北 东 东南 南 西南 西 西北 北".split(" ");
const starts=["己酉","乙卯","庚申","丙寅","辛未","丁丑","壬午","戊子"];
let start=id("己酉");const outer=ext.map((place,i)=>{let n=6-i%2,r={place,start:gz(start),end:gz(start+n-1),n,reference:starts[i]};start+=n;return r});
const japanese=["己巳","乙卯","庚申","丙寅","辛未","丁丑","壬午","戊子","癸巳"];
const med=["己酉","乙卯","庚申","丙寅","辛未","丁丑","壬午","戊子","癸巳"];
const pred=[...outer.map(r=>r.start),gz(start)];
const rawKnown=raw.filter(([g])=>starts.includes(g)).map(([g,p])=>({g,p,expected:outer.find(r=>r.start===g).place,hit:outer.some(r=>r.start===g&&r.place===p)}));
const eight=Array.from({length:12},(_,i)=>{let b=mod(i+2,12),anchor=[2,5,8,11].find(a=>mod(a,4)===mod(b,4)),sky=[2,0,10][i%3];return {m:i+1,b:br[b],triadAnchor:br[anchor],sky:br[sky],shift:mod(b-sky,12)}})
return {fourth,fifth,compare,sideScore,rows,rawGaps,outer,rawKnown,pred,med,japanese,stats:{bestMonth:Math.max(...compare.map(r=>r.hit)),bestSide:Math.max(...sideScore.map(r=>r.hit)),branchFields:rows.flatMap(r=>r.rules).filter(r=>r.hit).length,ganNamed:rows.filter(r=>r.ganOld===r.ganLater).length,rawDays:raw.reduce((s,r)=>s+r[2],0),rawActual:rawGaps.reduce((s,r)=>s+r.actual,0),outerDays:outer.reduce((s,r)=>s+r.n,0),medMatch:pred.filter((v,i)=>v===med[i]).length,japanMatch:pred.filter((v,i)=>v===japanese[i]).length,rawMatch:rawKnown.filter(r=>r.hit).length},eight}
}
console.log(JSON.stringify(run(),null,2));
