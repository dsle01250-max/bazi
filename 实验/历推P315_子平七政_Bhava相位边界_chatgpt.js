// P315 V8 geometry and discrete boundary test
console.log(JSON.stringify((function run(){
 const mod=(x,n=12)=>(x%n+n)%n,rad=Math.PI/180,eps=23.44*rad;
 function check(x,msg){if(!x)throw Error(msg)}
 function solar(lambda,phi){const d=Math.asin(Math.sin(lambda*rad)*Math.sin(eps));const H=Math.acos(-Math.tan(phi*rad)*Math.tan(d));return 720-720*H/Math.PI}
 let identities=0,oldSame=0;
 for(let m=1;m<=12;m++)for(let h=0;h<12;h++){
  const s=mod(m+9),G=mod(10-s),Z=mod(4-m-h),Q=mod(G+3-h),B=mod(s+h-3);
  check(G===mod(1-m)&&Q===Z&&mod(10-Z)===B,"monthly anchor");
  oldSame+=Z===mod(m+h+2);
  for(let n=1;n<=12;n++){const body=mod(n+1+h);check(mod(Z+body)===mod(5+n-m),"body reflection");identities++;}
 }
 let rows=[],total=0;
 for(let phi of [0,20,40,55]){
  let hit=0,counts=[0,0,0],err=0,min=1440,max=0,n=0,examples=[];
  for(let s=0;s<12;s++)for(let f of [0,15,29]){
   let L=30*s+f,R=solar(L,phi),D=R-4*f-300,k=0;
   for(let i=0;i<1440;i++){
    let t=i+.5,h=mod(Math.floor((t+60)/120)),zp=mod(s+h-3);
    let bh=mod(Math.floor((L+(t-R)/4)/30));
    let d=mod(bh-zp);if(d===0)k++;else if(d===1||d===11)counts[1]++;else counts[2]++;
    n++;
   }
   let expected=12*Math.max(0,120-Math.abs(Math.ceil(D-.5)));check(k===expected,"phase formula");
   counts[0]+=k;hit+=k;min=Math.min(min,k);max=Math.max(max,k);err=Math.max(err,Math.abs(D));
   if(s===0||s===3||s===6||s===9)examples.push({L,R:+R.toFixed(4),phase:+D.toFixed(4),hit:k});
  }
  total+=n;rows.push({phi,hit,n,counts,min,max,maxPhase:+err.toFixed(4),examples});
 }
 return {identities,oldSame,total,rows};
})(),null,2));
