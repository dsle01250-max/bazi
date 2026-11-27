// GZ103: integer arithmetic / conditional generalized CRT; no ephemeris
const mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):a;
const names=["贪狼","巨门","禄存","文曲","廉贞","武曲","破军"],br="子丑寅卯辰巳午未申酉戌亥",st="甲乙丙丁戊己庚辛壬癸";
const B=b=>names[Math.min(b,12-b)],gan=i=>st[mod(i,10)]+br[mod(i,12)];
let same=0,different=0;for(let y=0;y<12;y++)for(let d=0;d<12;d++)B(y)===B(d)?same++:different++;
const matrix=Array.from({length:7},()=>Array(7).fill(0));for(let d=0;d<84;d++)matrix[Math.min(d%12,12-d%12)][d%7]++;
const J=2217335,day=mod(J+49,60),year=mod(1358-1984,60);
const ashikaga={day:gan(day),year:gan(year),yearStar:B(year%12),dayStar:B(day%12)};
const rows=[[600000,398535],[295306,8257],[275544,32568+8257]],pairs=[];
for(let i=0;i<3;i++)for(let k=i+1;k<3;k++){let [m,a]=rows[i],[n,b]=rows[k],g=gcd(m,n);pairs.push({m,n,g,a:mod(a,g),b:mod(b,g),compatible:mod(a-b,g)===0})}
let carry=[];for(let y=660;y<=1300;y++){let C=(y-660)*3652450,R=mod(C,295306);if(R+8257>=295306)carry.push(y)}
if(same!==22||different!==122||ashikaga.yearStar!=="禄存"||ashikaga.dayStar!=="贪狼"||pairs[1].compatible||carry.length!==22||matrix.some(r=>r.some(v=>v!==r[0]||v<1||v>2)))throw Error("GZ103 regression");
console.log(JSON.stringify({same,different,ashikaga,matrix,rows,pairs,yearGcd:gcd(3652450,600000),carry},null,2));