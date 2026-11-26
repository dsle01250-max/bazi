function gz14(){
const mod=(x,n)=>(x%n+n)%n,range=n=>Array.from({length:n},(_,i)=>i);
const B=["贪狼","巨门","禄存","文曲","廉贞","武曲","破军","武曲","廉贞","文曲","禄存","巨门"],K=b=>1+Math.min(b,12-b);
const J=["罗睺","土星","水星","金星","太阳","火星","计都","太阴","木星"];
const T=["大清天","赤虚天","游咸天","飞揰天","通光■","云霄","温独天","微供天","高仓天"];
const signsJ=[-1,-1,1,-1,1,-1,-1,1,1],signsT=[1,-1,-1,1,1,1,-1,-1,1];
const mans28="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸".split(""),mans27=mans28.filter(s=>s!=="牛"),ash=mans27.indexOf("娄");
const idx28=(m,d)=>mod(10+2*(m-1)+d-1,28);
const idx27=(m,d)=>mod(9+2*(m-1)+d-1,27); // synthetic 27-step same first month anchor 虚, not T1299 lower table
const palace27=i=>Math.floor(mod(i-ash,27)*4/9);
let pairs=0,sameH28=0,sameH27=0,sameP27=0,unknown=0,sameP28=0;
let d1=range(12).map(i=>mans28[idx28(i+1,1)]);
for(let m=1;m<=12;m++)for(let d=1;d<=18;d++){
pairs++;
if(idx28(m,d)===idx28(m,d+12))sameH28++;
if(idx27(m,d)===idx27(m,d+12))sameH27++;
if(palace27(idx27(m,d))===palace27(idx27(m,d+12)))sameP27++;
let h1=mans27.indexOf(mans28[idx28(m,d)]),h2=mans27.indexOf(mans28[idx28(m,d+12)]);
if(h1<0||h2<0)unknown++;else if(palace27(h1)===palace27(h2))sameP28++;
}
let birthAge=new Set(),sameBirthAndAge=0, all=0, kCounts=Array.from({length:7},()=>new Set());let seven=["木星","金星","火星","水星","土星","太阴","太阳"];
for(let b=0;b<12;b++)for(let a=1;a<=9;a++){let k=K(b),j=J[a-1];birthAge.add(k+":"+j);kCounts[k-1].add(j);all++;if(seven[k-1]===j)sameBirthAndAge++;}
let align=range(9).map(i=>({star:J[i],heaven:T[i],annual:signsJ[i],heavenSign:signsT[i],same:signsJ[i]===signsT[i]}));
return {foldMatches:range(12).filter(b=>B[b]===B[K(b)-1]).length,fold:B,heavens:align,heavenSignsSame:align.filter(x=>x.same).length,monthFirst28:d1,compareDayPlus12:{pairs,same12Ring:pairs,sameH28,sameH27,sameP27,unknownP28:unknown,sameP28,knownP28:pairs-unknown},monthAnchorsUnknown:12,conditionalAnchorAssignments:"12^12",birthAgeStates:birthAge.size,possibleAgeStarsPerBirthStar:kCounts.map(s=>s.size),conditionalBirthSevenPlanetEqual:[sameBirthAndAge,all]};
}
console.log(JSON.stringify(gz14(),null,2));
