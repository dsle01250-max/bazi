import fs from 'node:fs';
const paths={
  "fu": "原始证据/GZ610_伏吟刑冲实际输出_chatgpt.json",
  "old": "实验/历推GZ279_实际输出_chatgpt.json"
};
function run(fu,old){
const checks=[],ok=(x,s)=>{if(!x)throw Error(s);checks.push(s)},B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",name=t=>t.map(x=>B[x]).join(""),lodge=[2,4,5,7,5,7,8,10,11,1],lodgeText="寅辰巳未巳未申戌亥丑",eq=(a,b)=>a.join(",")===b.join(","),mod=x=>(x%12+12)%12;
const yi=fu.rows.filter(x=>x.d===1).map(x=>({day:x.day,old:name(x.old),early:name([x.p,fu.clash[x.p],fu.X[fu.clash[x.p]]]),same:eq(x.old,[x.p,fu.clash[x.p],fu.X[fu.clash[x.p]]])}));
const gui=fu.rows.filter(x=>x.d===9).map(x=>({day:x.day,old:name(x.old),generalFirst:B[x.b],oldFirst:B[x.old[0]],same:x.b===x.old[0]}));
const special=old.rows.filter(x=>x.kind==="别责").map(x=>({day:S[x.d]+B[x.b],k:x.k,old:name(x.t),earlyTail:name([x.t[0],x.t[1],x.t[0]]),firstSame:true,tailSame:x.t[2]===x.t[0]}));
const day=[1,0,11,11,1,0,1,6,5,5],night=[7,8,9,9,7,8,7,2,3,3],forward=[11,0,1,2,3,4],caoDay=[1,0,11,9,1,8,7,6,5,3],caoNight=[7,8,9,11,7,0,1,2,3,5];
const anchors=S.split("").map((s,i)=>({s,day:B[day[i]],night:B[night[i]],caoDay:B[caoDay[i]],caoNight:B[caoNight[i]],sameDay:day[i]===caoDay[i],sameNight:night[i]===caoNight[i]}));
const order=["天乙","螣蛇","朱雀","六合","勾陈","青龙","天空","白虎","太常","玄武","太阴","天后"],layout=(a,k,ground)=>{let g=mod(a-k),dir=forward.includes(ground?g:a)?1:-1;return {g,dir,labels:Array.from({length:12},(_,x)=>order[mod(dir*(x-g))])}};
const compare=[];for(let i=0;i<10;i++)for(let n=0;n<2;n++)for(let k=0;k<12;k++){let a=(n?night:day)[i],b=(n?caoNight:caoDay)[i],x=layout(a,k,true),y=layout(a,k,false),z=layout(b,k,true);compare.push({stem:S[i],night:!!n,k,anchor:B[a],ground:B[x.g],groundDir:x.dir,anchorDir:y.dir,dirDifferent:x.dir!==y.dir,labelsDifferent:x.labels.filter((l,j)=>l!==y.labels[j]).length,caoAnchor:B[b],caoDifferent:x.labels.filter((l,j)=>l!==z.labels[j]).length})}
const count=(f)=>compare.filter(f).length;const sum={n:compare.length,directionDiff:count(x=>x.dirDifferent),labelDiff:compare.reduce((s,x)=>s+x.labelsDifferent,0),caoLayoutsDiff:count(x=>x.caoDifferent>0),caoLabelDiff:compare.reduce((s,x)=>s+x.caoDifferent,0),anchorSame:anchors.filter(x=>x.sameDay&&x.sameNight).length};
const table=[1,3,5,5,6,3,4,8,10,8,4,1];const oldOCR=[1,3,5,5,6,30,4,8,null,8,4,1];
ok(fu.rows.length===60&&old.rows.length===720,"reuse frozen sources");
ok(lodge.every((x,i)=>B[x]===lodgeText[i]),"ten lodges match fourku text");
ok(yi.length===6&&yi.every(x=>!x.same&&x.early==="辰戌未"),"literal six Yi rule diverges all six");
ok(gui.filter(x=>x.same).length===1,"general soft-day first alone not later six Gui rule");
ok(special.length===9&&special.every(x=>!x.tailSame),"literal alternate separate-responsibility tail diverges nine");
ok(sum.n===240&&sum.directionDiff===120&&sum.labelDiff===1200,"ground versus anchor orientation 120/240 layouts, ten labels each");
ok(sum.anchorSame===6&&sum.caoLayoutsDiff===96,"Cao explicit alternative differs four stems");
ok(order.length===12&&new Set(order).size===12,"forward five backward six order complete");
ok(table.reduce((a,b)=>a+b,0)===58&&oldOCR[5]===30&&oldOCR[8]===null,"twelve ingress delay electronic table and rival gaps");
return {scope:"frozen selective read; literal early text and conditional rival models, no historical chart reconstruction",yi,gui,special,lodgeText,anchors,order,compare,sum,table,oldOCR,checks};
}
console.log(JSON.stringify(run(...Object.values(paths).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
