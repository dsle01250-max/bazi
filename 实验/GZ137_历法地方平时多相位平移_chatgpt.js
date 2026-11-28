// GZ137: GZ135 Ptolemy table (not Huihui actual table), GZ136 inferred rates; idealized local mean noon.
const raw="0 0 0 0 0 0 0 0 0\n6 0 53 0 29 0 14 0 12\n12 1 46 0 57 0 28 0 24\n18 2 39 1 25 0 42 1 20\n24 3 31 1 53 0 56 2 16\n30 4 23 2 19 1 10 3 24\n36 5 15 2 44 1 23 4 32\n42 6 7 3 8 1 35 6 25\n48 6 58 3 31 1 45 8 18\n54 7 48 3 51 1 54 10 22\n60 8 36 4 8 2 3 12 26\n66 9 22 4 24 2 11 15 5\n72 10 6 4 38 2 18 17 44\n78 10 48 4 49 2 25 20 34\n84 11 27 4 56 2 31 23 24\n90 12 0 4 59 2 35 26 36\n93 12 15 5 0 2 37 28 12\n96 12 28 5 1 2 38 29 49\n99 12 39 5 0 2 39 31 25\n102 12 48 4 59 2 39 33 1\n105 12 56 4 57 2 39 34 37\n108 13 3 4 53 2 38 36 14\n111 13 6 4 49 2 38 37 50\n114 13 9 4 44 2 37 39 26\n117 13 7 4 38 2 35 41 2\n120 13 4 4 32 2 32 42 38\n123 12 59 4 25 2 28 44 3\n126 12 50 4 16 2 24 45 28\n129 12 36 4 7 2 20 46 53\n132 12 16 3 57 2 16 48 18\n135 11 54 3 46 2 11 49 32\n138 11 29 3 35 2 5 50 45\n141 11 2 3 23 1 58 51 59\n144 10 33 3 10 1 51 53 12\n147 10 0 2 57 1 43 54 3\n150 9 22 2 43 1 35 54 54\n153 8 38 2 28 1 27 55 45\n156 7 48 2 13 1 19 56 36\n159 6 56 1 57 1 11 57 15\n162 6 3 1 41 1 2 57 55\n165 5 8 1 25 0 52 58 35\n168 4 11 1 9 0 42 59 4\n171 3 12 0 52 0 31 59 26\n174 2 11 0 35 0 21 59 37\n177 1 7 0 18 0 10 59 49\n180 0 0 0 0 0 0 60 0";
const run=(raw)=>{
const rows=raw.split("\n").map(l=>{const [a,...x]=l.split(" ").map(Number);return [a,...[0,2,4,6].map(i=>x[i]+x[i+1]/60)]});
const norm=x=>(x%360+360)%360,fold=x=>Math.min(norm(x),360-norm(x)),sign=x=>norm(x)>180?-1:1;
function tab(a,k){a=fold(a);let i=rows.findIndex(r=>r[0]>=a);if(i===0)return rows[0][k];let [l,h]=[rows[i-1],rows[i]];return l[k]+(h[k]-l[k])*(a-l[0])/(h[0]-l[0]);}
function Q(A,D){let C=norm(2*D),B=norm(A+sign(C)*tab(C,1));return -sign(B)*(tab(B,2)+tab(B,3)*tab(C,4)/60);}
const v={L:13.176394786585501,C:24.38149481973205,A:13.064978488338237,N:.05295586581919006};
const cities={nanjing:{lon:118.8,lat:32.06},seoul:{lon:126.98,lat:37.56}},dt=(cities.nanjing.lon-cities.seoul.lon)/360;
const shifts={L:v.L*dt,C:v.C*dt,A:v.A*dt,N:v.N*dt,S:(v.L-v.C/2)*dt};
const modes={L_only:[0,0],L_and_C:[0,shifts.C/2],L_and_A:[shifts.A,0],full:[shifts.A,shifts.C/2],none:[0,0]};
const st=Object.fromEntries(Object.keys(modes).map(k=>[k,{s:0,abs:0,max:0,count:0}]));
let fullMin=Infinity,fullMax=-Infinity,peak={};
for(let D=0;D<360;D++)for(let A=0;A<360;A++){
let q=Q(A,D),full=shifts.L+Q(A+shifts.A,D+shifts.C/2)-q;fullMin=Math.min(fullMin,full);fullMax=Math.max(fullMax,full);
for(const [k,[a,d]] of Object.entries(modes)){let pred=k==="none"?0:shifts.L+Q(A+a,D+d)-q;let err=pred-full,r=st[k];r.s+=err**2;r.abs+=Math.abs(err);r.count++;if(Math.abs(err)>r.max){r.max=Math.abs(err);peak[k]={A,D,err,full,pred};}}
}
const stats=Object.fromEntries(Object.entries(st).map(([k,r])=>[k,{rmse:Math.sqrt(r.s/r.count),mae:r.abs/r.count,max:r.max,n:r.count}]));
const rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI;
const day=(phi,dec)=>2*deg(Math.acos(-Math.tan(rad(phi))*Math.tan(rad(dec))))/15;
let daylight=[-23.5,0,23.5].map(dec=>{let N=day(cities.nanjing.lat,dec),S=day(cities.seoul.lat,dec);return {dec,nanjingHours:N,seoulHours:S,sunriseSeoulMinusNanjingMinutes:-(S-N)*30};});
return {cities,v,dt,dtMinutes:dt*1440,shifts,fullMin,fullMax,stats,peak,daylight};
};
console.log(JSON.stringify(run(raw),null,2));
