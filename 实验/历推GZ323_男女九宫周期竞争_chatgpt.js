function run(){
 const mod=(x,m)=>(x%m+m)%m, norm=x=>mod(x-1,9)+1;
 const data=[{y:924,m:5,f:7},{y:982,m:7,f:5},{y:986,m:3,f:9}];
 const provisional=[{y:920,m:5,f:7},{y:921,m:6,f:6},{y:922,m:7,f:5},{y:923,m:8,f:4},{y:924,m:9,f:3}];
 const model=(y,mode,dm,df,a,b)=>{let t=mode==="year"?y-924:mod(y-4,60)-20;return [norm(a+dm*t),norm(b+df*t)]};
 const score=(data,fn)=>data.map(d=>{const p=fn(d.y);return {...d,s:mod(d.y-4,60),pred:p,match:Number(p[0]===d.m)+Number(p[1]===d.f)}});
 let enumerated=[];
 for(let a=1;a<=9;a++)for(let b=1;b<=9;b++)for(let dm of [-1,1])for(let df of [-1,1])for(let mode of ["year","ganzhi"]){const p=score(data,y=>model(y,mode,dm,df,a,b));enumerated.push({a,b,dm,df,mode,n:p.reduce((s,x)=>s+x.match,0)})}
 const reset=y=>model(y,"ganzhi",-1,1,5,7), continuous=y=>model(y,"year",-1,1,5,7);
 const ret=y=>[norm(5+(y-920)),norm(7-(y-920))];
 const jdn=(y,m,d)=>{const a=Math.floor((14-m)/12);return d+Math.floor((153*(m+12*a-3)+2)/5)+365*(y+4800-a)+Math.floor((y+4800-a)/4)-32083};
 const name=n=>"甲乙丙丁戊己庚辛壬癸"[mod(n,10)]+"子丑寅卯辰巳午未申酉戌亥"[mod(n,12)];
 let dates=[];for(let m=1;m<=2;m++)for(let d=1;d<=(m===1?31:29);d++){const j=jdn(924,m,d);if(name(j+49)==="辛丑")dates.push({y:924,m,d,j,weekday:mod(j+1,7)})}
 return {data,provisional,enumerated:enumerated.length,allSix:enumerated.filter(x=>x.n===6),bestContinuous:Math.max(...enumerated.filter(x=>x.mode==="year").map(x=>x.n)),reset:score(data,reset),continuous:score(data,continuous),provisionalReset:score(provisional,reset),provisionalForward:score(provisional,ret),annualPalace:[{y:924,actual:5,pred:5},{y:986,actual:6,pred:norm(5-(986-924)),status:"986 old edition PDF OCR candidate only"}],weekday924:dates,conditional:true,sourceLimits:"978 local image transcription provisional; not original high-resolution; no independent historical civil date or ephemeris computed"};
}
console.log(JSON.stringify(run(),null,2));
