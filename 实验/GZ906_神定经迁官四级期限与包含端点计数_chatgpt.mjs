function run(){
const mod=x=>(x%12+12)%12, B="子丑寅卯辰巳午未申酉戌亥",i=x=>B.indexOf(x);
const source={month:3,day:"甲戌",hour:"未",general:"从魁",dragonUpper:"胜光",dragonGround:"辰",years:3,monthOutput:7,dayStems:"戊己",hourOutput:"辰"};
const offset=mod(i("酉")-i("未")),dragonGround=mod(i("午")-offset);
const models=[];for(const direction of [1,-1])for(const inclusive of [0,1]){const count=(a,b)=>mod(direction*(b-a))+inclusive;models.push({direction,inclusive,year:count(i("寅"),dragonGround),month:count(i("戌"),dragonGround)});}
const fits=models.filter(x=>x.year===source.years&&x.month===source.monthOutput);
const elements=["水","土","木","木","土","火","火","土","金","金","土","水"],cycle=["木","火","土","金","水"],stems={木:"甲乙",火:"丙丁",土:"戊己",金:"庚辛",水:"壬癸"};
const dayElement=cycle[(cycle.indexOf(elements[i("午")])+1)%5];
const pairs=[];for(let a=0;a<12;a++)for(let b=0;b<12;b++){const dist=mod(b-a);pairs.push({a,b,forward:dist+1,reverse:mod(a-b)+1,exclusive:dist});}
const checks=[offset===2,B[dragonGround]==="辰",fits.length===1,fits[0].direction===1&&fits[0].inclusive===1,stems[dayElement]===source.dayStems,B[dragonGround]===source.hourOutput,pairs.filter(x=>x.forward===x.reverse).length===24,pairs.every(x=>x.forward!==x.exclusive)];
if(!checks.every(Boolean))throw Error(JSON.stringify(checks));return {scope:"p225 linked subroutine; 甲寄寅 assumed, not independent proof; native month/age absolute dates unresolved; not full chart",source,offset,dragonGround:B[dragonGround],models,fits,dayElement,dayStems:stems[dayElement],pairs,checks};}
console.log(JSON.stringify(run(),null,2));
