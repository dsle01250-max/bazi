// P347 numeric cores actually executed in V8; saved consolidation not independently rerun.
// Yano Table 3 electronic extraction; angles and c3,c4,q1,Sanj,Hui in degrees and arcminutes respectively.
const rows=[[4,11,-1,12,13,13],[6,17,-1,19,19,19],[10,28,-2,31,31,31],[20,56,-4,60,61,61],[30,82,-5,87,87,87],[46,119,-3,123,123,123],[50,128,-2,130,130,130],[60,145,1,145,145,145],[70,159,4,155,155,156],[75,164,6,158,159,159],[80,168,7,161,161,161],[114,160,9,151,152,152],[120,153,8,144,145,145],[125,145,7,138,138,138],[135,126,5,121,121,121],[160,62,1,61,61,61],[170,31,0,31,31,31],[180,0,0,0,0,0]];
for(const [name,f] of [["plus",r=>r[1]+r[2]],["minus",r=>r[1]-r[2]],["paper",r=>r[3]],["Sanj",r=>r[4]]]){
 const err=rows.map(r=>f(r)-r[5]);console.log({name,n:rows.length,mae:err.reduce((s,e)=>s+Math.abs(e),0)/err.length,max:Math.max(...err.map(Math.abs)),exact:err.filter(e=>e===0).length,within1:err.filter(e=>Math.abs(e)<=1).length,err});
}
// Suryasiddhanta II.34-45, continuous trigonometric surrogate, no calendar anchor.
const rad=Math.PI/180,deg=1/rad,sin=x=>Math.sin(x*rad),cos=x=>Math.cos(x*rad);
const data=[["火",75,72,235,232],["水",30,28,133,132],["木",33,32,70,72],["金",12,11,262,260],["土",49,48,39,40]];
const wrap=x=>((x+180)%360+360)%360-180;
for(const [p,me,mo,se,so] of data){
 const radius=(a,b,x)=>(a+(b-a)*Math.abs(sin(x)))/360;
 const M=(x,w,variable=true)=>{let a=w-x,r=variable?radius(me,mo,a):me/360;return Math.asin(r*sin(a))*deg};
 const S=(x,u,variable=true)=>{let a=u-x,r=variable?radius(se,so,a):se/360;return Math.atan2(r*sin(a),1+r*cos(a))*deg};
 const F=(x,w,u,variable=true)=>{let x1=x+S(x,u,variable)/2,x2=x1+M(x1,w,variable)/2,x3=x+M(x2,w,variable);return x3+S(x3,u,variable)};
 let n=0,err={single:[0,0],seq:[0,0],fixed:[0,0],wrong:[0,0]},maxIdentity=0;
 for(let w=0;w<360;w+=5)for(let u=0;u<360;u+=5){
 let f=F(0,w,u),m=M(0,w),s=S(0,u);
 const a=u,r=radius(se,so,a),y=r*sin(a),x=1+r*cos(a);
 maxIdentity=Math.max(maxIdentity,Math.abs(Math.asin(y/Math.hypot(x,y))*deg-Math.atan2(y,x)*deg));
 const x2=s/2+M(s/2,w)/2,xwrong=x2+M(x2,w);
 const cases={single:m+s,seq:m+S(m,u),fixed:F(0,w,u,false),wrong:xwrong+S(xwrong,u)};
 for(const [k,v] of Object.entries(cases)){let e=Math.abs(wrap(v-f));err[k][0]+=e;err[k][1]=Math.max(err[k][1],e)}n++}
 for(const k in err)err[k][0]/=n;
 console.log({p,n,maxIdentity,err,example:[F(0,90,120),M(0,90)+S(0,120),M(0,90)+S(M(0,90),120)]});
 if(maxIdentity>1e-12||n!==5184)throw Error("grid check");
}
