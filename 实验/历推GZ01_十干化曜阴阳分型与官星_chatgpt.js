// GZ01: V8 core executed in two blocks; saved standalone CLI not independently run.
const stems=[..."甲乙丙丁戊己庚辛壬癸"],stars=[..."火孛木金土月水炁计罗"],roles=[..."禄暗福耗荫贵刑印囚权"],gods=["比肩","劫财","食神","伤官","偏财","正财","七杀","正官","偏印","正印"];
const mod=(x,m)=>((x%m)+m)%m;
const T=(y,x)=>2*mod(Math.floor(x/2)-Math.floor(y/2),5)+mod(x-y,2);
let fixed=0,parity=0,source=0,n=0,exceptions=[];
for(let y=0;y<10;y++)for(let r=0;r<10;r++){
 const x=(y+r)%10,t=T(y,x),p=mod(r+2*(y%2)*(r%2),10);
 fixed+=+(t===r);parity+=+(t===p);
 const ex=({2:"食神",4:"偏财",6:"七杀",8:"偏印",3:y%2?"正财":"伤官",7:y%2?"正印":"正官",9:y%2?"比肩":"正印",1:y%2?"伤官":null})[r];
 if(ex){n++;source+=+(gods[t]===ex);if(gods[t]!==ex)exceptions.push([stems[y],roles[r],stars[x],ex,gods[t]])}
}
const official=[..."炁水罗计孛火金木月土"];
const pred=stems.map((_,y)=>stars[stars.findIndex((_,x)=>T(y,x)===7)]);
const pairs=[["火","罗"],["木","炁"],["土","计"],["水","孛"],["金","月"]].map(p=>p.map(x=>stars.indexOf(x)));
const aff=[];
for(const a of [1,3,7,9])for(let b=0;b<10;b++){
 let v=pairs.map(([x,z])=>Math.floor(mod(a*x+b,10)/2)===Math.floor(mod(a*z+b,10)/2));
 aff.push({a,b,n:v.filter(Boolean).length})
}
console.log(JSON.stringify({fixed,parity,source,n,exceptions,official,pred,correct:pred.filter((x,i)=>x===official[i]).length,physicalPairs:pairs.map(([x,z])=>({stars:stars[x]+stars[z],stems:stems[x]+stems[z],sameElement:Math.floor(x/2)===Math.floor(z/2),fiveCombination:mod(x-z,10)===5})),affineHistogram:aff.reduce((o,x)=>(o[x.n]=(o[x.n]||0)+1,o),{}),maximum:Math.max(...aff.map(x=>x.n)),basePermutations:3628800,fixOne:362880,fixFivePairs:3840},null,2));
