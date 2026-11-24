const mod=(x,m)=>((x%m)+m)%m;
const stems=[..."甲乙丙丁戊己庚辛壬癸"],branches=[..."子丑寅卯辰巳午未申酉戌亥"],stars=[..."火孛木金土月水炁計羅"],roles=[..."祿暗福耗蔭貴刑印囚權"],elements=[..."木火土金水"];
const F=(y,b)=>mod(2*y+2+mod(b-2,12),10), Q=(y,r)=>mod(y+r,10), tg=(d,x)=>2*mod(Math.floor(x/2)-Math.floor(d/2),5)+mod(x-d,2);
let checks={month:0,paired:0,cycle:0},patterns=new Set(),tenrows=new Set(),ct=0,match=[],starPairs=0,tenPairs=0;
for(let y=0;y<10;y++){let row=[];for(let b=0;b<12;b++){let m=mod(b-2,12);if(F(y,b)!==mod([2,4,6,8,0][y%5]+m,10))throw Error();checks.month++;if(F(y,b)!==F(mod(y+5,10),b))throw Error();checks.paired++;row.push(F(y,b));}patterns.add(row.join());let m=0;for(let x=0;x<10;x++){let k=mod(x-y,10);if(tg(y,x)===tg(0,k)){m++;ct++;}if(Q(y,k)!==x)throw Error();checks.cycle++;}match.push(m);tenrows.add(Array.from({length:10},(_,x)=>tg(y,mod(y+x,10))).join());}
for(let y=0;y<10;y++)for(let r=0;r<10;r++){starPairs+=Q(y,r)===Q(mod(y+5,10),r);tenPairs+=tg(y,r)===tg(mod(y+5,10),r)}
let boundary=[];for(let y=0;y<10;y++)boundary.push(mod(F(y,2)-F(y,1),10));
let g=(s,b)=>Array.from({length:60},(_,i)=>i).find(i=>i%10===s&&i%12===b);
let four=[[8,8],[3,7],[4,10],[0,2]].map(([s,b])=>{let q=g(s,b),a=Math.floor(q/10)*10;return {pair:stems[s]+branches[b],q,empty:[branches[mod(a+10,12)],branches[mod(a+11,12)]]}});
let E=s=>Math.floor(s/2),B=b=>[4,2,0,0,2,1,1,2,3,3,2,4][b],lu=[2,3,5,6,5,6,8,9,11,0],horse=b=>mod(2-3*mod(b,4),12);
let y=0,b=2,c=5,f=F(y,b),h=F(y,c),rev=mod(y+mod(11-b,12),10),fw=mod(y+mod(b-11,12),10),mate=mod(fw+5,10);
console.log(JSON.stringify({checks,patterns:patterns.size,tenrows:tenrows.size,ct,match,starPairs,tenPairs,boundary,four,example:{palace:stems[f]+branches[b],career:stems[h]+branches[c],tianyuan:stars[f],diyuan:elements[E(rev)],renyuan:elements[mod(E(h)-2,5)],tianjing:elements[E(f)],diwei:elements[B(b)],tianma:branches[lu[h]],diyi:branches[horse(c)],zhiyuan:stars[fw],juzhu:stars[mate]},qRows:[0,1,5].map(y=>Array.from({length:10},(_,r)=>stars[Q(y,r)]).join(""))},null,2));