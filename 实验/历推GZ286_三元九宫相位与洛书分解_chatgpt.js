function experiment(){
const m=(x,n)=>((x%n)+n)%n,one=x=>1+m(x-1,9),gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b,lo=[4,9,2,3,5,7,8,1,6],lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]],sums=a=>lines.map(l=>l.reduce((s,i)=>s+a[i],0)),board=(center,e)=>lo.map(v=>one(center+e*(v-5)));
let boards=[];for(let e of [1,-1])for(let center=1;center<=9;center++){let a=board(center,e);boards.push({center,e,a,sums:sums(a),magic:sums(a).every(x=>x===15)})}
const latin=lo.map((v,i)=>({r:Math.floor(i/3),c:i%3,q:Math.floor((v-1)/3),p:m(v-1,3)}));
const affine=latin.every(x=>x.q===m(1+x.c-x.r,3)&&x.p===m(-x.r-x.c,3));
const dates=[{year:1964,day:2438541,guyu:2438541-35,lunarMonth:4,lunarDay:14},{year:2024,day:2460441,guyu:2460441-21,lunarMonth:4,lunarDay:3}];
for(let x of dates){let near=x.guyu-m(x.guyu+49,60);if(x.guyu-near>30)near+=60;let past=x.guyu-m(x.guyu+49,60),d=x.day-near;
Object.assign(x,{yearPillar:m(x.year-1984,60),dayPillar:m(x.day+49,60),yearStar:one(1-(x.year-1864)),monthStar:one(5-(x.lunarMonth-1)),nearestJiazi:near,anchorOffset:near-x.guyu,dayOffset:d,dayStar:one(4+d),dayStarPastOnly:one(4+x.day-past),hourStar:one(7+4),rawDay9:m(x.day,9),week:m(x.day,7),cyclicMansion28:m(x.day,28)})}
const moduli=[[60],[60,7],[60,28],[60,7,28],[60,9],[60,7,9],[60,7,9,28]],keys=moduli.map(a=>({a,period:a.reduce(lcm,1),unique:new Set(Array.from({length:1260},(_,i)=>a.map(n=>i%n).join(","))).size}));
const yearJoint=new Set(Array.from({length:180},(_,i)=>[i%60,one(1-i)].join(","))).size;
const allFourBoard=dates.map(x=>[x.yearStar,x.monthStar,x.dayStar,x.hourStar].map(c=>board(c,1)));
const crtExamples=[{mods:[3,5,7],res:[2,3,2]},{mods:[7,8,9],res:[1,2,3]},{mods:[12,28],res:[0,0]},{mods:[60,28],res:[0,0]}].map(({mods,res})=>{let period=mods.reduce(lcm,1);return {mods,res,period,solutions:Array.from({length:period},(_,i)=>i).filter(i=>mods.every((n,j)=>i%n===res[j]))}});
const yang4=Array.from({length:16},(_,i)=>{let r=Math.floor(i/4),c=i%4;return r===c||r+c===3?16-i:i+1});let diag4=Array.from({length:4},(_,k)=>Array.from({length:4},(_,i)=>yang4[i*4+m(i+k,4)]).reduce((a,b)=>a+b,0));
let result={boards,uniqueBoards:new Set(boards.map(x=>x.a.join(","))).size,magic:boards.filter(x=>x.magic).length,latin,affine,dates,keys,yearJoint,allFourBoard,crtExamples,yang4,diag4,delta:dates[1].day-dates[0].day};if(result.uniqueBoards!==18||result.magic!==2||!affine||yearJoint!==180||dates[0].yearStar!==9||dates[1].yearStar!==3||dates.some(x=>x.dayStar!==5)||keys.at(-1).unique!==1260||crtExamples[1].solutions[0]!==498)throw Error("regression");return result}
console.log(JSON.stringify(experiment(),null,2));
