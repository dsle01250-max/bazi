// GZ27: conditional mean-phase proxy, not historical ephemeris.
const mod=(x,m)=>(x%m+m)%m;
const A=["火","孛","木","金","土","月","水","炁","计","罗"];
const Z=["月","土","火","木","水","计","日","月","罗","炁","金","孛"];
const Z2=[...Z]; Z2[0]="计";
const L=[2,3,5,6,5,6,8,9,11,0];
const stats=[];
for(const z of [Z,Z2]){
 const p=Array.from({length:60},(_,i)=>[A[i%10],z[i%12]]);
 stats.push({ordered:new Set(p.map(x=>x.join("/"))).size,
 unordered:new Set(p.map(x=>[...x].sort().join("/"))).size,
 wenchang:L.map((l,i)=>{let b=(l+3)%12,h=mod(2*(i%5)+2+mod(b-2,12),10);return [A[h],z[b]].join("/")})});
}
const P=29.530588853,t0=.37;
let counts=[0,0,0,0],pairs=Array.from({length:4},()=>Array(4).fill(0)),n=0,months={};
for(let k=0;k<235;k++){
 let d0=Math.floor(t0+k*P),d1=Math.floor(t0+(k+1)*P),len=d1-d0;
 months[len]=(months[len]||0)+1;
 for(let d=d0;d<d1;d++)for(let h=0;h<24;h++){
 let t=d+(h+.5)/24,day=d-d0+1,phi=360*mod((t-t0)/P,1),elong=Math.min(phi,360-phi);
 let r=[day===len,day>=27||day<=2,elong<=7,elong<=8];n++;
 for(let i=0;i<4;i++){counts[i]+=Number(r[i]);for(let j=0;j<4;j++)pairs[i][j]+=Number(r[i]!==r[j])}
 }
}
console.log(JSON.stringify({P,t0,n,months,counts,pairs,stats,changedYearColumns:Array.from({length:60},(_,i)=>i).filter(i=>i%12===0),window7:2*7/360*P,window8:2*8/360*P},null,2));
