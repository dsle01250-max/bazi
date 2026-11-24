// P343 numeric core actually executed in V8; this saved consolidation not separately executed.
const Y=365.2425,rad=Math.PI/180;
const planets=[["木",398.88,false,93.16,48],["火",779.929,false,57.929,16],["土",378.0916,false,105.2916,60],["金",583.9026,true,33.9062,10],["水",115.876,true,22.376,4]];
const wrap=x=>((x%360)+360)%360,circ=x=>wrap(x+180)-180;
let pass=0,wrong=0,max=0;
for(const [p,S,inner] of planets)for(let a=0;a<360;a+=5)for(let m=0;m<360;m+=5){
 let e=7*Math.sin(m*rad),d=Math.abs(circ(wrap(a+e)+wrap(m-e)-a-m));
 max=Math.max(max,d);if(d<1e-10)pass++;
 if(Math.abs(circ(wrap(a+e)+wrap(m+e)-a-m))<1e-10)wrong++;
}
console.log({pass,wrong,max});
for(const [p,S,inner,old,hold] of planets){
 let ns=360/Y,na=360/S,np=inner?ns:ns-na;
 let orbit=360/(inner?ns+na:np),r=inner?(orbit/Y)**(2/3):(Y/orbit)**(2/3);
 let c=-(np+(np+na)*r*r)/(r*(2*np+na)),stat=Math.acos(c)/rad,ret=(360-2*stat)/na;
 let Q=(a,d)=>Math.atan2(r*Math.sin(a*rad),d+r*Math.cos(a*rad))/rad;
 let n=0,err=0,ma=0,base=0,mb=0;
 for(let a=0;a<360;a++)for(let i=0;i<=40;i++){
  let d=.9+.2*i/40,truth=Q(a,d),q0=Q(a,1),pred=q0+(1-d)/.1*(Q(a,.9)-q0);
  let e=Math.abs(pred-truth),b=Math.abs(q0-truth);
  n++;err+=e;base+=b;ma=Math.max(ma,e);mb=Math.max(mb,b);
 }
 console.log({p,S,orbit,r,stat,ret,old,hold,midHold:old+hold/2,delta:ret-old,elong:inner?Math.asin(r)/rad:null,n,baselineMAE:base/n,baselineMax:mb,rank1MAE:err/n,rank1Max:ma});
}
