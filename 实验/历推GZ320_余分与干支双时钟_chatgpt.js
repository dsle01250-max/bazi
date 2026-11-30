function run(){
const names=n=>"甲乙丙丁戊己庚辛壬癸"[((n%10)+10)%10]+"子丑寅卯辰巳午未申酉戌亥"[((n%12)+12)%12];
const source=["丁丑","庚寅","癸卯","丙辰","己巳"];
const six=Array.from({length:5},(_,i)=>{const n=6*(i+1),ticks=5844*n,day=Math.floor(ticks/5760),b=Math.floor(ticks%5760/480);return {n,day:names(day),hour:names(day*12+b),source:source[i],match:names(day*12+b)===source[i]}});
const alloc=[24,60,72,90,360].map(m=>({m,denoms:[4320,2592,2736].map(D=>({D,rem:D*21/(4*m),whole:Number.isInteger(D*21/(4*m))}))}));
const map=(n,q)=>n+Math.floor(7*q*Math.floor(n/q)/480);
let modes=[1,6,72].map(q=>{let v=Array.from({length:360},(_,i)=>map(i,q));let set=new Set(v);return {q,skip:Array.from({length:365},(_,i)=>i).filter(i=>!set.has(i)),last:v[359],next:map(360,q),equalDaily:v.filter((x,i)=>x===map(i,1)).length}});
const years=Array.from({length:481},(_,n)=>{let day=Math.floor(n*1461/4),hour=n*4383;return {n,year:names(n),day:names(day),hour:names(hour),dayphase:n*1461%240,exact:n*1461%240===0&&n%60===0}});
const cycle20=years.filter(x=>x.n<=80&&x.n%20===0),cycle60=years.filter(x=>x.n%60===0);
const joint=years.filter(x=>x.exact).map(x=>x.n);
const year1=years[1];
let san=[];for(let n=1;n<=92340;n++){if(n*562120%92340===0&&n%60===0){san.push(n);break;}}
return {six,alloc,modes,cycle20,cycle60,joint,year1,sourceYear1:"己丑",sourceHour1:"丙寅",year1HourMatch:year1.hour==="丙寅",year76:years[76],santongJoint:san,moon:{annual:2520/228,cycle19:2520*19/228,meanMonth:1461*19/(4*235),solarRem:63*19,moonDeficit:2520-63*19,aggregateIdealMonthShortfallPerYear:210/19-5.25,twelveMeanMonthShortfall:360-12*1461*19/(4*235)}};
}
console.log(JSON.stringify(run(),null,2));
