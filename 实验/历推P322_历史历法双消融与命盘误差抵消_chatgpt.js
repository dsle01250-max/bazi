// P322 frozen label/time ablation
console.log(JSON.stringify((function run(){
 const mod=(x,n=12)=>(x%n+n)%n,assert=(x,msg)=>{if(!x)throw Error(msg)};
 const na=[4,6,3,5,4,6,2,5,4,3,2,5,6,3,2,4,6,3,5,4,6,2,5,4,3,2,5,6,3,2];
 const rows=[
  {id:"961-Apr23",J:2072171,y:7,old:{m:4,l:0,d:1},hist:{m:3,l:1,d:1},grade:"conditional historical leap-month start"},
  {id:"961-May22",J:2072200,y:7,old:{m:4,l:1,d:1},hist:{m:4,l:0,d:1},grade:"historical ordinary fourth month start E2"},
  {id:"1050-Dec22",J:2104920,y:6,old:{m:11,l:0,d:30},hist:{m:11,l:0,d:1},grade:"NAOJ historical month start E2"},
  {id:"1050-Dec23",J:2104921,y:6,old:{m:11,l:1,d:1},hist:{m:11,l:0,d:2},grade:"NAOJ consecutive day E2 arithmetic"}
 ];
 const rules=["repeat","next","half"];
 function eff(v,r){return mod(v.m-1+(v.l&&(r==="next"||(r==="half"&&v.d>=16))?1:0))+1}
 function calc(x,y,J,h,mr,ar){
  const m=eff(x,mr),a=eff(x,ar),d=x.d,M=mod(m+1-h),B=mod(m+1+h),L=mod(3+a),R=mod(11-a),C=mod(10-h),Q=mod(4+h),T=mod(L+d-1),A=mod(R-d+1),E=mod(C+d-2),G=mod(Q+d-2),s=mod(2*(y%5)+2+mod(M-2),10);
  const idx=Array.from({length:60},(_,i)=>i).find(i=>i%10===s&&i%12===M),n=na[Math.floor(idx/2)],q=Math.ceil(d/n),r=n*q-d,Z=mod(1+q+(-1)**r*r),D=mod(J+49,60),H=mod(2*D+h,10),W=mod(J,7),K=mod(J+11,28),U=mod(10+2*(x.m-1)+d-1,28);
  return {m,a,d,M,B,L,R,C,Q,T,A,E,G,s,n,Z,D,H,W,K,U,year:y}
 }
 const results=[];let N=0;
 for(const row of rows){
  let count={},sameRules={},example={};
  for(let h=0;h<12;h++)for(let mr of rules)for(let ar of rules){
   const x=calc(row.old,row.y,row.J,h,mr,ar),z=calc(row.hist,row.y,row.J,h,mr,ar);
   const dm=z.m-x.m,da=z.a-x.a,dd=z.d-x.d,dx=row.hist.m-row.old.m;
   for(let k of ["D","H","W","K","C","Q","year"])assert(x[k]===z[k],"fixed J/h invariant");
   for(let [k,v] of Object.entries({M:dm,B:dm,L:da,R:-da,T:da+dd,A:-da-dd,E:dd,G:dd}))assert(mod(z[k]-x[k])===mod(v),"delta "+k);
   assert(mod(z.U-x.U,28)===mod(2*dx+dd,28),"reset T1299");
   for(let k of Object.keys(x))count[k]=(count[k]||0)+(x[k]!==z[k]?1:0);
   if(mr===ar){sameRules[mr]??={N:0,M:0,n:0,Z:0,T:0,E:0,U:0};let a=sameRules[mr];a.N++;for(let k of ["M","n","Z","T","E","U"])a[k]+=x[k]!==z[k];}
   if(h===3&&mr===ar)example[mr]={modern:x,historical:z};
   N++;
  }
  results.push({id:row.id,grade:row.grade,count,sameRules,example});
 }
 let shift=0;for(let h=0;h<12;h++){
  let x=calc({m:11,l:0,d:1},6,2104920,h,"repeat","repeat"),z=calc({m:11,l:0,d:1},6,2104921,h,"repeat","repeat");
  assert(mod(z.D-x.D,60)===1&&mod(z.H-x.H,10)===2&&mod(z.W-x.W,7)===1&&mod(z.K-x.K,28)===1,"actual shift");
  for(let k of ["M","B","Z","U","n","T","E"])assert(x[k]===z[k],"label fixed");shift++;
 }
 return {N,shift,results};
})(),null,2));
