function run(){
 const norm=n=>((n-1)%9+9)%9+1;
 const raw=["21","39","48","57","66","75","84","93","12","21","29","48","57","66","75","84","93","12","21","31","48","57","66","75","84","93","12","21","39","57","57","66","75","84","93","12","21","39","48","57","66","75","84","93","12","21","39","48","57","66","75","84","93","12","21","39","48","57","66","75"];
 const rows=raw.map((s,i)=>{let a=i+1,y=979-a,M=+s[0],F=+s[1],pM=norm(a+1),pF=norm(2-a);return {age:a,y,M,F,pM,pF,match:Number(M===pM)+Number(F===pF)}});
 const modelA=y=>[norm(980-y),norm(y-977)],modelB=y=>{let s=((y-4)%60+60)%60;return [norm(7-s),norm(5+s)]};
 const outside=[{y:924,M:5,F:7},{y:982,M:7,F:5},{y:986,M:3,F:9}].map(d=>({...d,continuous:modelA(d.y),reset:modelB(d.y),shift:((d.M-modelA(d.y)[0])%9+9)%9}));
 const compare=fn=>({values:rows.reduce((s,d)=>{let p=fn(d.y);return s+Number(d.M===p[0])+Number(d.F===p[1])},0),pairs:rows.filter(d=>{let p=fn(d.y);return d.M===p[0]&&d.F===p[1]}).length});
 let models=[];for(let a=1;a<=9;a++)for(let b=1;b<=9;b++)for(let dm of [-1,1])for(let df of [-1,1])for(let mode of ["continuous","reset"]){let f=y=>{let t=mode==="continuous"?y-978:((y-4)%60+60)%60-14;return [norm(a+dm*t),norm(b+df*t)]};models.push({a,b,dm,df,mode,...compare(f)})}
 const best=mode=>Math.max(...models.filter(m=>m.mode===mode).map(m=>m.values));
 return {rows,fit:compare(modelA),reset:compare(modelB),mismatch:rows.filter(d=>d.match<2),outside,enumeration:{n:models.length,bestContinuous:best("continuous"),bestReset:best("reset"),bestContinuousModels:models.filter(m=>m.mode==="continuous"&&m.values===best("continuous")),bestResetModels:models.filter(m=>m.mode==="reset"&&m.values===best("reset"))},correctionFromNotes:{age30:[4,8],age11:"alternative edition 3 judged erroneous by this transcription; retain 2",age20:"no female correction in cited note"},compareEpochs:[784,844,904,964].map(y=>({y,continuous:modelA(y),reset:modelB(y)}))};
}
console.log(JSON.stringify(run(),null,2));
