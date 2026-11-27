// run with Node
function run(){
 const mod=x=>(x%12+12)%12;
 const W1={女:11.5,柳:14,星:7},W2={女:10,柳:12,星:6};
 const test=(w,bD)=>[{name:"女三→柳四",u:3-2,v:4-3},{name:"虚六→星五",u:w.女-2+6,v:w.柳-3+5},{name:"斗十九→张一",u:19-bD,v:w.柳-3+w.星+1}].map(x=>({...x,res:x.v-x.u}));
 const eps=23.44*Math.PI/180;
 const asc=(phi,t)=>{const p=phi*Math.PI/180,H=(t-12)*Math.PI/12,A=Math.cos(p)*Math.cos(H),D=Math.cos(p)*Math.sin(H)*Math.cos(eps)+Math.sin(p)*Math.sin(eps);let L=Math.atan2(-A,D);if(-Math.sin(H)*Math.cos(L)+Math.cos(H)*Math.cos(eps)*Math.sin(L)<0)L+=Math.PI;return ((L*180/Math.PI+180)%360+360)%360-180};
 const geometry=[0,20,40,55].map(phi=>{const a=asc(phi,5.01),b=asc(phi,6.99);return{phi,a,b,span:b-a,minimax:(b-a)/2}});
 return {examplePalace:mod(0+3-9),v1:test(W1,3),compilation:test(W2,4),equal:2*30.438+10*30.4379,stated:365.205,year:365.25,unequal:[31.5,27.75,28.5,29.5,30.75,30,30,27.5,28,27.5,32,32.5].reduce((a,b)=>a+b,0),geometry}
}
console.log(JSON.stringify(run(),null,2));
