function run(){
const L=["火","金","水","月","日","水","金","火","木","土","土","木"],E=["日","月",null,"木",null,"水","土",null,null,"火",null,"金"];
const T=[["日","木","土"],["金","月","火"],["土","水","木"],["金","火","月"]];
const B=[["木6","金6","水8","火5","土5"],["金8","水6","木8","土5","火3"],["水6","木6","金5","火7","土6"],["火7","金6","水6","木7","土4"],["木6","金5","土7","水6","火6"],["水7","金10","木4","火7","土2"],["土6","水8","木7","金7","火2"],["火7","金4","水8","木5","土6"],["木12","金5","水4","土5","火4"],["水7","木7","金8","土4","火4"],["水7","金6","木7","火5","土5"],["金12","木4","水3","火9","土2"]].map(a=>a.map(v=>[v[0],+v.slice(1)]));
const total={};for(const b of B)for(const [p,n] of b)total[p]=(total[p]??0)+n;
function term(z,x){for(const [p,n] of B[z]){if(x<n)return p;x-=n}throw Error("range")}
const order=["火","日","金","水","月","土","木"];
function score(z,x,night,variant,opts={}){
 let t=[...T[z%4]];if(variant==="BFJV"&&z%4===3)[t[0],t[1]]=[t[1],t[0]];if(night)[t[0],t[1]]=[t[1],t[0]];
 const roles=[["house",L[z],4],["exalt",E[z],3],["trip1",t[0],2],["trip2",t[1],1],["term",term(z,x),1]];
 if(opts.third)roles.push(["third",t[2],1]);if(opts.face)roles.push(["face",order[(3*z+Math.floor(x/10))%7],1]);
 let sums={};for(const [r,p,n] of roles){if(!p)continue;sums[p]=(sums[p]??0)+n*(opts.double==="role"&&r==="house"?2:1)}if(opts.double==="star")sums[L[z]]*=2;
 let top=Object.keys(sums).filter(p=>sums[p]===Math.max(...Object.values(sums)));const raw=top.slice().sort().join("");if(top.includes(L[z]))top=[L[z]];
 return {roles,sums,raw,winner:top.sort().join("")};
}
const rows=[];for(let z=0;z<12;z++)for(let d=0;d<30;d++){let x=d+.5,a=score(z,x,false,"G"),b=score(z,x,true,"G"),c=score(z,x,false,"BFJV"),e=score(z,x,true,"BFJV");rows.push({z,x,a,b,c,e});}
const stats={dayNightG:rows.filter(r=>r.a.winner!==r.b.winner).length,dayNightBFJV:rows.filter(r=>r.c.winner!==r.e.winner).length,waterDay:rows.filter(r=>r.a.winner!==r.c.winner).length,waterNight:rows.filter(r=>r.b.winner!==r.e.winner).length,bySign:[],rawTie:0,unresolved:0,houseDoubleScoreDiff:0,houseDoubleWinnerDiff:0,thirdWinnerDiff:0,faceWinnerDiff:0,termNotWinner:0,houseNotWinner:0,roleSum: {},termOwnerCounts:total};
for(let z=0;z<12;z++){let rr=rows.filter(r=>r.z===z);stats.bySign.push({z,dayNight:rr.filter(r=>r.a.winner!==r.b.winner).length,variantDay:rr.filter(r=>r.a.winner!==r.c.winner).length,variantNight:rr.filter(r=>r.b.winner!==r.e.winner).length});}
for(const r of rows)for(let night of [false,true]){const a=night?r.b:r.a;const b=score(r.z,r.x,night,"G",{double:"role"}),c=score(r.z,r.x,night,"G",{double:"star"});stats.rawTie+=+(a.raw.length>1);stats.unresolved+=+(a.winner.length>1);stats.houseDoubleScoreDiff+=+(b.sums[L[r.z]]!==c.sums[L[r.z]]);stats.houseDoubleWinnerDiff+=+(b.winner!==c.winner);stats.thirdWinnerDiff+=+(a.winner!==score(r.z,r.x,night,"G",{third:true}).winner);stats.faceWinnerDiff+=+(a.winner!==score(r.z,r.x,night,"G",{face:true}).winner);stats.termNotWinner+=+!a.winner.includes(term(r.z,r.x));stats.houseNotWinner+=+!a.winner.includes(L[r.z]);let sum=Object.values(a.sums).reduce((s,x)=>s+x,0);stats.roleSum[sum]=(stats.roleSum[sum]??0)+1;}
const aries={day:score(0,10,false,"G"),night:score(0,10,true,"G"),dayHouseDouble:score(0,10,false,"G",{double:"role"})};
const checks=[B.every(b=>b.reduce((s,x)=>s+x[1],0)===30),rows.length===360,Object.values(total).reduce((a,b)=>a+b,0)===360,aries.day.sums.日===5,aries.day.winner==="日",aries.night.winner==="火",aries.dayHouseDouble.winner==="火",rows.every(r=>r.z%4===3?(r.a.winner===r.e.winner&&r.b.winner===r.c.winner):(r.a.winner===r.c.winner&&r.b.winner===r.e.winner)),stats.rawTie>=stats.unresolved,stats.houseDoubleWinnerDiff===0,JSON.stringify([total.土,total.木,total.火,total.金,total.水])==="[57,79,66,82,76]"];if(checks.some(x=>!x))throw Error(JSON.stringify(checks));
return {L,E,T,B,stats,aries,checks:checks.length,rows};
}
console.log(JSON.stringify(run(),null,2));
