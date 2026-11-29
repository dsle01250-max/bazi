function audit(){
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const Q=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return [a/g,b/g]};
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
const sum=a=>a.reduce(add,Q(0)),mix=(a,b,d)=>add(Q(a),Q(b,d)),show=a=>({fraction:a.join('/'),decimal:Number(a[0])/Number(a[1])});
const Y3=Q(562120,1539),Y4=Q(1461,4),t3=(a,b)=>mul(Y3,Q(a,b)),t4=(a,b)=>mul(Y4,Q(a,b));
const rows=[['木',1728,1583,4327,4725],['火',13824,6469,879,1876],['土',4320,4175,9096,9415],['金',3456,2161,5830,4661],['水',9216,29041,11908,1889]];
const periods=rows.map(([planet,a,b,c,d],i)=>{const inner=i>=3,T3=t3(a,b),T4=t4(d*(inner?2:1),c),R3=inner?Q(1):Q(a-b,a),R4=inner?Q(1):Q(d-c,d);return{planet,T3:show(T3),T4:show(T4),delta_hours:show(mul(sub(T4,T3),Q(24))),R3:show(R3),R4:show(R4),P3:show(mul(Y3,inner?Q(a,a+b):Q(a,a-b))),P4:show(mul(Y4,inner?Q(2*d,2*d+c):Q(d,d-c))),arc3:show(mul(T3,R3)),arc4:show(mul(T4,R4))}});
const df=6469*4617,ds=4175*4617,dv=2161*4617,dm=29041*4617;
const block=(name,segments,expectedT,expectedA,printedT,printedA)=>{let t=sum(segments.map(x=>x[0])),a=sum(segments.map(x=>x[1]));return{name,T:show(t),A:show(a),dT_model:show(sub(t,expectedT)),dA_model:show(sub(a,expectedA)),dT_print:show(sub(t,printedT)),dA_print:show(sub(a,printedA))}};
const seg=(t,a)=>[typeof t==='number'?Q(t):t,typeof a==='number'?Q(a):a],rseg=(t,a,b)=>[typeof t==='number'?Q(t):t,mul(typeof t==='number'?Q(t):t,Q(a,b))];
const f=t3(13824,6469),s=t3(4320,4175),v=t3(3456,2161),m=t3(9216,29041),f4=t4(1876,879),s4=t4(9415,9096),v4=t4(9322,5830),m4=t4(3778,11908);
const V3m=[rseg(6,-1,2),seg(8,0),rseg(46,33,46),rseg(184,107,92),seg(83,mix(113,4365220,dv))];
const V3e=[rseg(mix(181,45,107),107,92),rseg(46,33,46),seg(mix(7,62,107),0),rseg(6,-1,2),seg(mix(16,1295352,dv),neg(mix(14,3069868,dv)))];
const M3m=[seg(1,-2),seg(2,0),rseg(7,6,7),rseg(18,4,3),seg(mix(37,122029605,dm),mix(68,46610128,dm))];
const M3e=[rseg(Q(33,2),4,3),rseg(7,6,7),seg(Q(3,2),0),seg(1,-2),seg(24,neg(mix(6,58662820,dm)))];
const V4half=[seg(5,-4),seg(10,-6),seg(8,0),seg(46,33),seg(91,106),seg(91,113),seg(mix(41,281,23320),mix(50,281,23320))];
const M4half=[seg(9,-7),seg(1,-1),seg(2,0),seg(9,8),seg(20,25),seg(mix(16,44805,47632),mix(32,44805,47632))];
const blocks=[
block('三统火',[rseg(276,53,92),seg(10,0),seg(62,-17),seg(10,0),rseg(276,53,92),seg(mix(146,15689700,df),mix(114,8218005,df))],f,mul(f,Q(7355,13824)),mix(780,15689700,df),mix(415,8218005,df)),
block('三统土',[rseg(87,1,15),seg(34,0),rseg(101,-5,81),seg(mix(33,862455,ds),0),rseg(85,1,15),seg(mix(37,17170170,ds),mix(7,8736570,ds))],s,mul(s,Q(145,4320)),mix(377,18032625,ds),mix(12,13210500,ds)),
block('三统金',[...V3m,...V3e],v,v,mix(584,1295352,dv),mix(584,1295352,dv)),
block('三统水',[...M3m,...M3e],m,m,mix(115,122029605,dm),mix(115,122029605,dm)),
block('四分火',[seg(mix(71,2694,3516),mix(55,4509,7032)),seg(184,112),seg(92,48),seg(11,0),seg(62,-17),seg(11,0),seg(92,48),seg(184,112),seg(mix(71,2694,3516),mix(55,4509,7032))],f4,mul(f4,Q(997,1876)),mix(779,1872,3516),mix(414,993,3516)),
block('四分土',[seg(mix(19,2163,72768),mix(3,29451,72768)),seg(86,6),seg(33,0),seg(102,-6),seg(33,0),seg(86,6),seg(mix(19,2163,72768),mix(3,29451,72768))],s4,mul(s4,Q(319,9415)),mix(378,2163,36384),mix(12,29451,36384)),
block('四分金',[...V4half,...V4half],v4,v4,mix(584,562,23320),mix(584,562,23320)),
block('四分水',[...M4half,...M4half],m4,m4,mix(115,41978,47632),mix(115,41978,47632))];
const parts=[[v,V3m,V3e],[m,M3m,M3e]].map(([t,ms,es],i)=>({planet:['金','水'][i],morning:show(sum(ms.map(x=>x[0]))),evening:show(sum(es.map(x=>x[0]))),morning9over16:show(mul(t,Q(9,16))),morning_delta:show(sub(sum(ms.map(x=>x[0])),mul(t,Q(9,16))))}));
return{denominators:{df,ds,dv,dm},periods,blocks,parts};
}
console.log(JSON.stringify(audit(),null,2));
