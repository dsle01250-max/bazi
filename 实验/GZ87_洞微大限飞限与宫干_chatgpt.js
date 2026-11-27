// Node
function run(){
 const names=["命","財","兄","田","男","奴","妻","疾","遊","官","福","貌"],mod=x=>(x%12+12)%12;
 const len=[15,5,5,4.5,4.5,4.5,11,7,8,15,11,10],order=[0,11,10,9,8,7,6,5,4,3,2,1];
 const raw=["命命妻妻男遊命命妻妻男遊命命妻","貌貌奴奴田疾貌貌奴奴","福福男男妻兄福福男男妻","官官田田財奴官官田田財奴官官田","遊遊兄兄男命遊遊","疾疾財財田貌疾","妻妻命命福兄妻妻命命福","奴奴貌貌財","男男福福","田田官官疾","兄兄遊遊福","財財疾疾"];
 const blocks=[];let start=0;for(let i=0;i<12;i++){let x=order[i],s=raw[i];const calc=sign=>Array.from({length:s.length},(_,j)=>names[mod(x+[0,0,6,6,sign*4,-sign*4][j%6])]).join("");let p=calc(1),n=calc(-1);blocks.push({house:names[x],start,end:start+len[x],text:s,plus:p,minus:n,plusHits:[...s].filter((z,j)=>z===p[j]).length,minusHits:[...s].filter((z,j)=>z===n[j]).length});start+=len[x]}
 const fixedPlus=blocks.reduce((a,b)=>a+b.plusHits,0),fixedMinus=blocks.reduce((a,b)=>a+b.minusHits,0),best=blocks.reduce((a,b)=>a+Math.max(b.plusHits,b.minusHits),0),N=raw.join("").length;
 const first7=blocks.slice(0,7),full=first7.reduce((a,b)=>a+b.text.length,0);
 let parity=[];for(let origin=0;origin<2;origin++)for(let polarity of [-1,1]){let hit=0;for(let i=0;i<12;i++){let s=(mod(origin-order[i])%2===0?1:-1)*polarity;hit+=s===1?blocks[i].plusHits:blocks[i].minusHits}parity.push({origin,polarity,hit})}
 const ref=raw.join("");let smallAgreement=0;for(let i=0;i<77;i++)smallAgreement+=+(names.indexOf(ref[i])===i%12);
 const H=(y,b)=>((2*y+2+mod(b-2))%10+10)%10;let labels=0,wrap=0;for(let y=0;y<10;y++)for(let C=0;C<12;C++)for(let a=0;a<12;a++){let b=mod(C-a);labels+=+(H(y,b)%2===b%2);wrap+=+(H(y,b)!==((H(y,C)-a)%10+10)%10)}
 return {sum:start,N,full,rawDuration:99,missingDuration:1.5,blocks,fixedPlus,fixedMinus,best,parity,smallAgreement,palaceStem:{N:1440,legal:labels,continuousMismatch:wrap}}
}
console.log(JSON.stringify(run(),null,2));
