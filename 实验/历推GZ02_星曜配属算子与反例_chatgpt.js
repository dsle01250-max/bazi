// GZ02: V8 core run in two blocks; this consolidated CLI not independently run.
const S=[..."甲乙丙丁戊己庚辛壬癸"],A=[..."火孛木金土月水炁计罗"],B=[..."子丑寅卯辰巳午未申酉戌亥"],L=[2,3,5,6,5,6,8,9,11,0],mod=(x,m)=>(x%m+m)%m,off=S.map((_,y)=>mod(y+(y%2?5:7),10));
const officialPal=[..."酉申子亥卯寅午巳午巳"],wc=[..."巳午申酉申酉亥戌寅卯"],heir=[..."月水炁计罗火孛木金土"],joy=[..."罗计炁水月土金水孛火"],science=[..."木木火火土土金金水水"],seal=[..."木日火月土罗金计水孛"],urge=[..."金水日罗木炁孛土月计"],food={0:"巳",1:"午",2:"子",5:"申",6:"寅",7:"午",8:"酉",9:"亥"};
const p={offPal:off.map(x=>B[L[x]]),wc:S.map((_,y)=>B[L[mod(y+2,10)]]),heir:S.map((_,y)=>A[mod(y+5,10)]),joy:A.slice().reverse(),science:S.map((_,y)=>[..."木火土金水"][Math.floor(y/2)])};
const match=(a,b)=>a.reduce((n,x,i)=>n+(x===b[i]),0);
const els={木:0,炁:0,火:1,罗:1,日:1,土:2,计:2,金:3,月:3,水:4,孛:4};
const urger=A.map((x,i)=>[x,urge[i],["同","生出","克出","克入","生入"][mod(els[urge[i]]-els[x],5)]]);
const allRoles={官星:off.map(x=>A[x]),天嗣:p.heir,喜神:p.joy,科名:p.science,印星:seal,催官:urge,文星:[..."罗计金火金炁木土日月"],魁星:[..."月日罗计火金水孛炁水"],禄神:[["木","孛"],..."水计罗土火金炁日月"]};
const invariant=Object.fromEntries(Object.entries(allRoles).map(([k,v])=>[k,{unique:new Set(v.flat()).size,hasSun:v.flat().includes("日"),matchesL:v.reduce((n,x,i)=>n+(Array.isArray(x)?x.includes(A[i]):x===A[i]),0)}]));
let affine=[];for(const a of [1,3,7,9])for(let b=0;b<10;b++)affine.push([a,b,match(S.map((_,y)=>A[mod(a*y+b,10)]),urge)]);
const H=["癸","己癸辛","甲丙戊","乙","戊乙癸","丙庚戊","丁己","己丁乙","庚壬戊","辛","戊辛丁","壬甲"],allowed=[..."寅卯巳午申酉戌亥"];
const cand=S.map((_,y)=>allowed.filter(b=>H[B.indexOf(b)].includes(S[(y+2)%10])));
let n=0,ok=0,prod=1;for(let y=0;y<10;y++){if(y===7)continue;n++;ok+=cand[y].includes(wc[y]);prod*=cand[y].length}
const invert=(v,map)=>{let out=Array(10);for(let i=0;i<10;i++)out[map(i)]=v[i];return out.join("")};
console.log(JSON.stringify({p,officialPal,offMatch:match(p.offPal,officialPal),wcMatch:match(p.wc,wc),heirMatch:match(p.heir,heir),joyMatch:match(p.joy,joy),scienceMatch:match(p.science,science),foodMatches:Object.entries(food).map(([y,b])=>[S[y],b,p.wc[y],b===p.wc[y]]),urger,invariant,affineMax:Math.max(...affine.map(x=>x[2])),candidates:cand.map((c,i)=>[S[i],S[(i+2)%10],c,wc[i]]),n,ok,prod,heirInverse:invert(heir,y=>(y+5)%10),officialInverse:invert([..."炁水罗计孛火金木月土"],y=>(y+(y%2?5:7))%10),joyInverse:invert(p.joy,y=>9-y)},null,2));
