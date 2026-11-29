function audit(){
const L=[["日","木","土"],["金","月","火"],["土","水","木"],["金","火","月"]];
const D=[["日","木","土"],["金","月","火"],["土","水","木"],["金","火","月"]];
const swap=(a,n)=>n?[a[1],a[0],a[2]]:a;
const mod=(a,b)=>((a%b)+b)%b;
const f=["水","金","火","木"]; const proj={"日":"火","月":"水","木":"木","火":"火","土":"土","水":"水","金":"金"};
let match=0,primary=0,any=0,third=0,tab=[];
for(let z=0;z<12;z++)for(let n=0;n<2;n++){
 let b=mod(10-z,12), g=mod(10-b,4), a=swap(L[g],n), d=swap(D[z%4],n);
 match+=Number(a.join()==d.join()); primary+=Number(proj[a[0]]===f[b%4]);any+=Number(a.some(x=>proj[x]===f[b%4]));third+=Number(proj[a[2]]===f[b%4]);
 tab.push({z,b,n,a,element:f[b%4]});
}
const candidates=[];for(const e of [-1,1])for(let a=0;a<12;a++){let hits=0;for(let z=0;z<12;z++)for(let n=0;n<2;n++){let b=mod(a+e*z,12);hits+=Number(swap(L[mod(10-b,4)],n).join()===swap(D[z%4],n).join())}candidates.push({e,a,hits})}
const tj=Array.from({length:12},(_,z)=>[0,1].map(n=>D[z%4][z<4?n:z<8?1-n:2]));
let tjfirst=0,tjmember=0,tjthird=0;for(let z=0;z<12;z++)for(let n=0;n<2;n++){let a=swap(D[z%4],n);tjfirst+=Number(tj[z][n]===a[0]);tjmember+=Number(a.includes(tj[z][n]));tjthird+=Number(tj[z][n]===a[2])}
return {match,primary,any,third,candidates:candidates.filter(x=>x.hits===24),tajika:{first:tjfirst,member:tjmember,third:tjthird},tab};
}
console.log(JSON.stringify(audit(),null,2));