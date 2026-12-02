// GZ507: actual V8 arithmetic tests; formal models, not historical transmission.
const mod=(x,n)=>(x%n+n)%n;const r=x=>mod(5-x,12);
let b=0,anti=0,tri=0,dist=0,order=0,fixed=0;
for(let x=0;x<12;x++)for(let y=0;y<12;y++){
 b++;anti+=mod(r(y)-r(x),12)===mod(x-y,12);
 tri+=(mod(y-x,12)%4===0)===(mod(r(y)-r(x),12)%4===0);
 dist+=Math.min(mod(y-x,12),mod(x-y,12))===Math.min(mod(r(y)-r(x),12),mod(r(x)-r(y),12));
 order+=r(mod(x+1,12))===mod(r(x)-1,12);fixed+=r(x)===x;
}
let valid=[],bad=[];for(let g=0;g<10;g++)for(let j=0;j<12;j++){let a=Array.from({length:60},(_,i)=>i).filter(i=>i%10===g&&i%12===j);(a.length?valid:bad).push([g,j,a])}
let hour={};for(let g=0;g<10;g++)for(let h=0;h<12;h++){let k=[h,mod(2*g+h,10)].join(',');hour[k]=(hour[k]||[]).concat(g)}
let crt=new Set(Array.from({length:420},(_,i)=>[i%60,i%7].join(',')));
let n=0,diff=0,yoga=0;for(let a=0;a<360;a+=15)for(let b=0;b<360;b+=15)for(let k of [0,1,15,30,90,180]){n++;diff+=mod(b+k-a-k,360)===mod(b-a,360);yoga+=mod(a+b+2*k,360)===mod(a+b,360)}
let q=0,qq=0,undo=0;for(let i=0;i<3600;i++){let x=i/10;let a=Math.floor(x/30);let b=Math.floor(mod(x+15,360)/30);let only=Math.floor(mod(a*30+15,360)/30);q++;qq+=b===only;undo+=mod(mod(x+15,360)-15,360).toFixed(6)===x.toFixed(6)}
let interp=0,err=0,wrong=0,max=0;for(let n=1;n<=60;n++)for(let a of [-5,0,7])for(let b of [-3,0,11]){let delta=n===1?0:(b-a)/(n-1);for(let k=1;k<=n;k++){let iter=Array.from({length:k},(_,i)=>a+i*delta).reduce((s,x)=>s+x,0);let f=k*(2*a+(k-1)*delta)/2;let w=k*(2*a+k*delta)/2;interp++;err=Math.max(err,Math.abs(iter-f));wrong+=Math.abs(iter-w)>1e-9;max=Math.max(max,Math.abs(iter-w))}}
const pairs=new Set(),fib=Array.from({length:27},()=>new Set()),rev=Array.from({length:28},()=>new Set());for(let j=0;j<27*28;j++){let a=Math.floor(j/28),b=Math.floor(j/27);pairs.add(a+","+b);fib[a].add(b);rev[b].add(a)}
console.log({reflection:{n:b,anti,tri,dist,order,fixed},sexagenary:{valid:valid.length,invalid:bad.length,unique:valid.every(x=>x[2].length===1),weekdayPairs:crt.size},hourStem:{keys:Object.keys(hour).length,preimages:[...new Set(Object.values(hour).map(x=>x.length))]},phase:{n,diff,yoga},partition:{n:q,afterBinMatch:qq,continuousRoundtrip:undo},arithmetic:{n:interp,maxError:err,wrong,maxWrong:max},equal27and28:{pairs:pairs.size,ambiguous27:fib.filter(x=>x.size>1).length,ambiguous28:rev.filter(x=>x.size>1).length}});
const C=3689088.99,U=10100,Y=3688970/U,A=716503,cycle=C/U;
const tab=[{n:"木",P:4028587.756,r:98.95,d:235.97914415841583,days:[17.5,81,33.5,27,41,40.5,27,23.5,80.5,17.3701],degrees:[3.5,15,4,0,-5.75,-5.75,0,3.5,15.63,2.4956],up:[2.5,15,3,0,1.5,1.46,0,2.63,11,2.5258],lim:205},{n:"土",P:3818608.35,r:100.11,d:241.3054108910891,days:[19,65.5,19,37,49.045,49.04,37,19,64.5,19],degrees:[2.055,6.56,.88,0,-3.07,-3.07,0,.88,6.56,1.0405],up:[1.10,3.65,.58,0,1.14,1.14,0,.48,3.65,1.1059],down:[1.16,2.68,.55,0,2.06,1.15,0,.23,3.75,1.145],lim:182.6381}];
const sum=a=>a.reduce((x,y)=>x+y,0);for(const a of tab){const x=mod(a.d-mod(A*a.r,C)/U,cycle),expected=a.P/U-Y-a.r/U;let day=a.d,deg=a.d,phase=x;const rows=a.days.map((d,i)=>{day+=d;deg+=a.degrees[i];phase=mod(phase+(phase<a.lim||!a.down?a.up[i]:a.down[i]),cycle);return [i+1,day,deg,phase]});console.log({star:a.n,x,expected,upper:sum(a.up),lower:a.down?sum(a.down):null,upperResidual:sum(a.up)-expected,lowerResidual:a.down?sum(a.down)-expected:null,timeClosure:sum(a.days)-a.P/U,degreeClosure:sum(a.degrees)-(a.P/U-Y),rows})}
// actual: 144 reflection pairs all difference reversal, trine and distance invariant; fixed0;
// sexagenary60 valid unique,60 impossible; 7/60=420; hour60 output keys each2 day stems.
// 3456 diff invariant all; sum1152 only; +15° before/after bin1800/3600; exact continuous undo3600.
// 16470 arithmetic tests max1.7053e-13, incorrect k instead of k−1 fails14632.
// equal 27/28:54 intersections,27/27 input27 bins ambiguous;26/28 inverse ambiguous.
// wood phase39.6158 vs expected33.6157233663; residual6.0000766337; Saturn upper12.8459 vs12.8255683168, residual.0203316832; lower12.725 residual−.1005683168.
// These are conditional closure tests, not a corrected original table or an absolute ephemeris.
