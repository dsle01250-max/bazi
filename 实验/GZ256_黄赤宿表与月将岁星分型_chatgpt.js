// GZ256 exact integer grid and source tables, actual equivalent V8 experiment executed.
const names=["斗","牛","女","虚","危","室","壁","奎","娄","胃","昴","毕","觜","参","井","鬼","柳","星","张","翼","轸","角","亢","氐","房","心","尾","箕"],R=[26.25,8,12,10,16,16,10,16,12,14,11,16,2,9,33,4,15,7,18,18,17,12,9,15,5,5,18,11],E=[24.25,7,11,10,16,18,10,17,12,15,12,16,3,8,30,4,14,7,17,19,18,13,10,16,5,5,18,10];
function experiment(names,R,E){
let r=0,e=0;const bounds=names.map((name,i)=>{const row={name,r,e,diff:e-r,widthR:R[i],widthE:E[i],widthDelta:E[i]-R[i]};r+=R[i];e+=E[i];return row});
const mod=(x,n)=>((x%n)+n)%n;const D=17860,P=365.25*D,off=21.25*D;let sunOK=0,moonOK=0,conjOK=0,hDiff=0,hs=Array(12).fill(0);const phase=new Set();
for(let m=0;m<56400;m++){let n=m*27759,d=Math.floor(n/940),q=n%940,A=mod(off+n*19,P),S=mod(off+d*D,P),M=mod(off+d*940*254,P);if(mod(A-q*19,P)===S)sunOK++;if(mod(A-q*254,P)===M)moonOK++;if(mod(off+n*254,P)===A)conjOK++;phase.add(A);let h=Math.floor((24*q+940)/1880)%12;hs[h]++;if(h!==Math.floor(12*q/940))hDiff++;}
const yrows=Array.from({length:8640},(_,n)=>{const a=Math.floor(n*145/144);return {n,a,delta:mod(a-n,60),r:a%12,ordinary:n%12}});
const shifts=[1,4,5];return {sums:[r,e],bounds,changedWidths:bounds.filter(a=>a.widthDelta!==0).length,changedBoundaries:bounds.filter(a=>a.diff!==0).length,maxAbs:Math.max(...bounds.map(a=>Math.abs(a.diff))),winterRelative:[R[0]-21.25,E[0]-19.25],sunOK,moonOK,conjOK,phase:phase.size,hDiff,hs,quarterSun:7+359.75/940,quarterMoon:98+653.5/940,quarterDiff:(98+653.5/940)-(7+359.75/940),year12same:yrows.filter(x=>x.r===x.ordinary).length,year60same:yrows.filter(x=>x.delta===0).length,superPeriod:12*144/145,p4:4725/(4725-4327),firstYearShift:yrows[144],daysDriftSpread:Math.max(...shifts)-Math.min(...shifts),firstMismatch:shifts.map(d=>365.25/24+d),phaseRepeat:[144*12,144*60],minShiftError:(Math.max(...shifts)-Math.min(...shifts))/2};
}
console.log(JSON.stringify(experiment(names,R,E),null,2));
