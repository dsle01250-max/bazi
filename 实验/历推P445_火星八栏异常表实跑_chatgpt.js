function run(){
const data=`6 60 5 8 144 9 -3593
12 120 10 16 286 18 -3539
18 178 15 24 428 28 -3471
24 236 20 33 570 37 -3396
30 292 24 42 711 46 -3274
36 346 27 51 851 56 -3131
42 399 28 60 989 66 -2968
48 448 29 69 1126 76 -2777
54 494 28 78 1260 88 -2558
60 537 27 87 1393 100 -2288
66 576 24 97 1522 113 -2006
72 609 20 109 1649 126 -1700
78 638 15 121 1772 139 -1367
84 662 10 134 1890 153 -993
90 679 4 148 2002 165 -605
93 685 0 155 2055 177 -394
96 689 -4 162 2106 186 -183
99 692 -8 169 2156 195 5
102 692 -12 176 2203 205 193
105 691 -16 184 2247 216 361
108 688 -19 193 2289 227 529
111 682 -22 202 2328 238 704
114 674 -25 212 2364 249 878
117 665 -28 223 2396 261 1053
120 653 -31 234 2423 275 1227
123 639 -33 244 2444 290 1415
126 623 -35 254 2459 305 1602
129 604 -37 264 2467 321 1771
132 584 -39 275 2469 337 1940
135 561 -40 285 2462 355 2109
138 535 -41 296 2445 374 2278
141 507 -41 307 2416 394 2435
144 479 -41 318 2377 413 2592
147 447 -41 328 2320 432 2726
150 414 -38 334 2245 450 2859
153 379 -36 338 2152 465 2990
156 341 -33 338 2033 478 3121
159 303 -30 334 1890 483 3227
162 262 -27 318 1715 478 3332
165 221 -23 292 1503 467 3404
168 178 -19 258 1260 426 3475
171 134 -15 212 985 359 3529
174 90 -10 147 675 266 3583
177 45 -5 76 345 140 3592
180 0 0 0 0 0 3600`;
const raw=data.split("\n").map(l=>{let [k,...v]=l.split(" ").map(Number);return [k,...v.map(x=>x/60)]}),rows=[[0,0,0,0,0,0,-60],...raw];
const D=Math.PI/180,w=x=>(x%360+360)%360,z=x=>w(x+180)-180,sin=x=>Math.sin(D*x),cos=x=>Math.cos(D*x),arg=(x,y)=>Math.atan2(y,x)/D;
function geo(k){let rho=-6*cos(k)+Math.sqrt(3600-36*sin(k)**2),x=12+rho*cos(k),y=rho*sin(k);return {d:Math.hypot(x,y),q:z(arg(x,y)-k)}}
function ep(d,a){return arg(d+39.5*cos(a),39.5*sin(a))}
function factor(d){let f=x=>Math.asin(39.5/x)/D,m=f(60);return d>=60?-60*(m-f(d))/(m-f(66)):60*(f(d)-m)/(f(54)-m)}
function gen(k){let g=geo(k),c3=-z(arg(12+60*cos(k),60*sin(k))-k),c6=ep(60,k);return [c3,-g.q-c3,c6-ep(66,k),c6,ep(54,k)-c6,factor(g.d)]}
function interp(k,table){let a=table.findIndex(r=>r[0]>=k);if(a===0)return table[0].slice(1);if(a<0)throw Error("range");let l=table[a-1],r=table[a],t=(k-l[0])/(r[0]-l[0]);return l.slice(1).map((v,i)=>v+t*(r[i+1]-v))}
const synthetic=rows.map(r=>[r[0],...gen(r[0])]),six=synthetic.filter(r=>r[0]%6===0),sixRaw=rows.filter(r=>r[0]%6===0),s6=synthetic.map(r=>[r[0],...r.slice(1,6),interp(r[0],six)[5]]);
const err=raw.map(r=>({k:r[0],raw:r.slice(1),gen:gen(r[0]),diff:gen(r[0]).map((v,i)=>(v-r[i+1])*60),factor6:(interp(r[0],six)[5]-r[6])*60}));
function stats(a){return {mae:a.reduce((s,x)=>s+Math.abs(x),0)/a.length,rmse:Math.sqrt(a.reduce((s,x)=>s+x*x,0)/a.length),max:a.reduce((s,x)=>Math.max(s,Math.abs(x)),0)}}
const columns=Array.from({length:6},(_,i)=>stats(err.map(x=>x.diff[i]))),factor6=stats(err.map(x=>x.factor6)),factor3=stats(raw.filter(r=>r[0]%6!==0).map(r=>60*(interp(r[0],sixRaw)[5]-r[6])));
function table(k,a,t=rows,mode=0){let q=interp(Math.abs(z(k)),t),c=(q[0]+q[1])*Math.sign(z(k)),ac=w(a+c),v=interp(Math.abs(z(ac)),t),f=q[5]/60;let epc=v[3]+(f<0?f*v[2]:f*v[4]);if(mode===1)epc=v[3];if(mode===2)epc=v[3]+(f<0?f*v[4]:f*v[2]);return {c,ac,f,base:v[3],delta:epc-v[3],out:w(k-c+Math.sign(z(ac))*epc)}}
function exact(k,a){let g=geo(k);return w(k+g.q+ep(g.d,a-g.q))}
function continuousApprox(k,a){let g=geo(k),ac=a-g.q,f=factor(g.d)/60,v=ep(60,ac);return w(k+g.q+v+(f<0?(-f)*(ep(66,ac)-v):f*(ep(54,ac)-v)))}
let errors=Array.from({length:6},()=>[]),maxpoint;
for(let k=0;k<360;k++)for(let a=0;a<360;a++){let p=exact(k,a),v=[table(k,a).out,table(k,a,synthetic).out,continuousApprox(k,a),table(k,a,rows,1).out,table(k,a,rows,2).out,table(k,a,s6).out];v.forEach((x,i)=>errors[i].push(60*z(x-p)));if(!maxpoint||Math.abs(errors[0].at(-1))>Math.abs(maxpoint.err))maxpoint={k,a,err:errors[0].at(-1)}}
let ex=table(137+8/60,172+46/60),a14={...ex,lon:w(ex.out+115+32/60),roundedManual:244+18/60-(2+43/60)};
if(raw.length!==45||errors[0].length!==129600||!Number.isFinite(a14.lon)||Math.abs(a14.lon-241.6)>.1)throw Error("regression");
return {n:raw.length,columns,factor6,factor3,grid:errors.map(stats),maxpoint,a14,example30:{distance:geo(30).d,factor:factor(geo(30).d),raw:rows.find(r=>r[0]===30)[6]},err}
}
const a=run(),b=run();if(JSON.stringify(a)!==JSON.stringify(b))throw Error('repeat');console.log(JSON.stringify(a,null,2));
