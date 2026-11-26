const D=[..."土土木火金水日月水金火木"],Z=[..."月土火木水计日月罗炁金孛"],T=["土水木","金月火","日木土","金火月"],W=["日木土","金月火","土水木","金火月"];
const n=s=>s[1]+s[0]+s[2],mod=(x,m)=>((x%m)+m)%m,parent={罗:"火",炁:"木",计:"土",孛:"水"};
let out={};
for(const [key,A] of [["D",D],["Z",Z],["Zparent",Z.map(x=>parent[x]??x)]]){
 let scores=[];
 for(const d of [1,-1])for(let r=0;r<12;r++){
 let a=D.map((_,b)=>A[mod(d*b+r,12)]);
 let member=0,ordered=0,set=0;
 for(let b=0;b<12;b++){
 const t=T[b%4], q=[a[b],a[(b+4)%12],a[(b+8)%12]];
 member+=Number(t.includes(a[b])); ordered+=Number([t,n(t)].includes(q.join(""))); set+=Number(q.sort().join("")===[...t].sort().join(""));
 }
 scores.push({d,r,member,ordered,set});
 }
 out[key]={fixed:scores[0],maxMember:Math.max(...scores.map(x=>x.member)),maxOrdered:Math.max(...scores.map(x=>x.ordered)),maxSet:Math.max(...scores.map(x=>x.set))};
}
let state=[];
for(let b=0;b<12;b++)for(let h=0;h<2;h++)state.push({b,h,s:h?n(T[b%4]):T[b%4]});
out.states={ordered:new Set(state.map(x=>x.s)).size,unordered:new Set(state.map(x=>[...x.s].sort().join(""))).size};
out.Dorotheus=state.filter(x=>{const t=W[mod(10-x.b,12)%4];return x.s===(x.h?n(t):t)}).length;
out.P4071={sunDay:T[0],moonNight:n(T[1]),fateDay:T[3],fateNight:n(T[3]),ascDay:T[3],ascNight:n(T[3]),hourDay:T[0],hourNight:n(T[0]),monthDay:T[2],monthNight:n(T[2])};
if(out.Dorotheus!==24||out.states.ordered!==8||out.states.unordered!==3||out.D.maxSet!==0||out.Z.maxSet!==0||out.Zparent.maxSet!==0)throw Error("regression");
console.log(JSON.stringify(out,null,2));