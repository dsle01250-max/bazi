// GZ438: 60-cycle and 12-cycle forward flying into 9 palaces; the latter is a different documented method. Natal/annual anchor separate. JiaZi=0.
function run(){
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",R=n=>Array.from({length:n},(_,i)=>i),mod=(x,n)=>(x%n+n)%n,name=j=>S[mod(j,10)]+B[mod(j,12)],idx=x=>{const j=R(60).find(i=>name(i)===x);if(j===undefined)throw Error(x);return j},noble=[[7,1],[8,0],[9,11],[11,9],[1,7],[0,8],[1,7],[2,6],[3,5],[5,3]],lu=[2,3,5,6,5,6,8,9,11,0],horse=[2,11,8,5],p=(a,b)=>R(60).find(j=>j%12===b&&j%10===mod(2*(a%5)+2+mod(b-2,12),10)),pal=delta=>mod(4+delta,9)+1,fly=(a,t,n=60)=>pal(mod(t-a,n)),tags=j=>[lu[j%10],horse[j%4],...noble[j%10]],mansion={子:1,癸:1,壬:1,丑:8,艮:8,寅:8,甲:3,卯:3,乙:3,辰:4,巽:4,巳:4,丙:9,午:9,丁:9,未:2,坤:2,申:2,庚:7,酉:7,辛:7,戌:6,乾:6,亥:6},names=["禄","马","阳贵","阴贵"];
const ex=[["甲子","乙丑","丙寅",6],["甲子","乙丑","辛未",2],["甲子","乙丑","丁丑",8],["甲子","丁卯","丙寅",1],["乙丑","己卯","丁亥",4],["乙丑","庚辰","己卯",1],["乙丑","庚辰","丁亥",3],["乙丑","癸未","甲申",6],["乙丑","癸未","戊子",1]].map(([base,anchor,target,expected])=>({base,anchor,target,expected,exact:fly(idx(anchor),idx(target)),branch:fly(idx(anchor)%12,idx(target)%12,12)}));
const branchEx=[["卯","寅",7],["卯","卯",5],["卯","亥",4],["辰","卯",7],["辰","亥",3]].map(([a,t,expected])=>({a,t,expected,actual:fly(B.indexOf(a),B.indexOf(t),12)}));
const raw=[
["1830","己巳","庚寅 乙酉 己丑 甲子","酉","卯",["贵","三合"],"day_and_sit"],
["1835初择","庚戌","乙未 辛巳 乙卯 甲申","甲","庚",["禄","马","贵"],"proposal"],
["1835改山同日","庚戌","乙未 辛巳 乙卯 甲申","乙","辛",["禄","马","贵"],"proposal"],
["1835后改日","庚戌","乙未 辛巳 戊申 乙未","乙","辛",["禄","马","贵"],"day_and_sit"],
["1849","丁亥","己酉 丙子 壬辰 辛丑","酉","卯",["贵","禄"],"named_lunar_day_and_sit"],
["1856","庚戌","丙辰 己亥 乙未 甲申","子","午",["贵","禄"],"named_lunar_day_and_sit"],
["1863","庚寅","癸亥 戊午 癸丑 甲寅","壬","丙",["贵"],"unverified"]];
const rows=raw.map(([id,birth,pillars,sit,face,reported,execution])=>{
const q=pillars.split(" ").map(idx),birthJ=idx(birth),y=q[0],m=q[1],scope=[mansion[sit],mansion[face],5];const test=(j,a)=>tags(j).map((b,i)=>{const t=p(j,b),f=fly(a,t),g=fly(a%12,b,12);return {tag:names[i],branch:B[b],true:name(t),direct:q.filter(x=>x%12===b).map(name),full:q.filter(x=>x===t).map(name),reverse:q.filter(x=>tags(x)[i]===j%12).map(name),fly:f,branchFly:g,arrival:scope.includes(f),branchArrival:scope.includes(g)}});
const v=test(birthJ,y),w=test(y,m);const union=ts=>({direct:ts.filter(x=>x.direct.length).map(x=>x.tag),full:ts.filter(x=>x.full.length).map(x=>x.tag),reverse:ts.filter(x=>x.reverse.length).map(x=>x.tag),fly:ts.filter(x=>x.arrival).map(x=>x.tag),branchFly:ts.filter(x=>x.branchArrival).map(x=>x.tag)});
const both=q.filter(x=>mod(x%10-birthJ%10,5)===0&&x%10!==birthJ%10&&mod(x%12+birthJ%12,12)===1).map(name);
const corrected=id==="1835后改日"?{candidate:"乙卯",heavenEarthJoin:mod(idx("乙卯")%10-birthJ%10,5)===0&&mod(idx("乙卯")%12+birthJ%12,12)===1}:null;
return {id,birth,pillars,sit,face,scope,reported,execution,natal:v,annual:w,natalSummary:union(v),annualSummary:union(w),heavenEarthJoin:both,conditionalCorrection:corrected}});
const compare=R(60).flatMap(y=>R(12).flatMap(i=>tags(y).map(b=>{const a=p(y,mod(i+2,12)),t=p(y,b),F=fly(a,t),G=fly(a%12,b,12);return {y,m:i+1,b,match:F===G,diff:mod(F-G,9)}})));
const out={examples:ex,branchExamples:branchEx,domain:{n:compare.length,same:compare.filter(x=>x.match).length,different:compare.filter(x=>!x.match).length,diffs:Object.fromEntries(R(9).map(d=>[d,compare.filter(x=>x.diff===d).length]))},rows,notes:"both noble branches retained; sit/facing/center candidate scope, not unique verified arrival; 1835 raw anomaly retained; no absolute solar-term verification"};
if(!ex.every(x=>x.exact===x.expected)||!branchEx.every(x=>x.actual===x.expected)||out.domain.different!==1344||rows[1].pillars!==rows[2].pillars||rows[1].scope.join()!==rows[2].scope.join()||rows[3].heavenEarthJoin.length!==0||!rows[3].conditionalCorrection.heavenEarthJoin)throw Error("regression");
return out;
}
console.log(JSON.stringify(run(),null,2));
