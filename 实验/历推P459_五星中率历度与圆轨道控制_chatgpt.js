function run(){
const U=3040,C=4441519/12160,Y=1110343/U,fac=360/C,g=(d,n=0)=>d*760+n,mirror=a=>[...a,...a.slice().reverse()],sum=a=>a.reduce((s,x)=>s+x,0),mean=a=>sum(a)/a.length,mae=a=>mean(a.map(Math.abs)),rad=Math.PI/180,wrap=x=>((x+180)%360+360)%360-180;
const J=[[g(17,332),g(3,332),g(1,357)],[g(112),g(18,656),g(9,337)],[g(27),0,g(2,220)],[g(43),-g(5,369),g(3,475)],[g(43),-g(5,369),g(3,475)],[g(27),0,g(3,210)],[g(112),g(18,65),g(9,337)],[g(17,332),g(3,332),g(1,358)]],Jc=J.map(x=>x.slice());Jc[2][2]=Jc[5][2]=g(2,210);Jc[6][1]=g(18,656);Jc[7][0]=g(17,333);Jc[7][1]=g(3,333);
const M=[[g(71,735),g(54,735),g(38,201)],[g(214),g(136),g(113,596)],[g(60),g(25),g(31,685)],[g(13),0,g(6,693)],[g(31),-g(8,473),g(16,367)],[g(31),-g(8,473),g(16,367)],[g(13),0,g(6,693)],[g(60),g(25),g(31,685)],[g(214),g(136),g(113,596)],[g(71,736),g(54,736),g(38,201)]];
const S=mirror([[g(18,415),g(1,415),480],[g(83),g(7,241),g(2,623)],[g(37,380),0,g(1,208)],[g(50),-g(2,334),g(1,531)]]);
const Vh=[[g(41,719),g(52,719)],[g(171),g(206)],[g(12),g(12)],[g(42),g(31)],[g(8),0],[g(10),-g(5)],[g(6),-g(5)]],Vc=Vh.map(x=>x.slice());Vc[6][0]=g(7);const Vd=Vh.map(x=>x.slice());Vd[3][0]=g(43);
const Mh=[[g(16,715),g(33,715)],[g(12),g(17)],[g(9),g(9)],[g(6),g(4)],[g(3),0],[g(11),-g(6)]];
const ik=h=>mirror(h.map(([d,v])=>[d,v,d]));
const jk=[[350,281],[350,281],[267,221],[470,403],[510,467],[270,222],[267,227],[350,281]],mk=[[127,30],[127,30],[203,54],[203,54],[203,48],[203,48],[203,48],[203,54],[203,54],[127,30]],sk=[[12,11],[12,11],[10,9],[20,17],[5,4],[20,17],[10,9],[12,11]],vk=[[797,209],[791,209],[515,156],[515,137],[515,92],[515,86],[515,84],[515,83],[515,84],[515,86],[515,92],[515,137],[515,156],[797,209]],wk=[[286,287],[286,287],[495,194],[496,195],[497,196],[498,197],[500,198],[498,198],[497,196],[496,195],[493,194],[286,287]];
const specs=[["Jupiter",J,jk,121257906,0,[70,72]],["Jupiter_candidate",Jc,jk,121257906,0,[70,72]],["Mars",M,mk,237100386,0,[235,232]],["Saturn",S,sk,114939998,0,[39,40]],["Venus",ik(Vh),vk,177503012,1,[262,260]],["Venus7",ik(Vc),vk,177503012,1,[262,260]],["Venus43",ik(Vd),vk,177503012,1,[262,260]],["Mercury",ik(Mh),wk,35227972,1,[133,132]]];
function geometry(r,q,P){
const ne=360/Y,np=ne*q,cos=(r*r*q+1)/(r*(q+1));if(cos>1||cos< -1)return {valid:false,cos};
const psi=Math.acos(cos)/rad,D=2*psi*P/360,t=D/2;
function lon(t){let a=np*t*rad,b=ne*t*rad;return Math.atan2(r*Math.sin(a)-Math.sin(b),r*Math.cos(a)-Math.cos(b))/rad}
return {valid:true,r,q,stationPhase:psi,retroD:D,retroA:-wrap(lon(t)-lon(-t)),conjSpeed:(r*q+1)/(r+1),inferiorOrOppSpeed:(r*q-1)/(r-1),conjK:(r+1)/(r*Math.abs(1-q))};
}
let out={};for(let [name,tab,K,raw,inner,ip] of specs){
const P=raw/(100*U),q=1+(inner?1:-1)*Y/P,period=Y/q,expectedL=inner?1:q,expectedV=inner?P:P-Y;
let rows=tab.map(([d,v,l],i)=>{let ratio=K[i][0]/K[i][1],simple=d/Math.abs(d-v);return {i:i+1,D:d/760,V:v/760,L:l/760,LerrTicks:l-d*expectedL,K:ratio,Kavg:simple,KavgRel:ratio/simple-1,avgV:v/d}});
const d=sum(tab.map(x=>x[0]))/760,v=sum(tab.map(x=>x[1]))/760,l=sum(tab.map(x=>x[2]))/760,strict=sum(rows.filter(x=>x.V<0).map(x=>x.D)),stay=sum(rows.filter(x=>x.V===0).map(x=>x.D)),arc=-sum(rows.filter(x=>x.V<0).map(x=>x.V))*fac;
let rK=Math.pow(q,-2/3),rI=inner?mean(ip)/360:360/mean(ip),rK0=1/(rows[0].K*Math.abs(1-q)-1);
if(inner)rK0=1/(rows[0].K*Math.abs(1-q)-1); // conjunction K=(r+1)/(r |1-q|), infer r from tabulated K, diagnostic only
out[name]={P,q,period,expectedL,expectedV,Dsum:d,Vsum:v,Lsum:l,DresTicks:(d-P)*760,VresTicks:(v-expectedV)*760,LresTicks:(l-expectedL*d)*760,LmaxTick:Math.max(...rows.map(x=>Math.abs(x.LerrTicks))),Lwithin1:rows.filter(x=>Math.abs(x.LerrTicks)<=1).length,rows,strict,half:strict+stay/2,full:strict+stay,arc,firstKdiff:rows[0].K-rows[0].Kavg,firstKratio:rows[0].K/rows[0].Kavg,firstK_radius:rK0,kepler:geometry(rK,q,P),indiaCircle:geometry(rI,q,P),KCircle:rK0>0?geometry(rK0,q,P):null};
}
return out;
}
console.log(JSON.stringify(run(),null,2));
