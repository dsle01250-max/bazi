const V=[146764,145573,144029,142130,139877,137271,134446,132353,129475,126948,124777,122960,121496,120462,120852,122122,123752,125730,128063,130753,133377,135712,138511,140955,143046,144782,146163,147154],A=[[855644,990090,1122443],[843326,975679,1105154],[830106,959581,1086529],[815552,942500,1067277],[800370,925147,1048107],[785270,908230,1029726],[770959,892455,1012917],[758009,878471,999323],[746118,866970,989092],[737495,859617,983369],[732669,856421,982151],[731644,857374,985437],[734414,862477,993230],[740981,871734,1005111],[751272,884649,1020361],[763997,899509,1038020],[777387,915898,1056853],[792146,933101,1076107],[807371,950417,1095199],[822354,967136,1113299],[836383,982546,1129700],[849168,996323,1143078],[860611,1007375,1152948],[868864,1014437,1158466],[873482,1017511,1159641],[874465,1016595,1156472],[871813,1011690,1148961],[865527,1002798,1137244]],W=[268170,268162,268139,268101,268048,267979,267896,267797,267683,267555,267411,267252,267078,266889,266685,266466,266232,265983,265719,265441,265147,264839,264517,264181,263829,263464,263085,262692,262284,261866,261433,260988,260531,260061,259579,259085,258580,258065,257539,257002,256456,255900,255336,254763,254181,253592,252996,252392,251782,251167,250544,249918,249286,248650,248010,247366,246718,246067,245414,244759,244102,243442,242781,242119,241456,240793,240128,239463,238798,238133,237468,236803,236138,235474,234810,234147,233485,232823,232162,231503,230843,230184,229526,228869,228213,227558,226904,226249,225596,224939,224286,223634,222982,222331,221680,221029,220378,219726,219075,218423,217773,217122,216471,215820,215169,214518,213867,213217,212568,211919,211271,210623,209976,209329,208687,208044,207403,206763,206126,205491,204859,204229,203602,202979,202359,201744,201132,200525,199923,199326,198734,198149,197569,196996,196430,195871,195319,194775,194239,193713,193194,192685,192186,191696,191216,190746,190288,189839,189402,188976,188561,188157,187767,187386,187017,186662,186318,185987,185669,185363,185069,184788,184520,184264,184021,183791,183574,183370,183178,182999,182833,182681,182541,182414,182299,182197,182107,182031,181966,181914,181875,181849,181834],B=[181830,181836,181856,181887,181930,181987,182056,182137,182231,182338,182458,182590,182734,182892,183062,183246,183441,183650,183871,184106,184353,184612,184885,185171,185469,185779,186103,186439,186787,187147,187521,187905,188301,188708,189128,189558,190000,190452,190915,191389,191873,192366,192869,193382,193903,194433,194971,195519,196073,196635,197203,197779,198361,198949,199543,200142,200747,201355,201969,202586,203207,203833,204461,205091,205724,206361,206999,207640,208282,208926,209569,210216,210864,211512,212161,212810,213460,214110,214761,215412,216064,216715,216366,218018,218668,219020,219972,220624,221275,221926,222578,223229,223881,224534,225191,225845,226499,227153,227808,228464,229121,229778,230437,231097,231756,232416,233078,233740,234403,235067,235731,236395,237060,237726,238391,239056,239722,240387,241051,241715,242378,243040,243700,244360,245016,245670,246323,246973,247619,248262,248900,249535,250165,250791,251410,252024,252632,253233,253826,254413,254992,255562,256123,256675,257218,257751,258273,258784,259285,259774,260252,260717,261169,261609,262036,262450,262852,263239,263612,263972,264317,264648,264964,265267,265554,265827,266085,266328,266557,266769,266968,267152,267319,267472,267611,267733,267841,267932,268010,268071,268118,268149,268166];
function run(V,A,W,B){
const C=365.2575,T=27.5546,Y=365.2425,S=29.530593,M=13.36875,k=360/C,mod=(x,m)=>((x%m)+m)%m,sum=a=>a.reduce((a,b)=>a+b,0),idx=t=>Math.floor(mod(t,T));
if(W.length!==183||B.length!==183)throw Error("table length");
const rates=V.map(x=>x/1e4),p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=x=>.11081575-.0005815*x-.00000975*x*(x-1);
const lunar=u=>{u=mod(u,T);let z=T/2;return u<6.888?-p(u/.082):u<z?-p((z-u)/.082):u<z+6.888?p((u-z)/.082):p((T-u)/.082)};
const v=u=>{u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)};
const solar=t=>{t=mod(t,Y);let z=Y/2,ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8;return t<=88.909225?ps(t):t<z?ns(z-t):t<=z+93.712025?-ns(t-z):-ps(Y-t)};
const day=t=>Math.floor(t+.06)-.06;
const oldFrac=(d,mid,dusk)=>{let e=23.9*k*Math.PI/180,decl=Math.asin(-Math.sin(e)*Math.cos((d-mid+solar(d-mid))*k*Math.PI/180))*180/Math.PI,dawn=.225-.059204*decl/(23.9*k);return dusk?1-dawn:dawn};
const Bc=B.slice();Bc[82]=217366;Bc[85]=219320; // explicitly sensitivity-only smooth candidates
function table(d,mid,dusk,policy,repair=false){
 let t=mod(d-mid,Y),s=t>=Y/2, u=t-(s?Y/2:0),a=s?(repair?Bc:B):W,other=s?W:(repair?Bc:B);
 let i=Math.min(182,Math.floor(u)),f=u-i,z=policy==="floor"?a[i]:policy==="nearest"?(u>=182.5?other[0]:a[Math.min(182,Math.round(u))]):i===182?a[i]+(other[0]-a[i])*f/(Y/2-182):a[i]+(a[i+1]-a[i])*f;
 let dawn=z/1e6;return dusk?1-dawn:dawn;
}
function bisect(f,l,r){let fl=f(l);if(fl*f(r)>0)throw Error("unbracketed");for(let j=0;j<48;j++){let m=(l+r)/2;if(m===l||m===r)return m;let fm=f(m);if(fl*fm<=0)r=m;else{l=m;fl=fm}}return(l+r)/2}
const stat=a=>({n:a.length,rmse:a.length?Math.sqrt(sum(a.map(x=>x*x))/a.length):null,max:a.length?Math.max(...a.map(Math.abs)):null,bias:a.length?sum(a)/a.length:null});
const make=(i,n)=>Array.from({length:n},(_,j)=>rates[mod(i+j,28)]);
const policies={old:oldFrac,sourceFloor:(d,m,s)=>table(d,m,s,"floor"),sourceNearest:(d,m,s)=>table(d,m,s,"nearest"),sourceLinear:(d,m,s)=>table(d,m,s,"linear"),repairedFloor:(d,m,s)=>table(d,m,s,"floor",true),repairedLinear:(d,m,s)=>table(d,m,s,"linear",true)};
let results={};
for(let mode of ["none","india"]){
let all=Object.fromEntries(Object.keys(policies).map(name=>[name,[]]));
for(let N of [0,19,313,166,319,95,241,47,287,62,222])for(let [Rp,U] of [[20.185,13.1904],[20.205,13.0205]]){
let mid=N*(3652425-Math.floor(N/100))/1e4,start=mid-mod(mid+Rp,S),ts0=i=>start+i*S/4,d1=i=>{let t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)};
const corr=t=>mode==="none"?0:(2+29/60)*Math.sin(2*Math.PI*(t-start)/S)*Math.cos(2*Math.PI*((t-start)/S-(t+U)/T));
const at=i=>{let t=ts0(i),tt=d1(i);if(mode==="none")return tt;let f=x=>(x-t)*360/S-(solar(x-mid)+lunar(x+U))*k;return bisect(x=>f(x)-f(tt)+corr(x),t-.9,t+.9)};
for(let phase=-8;phase<64;phase++){
let old=d1(phase);if(!(old>=mid&&old<mid+Y))continue;
let d=day(at(phase)),db=day(at(phase+1)),n=Math.round(db-d),dusk=mod(phase,4)<2;
for(let [name,frac] of Object.entries(policies)){
let us=Array.from({length:n+1},(_,j)=>d+j+frac(d+j,mid,dusk)+U),i=idx(us[0]),j=idx(us[n]),m=mod(j-i,28),flags=m-n,cycles=Math.floor(us[n]/T)-Math.floor(us[0]/T);
let raw=make(i,m),source=m>=6&&m<=8?A[i][m-6]/1e4:null,adj=(source??sum(raw))-(flags===1?rates[27]:0),skip=raw.slice();
if(flags===1){let a=Array.from({length:m},(_,l)=>mod(i+l,28)).indexOf(27);skip.splice(a<0?m-1:a,1)}
while(skip.length<n)skip.push(rates[mod(i+skip.length,28)]);
all[name].push({id:[N,Rp,phase].join("/"),N,Rp,phase,n,i,j,m,flags,cycles,source:source!==null,extraMinutes:(us[n]-us[0]-n)*1440,frac0:frac(d,mid,dusk),frac1:frac(db,mid,dusk),u0:mod(us[0],T),u1:mod(us[n],T),seqError:(sum(make(i,n))-adj)*k,skipError:(sum(skip)-adj)*k,actualError:(sum(us.slice(0,n).map(x=>rates[idx(x)]))-adj)*k});
}
}}
let base=all.old,baseEx=base.filter(x=>x.flags!==0&&x.cycles===0).map(x=>x.id);
results[mode]=Object.fromEntries(Object.entries(all).map(([name,r])=>{
let counts={},exceptions=r.filter(x=>x.flags!==0&&x.cycles===0);
for(let x of r)counts[x.flags+"/"+x.cycles]=(counts[x.flags+"/"+x.cycles]??0)+1;
return [name,{n:r.length,counts,coverage:r.filter(x=>x.source).length,exceptions,priorFive:r.filter(x=>baseEx.includes(x.id)),changedEndpointIndex:r.filter((x,i)=>x.i!==base[i].i||x.j!==base[i].j).length,changedBranch:r.filter((x,i)=>x.flags!==base[i].flags||x.cycles!==base[i].cycles).length,clockDeltaMinutes:stat(r.flatMap((x,i)=>[(x.frac0-base[i].frac0)*1440,(x.frac1-base[i].frac1)*1440])),end:{seq:stat(r.map(x=>x.seqError)),actual:stat(r.map(x=>x.actualError)),skip:stat(r.map(x=>x.skipError)),ordinarySkip:stat(r.filter(x=>!(x.flags!==0&&x.cycles===0)).map(x=>x.skipError))}}]
}));
}
let bad=[];for(let [s,a] of [["winter",W],["summer",B]])for(let j=1;j<a.length;j++)if(s==="winter"?a[j]>a[j-1]:a[j]<a[j-1])bad.push({s,j,before:a[j-1],value:a[j]});
return {scope:"V8 experiment; Nanjing historical published table electronic transcription, not verified print. Winter/summer dawn millionths, dusk derived by complement per source, no full four-column audit. Mean-solstice date index floor/nearest/interpolation candidates, not verified 定盈縮曆 lookup. Fixed previous epoch/civil day .06, no longitude correction. Repaired values sensitivity only.",table:{n:W.length+B.length,monotoneViolations:bad,repairCandidates:[{day:82,original:B[82],candidate:Bc[82]},{day:85,original:B[85],candidate:Bc[85]}],seams:[W[182],B[0],B[182],W[0]]},results};
}
console.log(JSON.stringify(run(V,A,W,B),null,2));
