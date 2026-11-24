const mod=(x,m)=>((x%m)+m)%m;
const c=49;let failures=0,period=new Set(),phase=new Set(),anchor=[];
for(let j=-420;j<420;j++)for(let h=0;h<12;h++){
let g=mod(j+c,60),s=mod(12*(j+c)+h,60);
if(s%10!==mod(2*g+h,10)||s%12!==h||s!==mod(12*(j+c+5)+h,60))failures++;
if(j>=0&&j<420){period.add(`${g},${s}`);phase.add(`${mod(j+169,420)},${s}`);}
}
for(let j of [2221065,2221092,2149069])anchor.push({j,g:mod(j+c,60),t:mod(j+169,420),H:mod(j+11,28),hour0:mod(12*(j+c),60)});
let rows=[];
for(let [lon,delta] of [[75.78,-1061280],[116.4,-86400],[120,0],[135,360000]]){
let hist={},day=0,hour=0,joint=0;
for(let j=0;j<5;j++)for(let m=0;m<1440;m++){
let u=(j*1440+m)*6000,x=u+delta;
let D=Math.floor(u/8640000),E=Math.floor(x/8640000),H=Math.floor((u+360000)/720000),I=Math.floor((x+360000)/720000);
let d=E!==D,h=I!==H;day+=d;hour+=h;joint+=d||h;hist[I-H]=(hist[I-H]||0)+1;
}rows.push({lon,delta_minutes:delta/6000,day,hour,joint,hist,total:7200});
}
if(failures||period.size!==720||phase.size!==5040)throw Error("invariant");
console.log(JSON.stringify({failures,period:period.size,phase:phase.size,anchor,rows},null,2));
